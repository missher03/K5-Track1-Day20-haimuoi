# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
from pathlib import Path
from collections import defaultdict

DATA = Path(r"d:\datvq\AI20k\lab20\K5-Track1-Day20-haimuoi\data")
OUT = Path(r"d:\datvq\AI20k\lab20\K5-Track1-Day20-haimuoi\_scratch")
OUT.mkdir(exist_ok=True)

l = pd.read_csv(DATA / "01_learners.csv")
s = pd.read_csv(DATA / "02_app_sessions.csv")
v = pd.read_csv(DATA / "03_videos.csv")
e = pd.read_csv(DATA / "04_video_events.csv")
c = pd.read_csv(DATA / "05_tutor_chat.csv")
nb = pd.read_csv(DATA / "07_notebook_entries.csv")
ne = pd.read_csv(DATA / "08_notebook_events.csv")

DROP = {"dev", "labcoach-k3", "(không ghi)"}
official = set(l.loc[~l["nhom_lop"].isin(DROP), "ma_hv"])
cls = l.set_index("ma_hv")["nhom_lop"]

for df, col in [(s,"thoi_diem_vn"),(e,"thoi_diem_vn"),(c,"thoi_diem_vn"),(nb,"tao_luc_vn"),(ne,"thoi_diem_vn")]:
    df[col] = pd.to_datetime(df[col], errors="coerce")

s = s[s.ma_hv.isin(official)].copy()
e = e[e.ma_hv.isin(official)].copy()
c = c[c.ma_hv.isin(official)].copy()
nb = nb[nb.ma_hv.isin(official)].copy()
ne = ne[ne.ma_hv.isin(official)].copy()

# all-activity person weeks
frames = []
for df, col in [(s,"thoi_diem_vn"),(e,"thoi_diem_vn"),(c,"thoi_diem_vn"),(nb,"tao_luc_vn"),(ne,"thoi_diem_vn")]:
    t = df[["ma_hv", col]].dropna().copy()
    t["date"] = t[col].dt.date
    iso = t[col].dt.isocalendar()
    t["yw"] = iso.year.astype(str) + "-W" + iso.week.astype(str)
    frames.append(t[["ma_hv","date","yw"]])
alld = pd.concat(frames, ignore_index=True).drop_duplicates()
pw = alld.groupby(["ma_hv","yw"])["date"].nunique()
print("person-weeks all activity", len(pw))
vc = pw.value_counts(normalize=True).sort_index()
print(pw.value_counts().sort_index())
print("share 1 day", (pw==1).mean(), "2", (pw==2).mean(), "1-2", (pw<=2).mean())

# unfiltered sessions
sall = pd.read_csv(DATA / "02_app_sessions.csv")
sall["thoi_diem_vn"] = pd.to_datetime(sall.thoi_diem_vn)
ssu = sall[sall.su_kien=="session_started"]
print("unfiltered sessions", len(ssu))
print(ssu.thoi_diem_vn.dt.day_name().value_counts())
h = ssu.thoi_diem_vn.dt.hour
print("7-11", ((h>=7)&(h<11)).mean(), "7-12", ((h>=7)&(h<12)).mean())

# device
ss = s[s.su_kien=="session_started"]
print("device", ss.thiet_bi.value_counts(normalize=True).to_dict())

# activation: first event then within 7 days video>=80 or notebook write
dur = v.set_index("video")["do_dai_giay"].to_dict()

def parse_segs(s):
    if not isinstance(s, str) or not s.strip():
        return []
    out = []
    for part in s.split(";"):
        part = part.strip()
        if "-" not in part:
            continue
        a,b = part.split("-",1)
        try:
            a,b=float(a),float(b)
        except: continue
        if b>a: out.append((a,b))
    return out

def union_len(intervals, cap):
    iv=[]
    for a,b in intervals:
        a=max(0,a); b=min(cap,b)
        if b>a: iv.append((a,b))
    if not iv: return 0
    iv.sort()
    total=0; cs,ce=iv[0]
    for a,b in iv[1:]:
        if a<=ce: ce=max(ce,b)
        else:
            total += ce-cs; cs,ce=a,b
    return total+ce-cs

fl = e[e.su_kien=="video_segments_flushed"]
segs=defaultdict(list)
for row in fl.itertuples(index=False):
    segs[(row.ma_hv, row.video)].extend(parse_segs(row.cac_doan_da_xem))

# first timestamp per learner
pieces=[]
for df,col in [(s,"thoi_diem_vn"),(e,"thoi_diem_vn"),(c,"thoi_diem_vn"),(nb,"tao_luc_vn"),(ne,"thoi_diem_vn")]:
    pieces.append(df.groupby("ma_hv")[col].min())
first = pd.concat(pieces, axis=1).min(axis=1)

# completion time of each video pair: use max event time on that pair if coverage>=80
# approximate activation time = earliest event time among qualifying videos' events OR notebook tao
good_events=[]
opened = e[e.su_kien=="video_opened"][["ma_hv","video"]].drop_duplicates()
for hv,vid in opened.itertuples(index=False):
    cap=dur.get(vid)
    if pd.isna(cap) or not cap or float(cap)<=0: continue
    if union_len(segs.get((hv,vid),[]), float(cap))/float(cap) >= 0.8:
        times = e.loc[(e.ma_hv==hv)&(e.video==vid),"thoi_diem_vn"]
        if len(times):
            good_events.append((hv, times.max()))  # conservative: completed by last event
# too slow? 208 people, but loop over pairs with boolean mask on e is slow.
print("good video pairs counted", len(good_events))

# faster completion timestamp: last flush time per pair
# redo with group
print("activation loop done pairs", len(good_events))

comp = pd.DataFrame(good_events, columns=["ma_hv","t"]).groupby("ma_hv").t.min()
nb_t = nb.groupby("ma_hv").tao_luc_vn.min()
act_time = pd.concat([comp, nb_t], axis=1).min(axis=1)
# among active (all in first)
ok = 0
for hv, t0 in first.items():
    t1 = act_time.get(hv, pd.NaT)
    if pd.notna(t1) and t1 <= t0 + pd.Timedelta(days=7):
        ok += 1
print("activation 7d", ok, "/", len(first), ok/len(first))

# chat position by ngay_hoc buckets for scatter aggregate
cc = c.dropna(subset=["vi_tri_trong_video_giay","ngay_hoc"]).copy()
cc["bucket"] = pd.cut(cc.vi_tri_trong_video_giay, [0,60,120,180,240,360,10000], right=False)
print("pos x ngay counts")
piv = pd.crosstab(cc.ngay_hoc, cc.bucket)
print(piv.to_string())

# sample 50
rng = np.random.default_rng(2026)
idx = rng.choice(c.index.to_numpy(), size=50, replace=False)
samp = c.loc[idx, ["ma_tin","ma_hv","ngay_hoc","kieu","kenh","vi_tri_trong_video_giay","dang_lam_bai","cau_hoc_vien_viet"]].copy()
samp["lop"] = samp.ma_hv.map(cls)
samp.to_csv(OUT/"sample50.csv", index=False, encoding="utf-8-sig")
print("sample written", len(samp))

# pro users
for hv in ["HV2CCF09","HVE1F2C5","HV4BC9CA"]:
    print("\n====", hv, cls.get(hv))
    sub = c[c.ma_hv==hv].sort_values("thoi_diem_vn")
    print("msgs", len(sub), "days", sub.thoi_diem_vn.dt.date.nunique())
    print("kieu", sub.kieu.value_counts().to_dict(), "kenh", sub.kenh.value_counts().to_dict())
    ev = e[e.ma_hv==hv]
    print("video events", len(ev), "opened", ev[ev.su_kien=="video_opened"].video.nunique(), "ended", (ev.su_kien=="video_ended").sum())
    print("pause flushes", ((ev.su_kien=="video_segments_flushed") & (ev.ly_do_ghi=="pause")).sum())
    print("seek", (ev.su_kien=="video_seeked").sum())
    print("dates video", sorted(ev.thoi_diem_vn.dt.date.dropna().unique().astype(str))[:20], "n", ev.thoi_diem_vn.dt.date.nunique())
    print("hours", ev.thoi_diem_vn.dt.hour.value_counts().sort_index().to_dict())
    nsub = nb[nb.ma_hv==hv]
    print("notebook entries", len(nsub), "so_lan", nsub.so_lan_nho_nhan_xet.tolist() if len(nsub) else None)
    nes = ne[ne.ma_hv==hv]
    print("nb events", nes.su_kien.value_counts().to_dict())
    cols = ["ma_tin","thoi_diem_vn","ngay_hoc","kieu","kenh","vi_tri_trong_video_giay","dang_lam_bai","agent_tra_loi","cau_hoc_vien_viet","cau_ai_tra_loi"]
    sub[cols].to_csv(OUT/f"{hv}_chat.csv", index=False, encoding="utf-8-sig")

print("scratch ok")
