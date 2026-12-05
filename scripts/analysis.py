"""
Phần của Đạt (Người 2): N4, N5, số cho dashboard, xuất log Pro user.
Chạy:  python dat_analysis.py --data data --out work/dashboard/numbers
Chỉ ghi ra các bảng ĐÃ TỔNG HỢP (an toàn để push). Log chữ của người học chỉ
xuất khi dùng --export HVxxxx và ghi ra ngoài repo (--private).
"""
import argparse, os, re, json
import pandas as pd

EXCLUDE = {"dev", "labcoach-k3", "(không ghi)"}   # N1 của Quốc
LAUNCH = pd.Timestamp("2026-11-17")

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="data")
ap.add_argument("--out", default="numbers")
ap.add_argument("--export", nargs="*", default=[])
ap.add_argument("--private", default="../private_proexport")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)

def load(name):
    for f in os.listdir(a.data):
        if f.startswith(name):
            return pd.read_csv(os.path.join(a.data, f), encoding="utf-8-sig")
    print(f"!! thiếu file {name}*"); return None

def tcol(df):
    for c in df.columns:
        if re.search(r"thoi_diem|luc_vn|tao_luc", c): return c
    return None

L, S, V, E, C, N7, N8 = (load(x) for x in
    ["01_", "02_", "03_", "04_", "05_", "07_", "08_"])

# ---------- N1: người học thật ----------
if L is not None:
    real = set(L[~L.nhom_lop.isin(EXCLUDE)].ma_hv)
    print("tài khoản thật:", len(real), "/", len(L))
else:
    real = None; print("!! không lọc được (thiếu 01)")
def keep(df):
    return df if (df is None or real is None) else df[df.ma_hv.isin(real)]
S, E, C, N7, N8 = map(keep, (S, E, C, N7, N8))

# ---------- Hoạt động hợp nhất (N2) ----------
parts = []
for name, df in [("02", S), ("04", E), ("05", C), ("07", N7), ("08", N8)]:
    if df is None: continue
    c = tcol(df)
    if c is None: print(f"!! file {name}: không tìm thấy cột thời gian, cột = {list(df.columns)}"); continue
    t = df[["ma_hv", c]].rename(columns={c: "t"}); t["t"] = pd.to_datetime(t.t); t["src"] = name
    parts.append(t)
act = pd.concat(parts)
active = set(act.ma_hv)
print("người hoạt động (hợp 02∪04∪05∪07∪08):", len(active))

# ---------- N5: quay lại ----------
res = {}
if S is not None:
    ss = S[S.su_kien == "session_started"]
    n_sess = ss.groupby("ma_hv").size()
    s2 = S.assign(d=pd.to_datetime(S.thoi_diem_vn).dt.date)
    n_days = act.assign(d=act.t.dt.date).groupby("ma_hv").d.nunique()
    res["N5_A_so_phien_ge2"] = [int((n_sess >= 2).sum()), int(len(n_sess))]
    res["N5_B_so_ngay_ge2"] = [int((n_days >= 2).sum()), int(len(n_days))]
    res["top_phien_nhieu_nhat"] = n_sess.sort_values(ascending=False).head(5).to_dict()
# Weekly retention W1 (định nghĩa Quốc): bắt đầu ≤16/11, hoạt động tuần kế tiếp
act["wk"] = act.t.dt.to_period("W-SUN")
first = act.groupby("ma_hv").t.min()
cohort = first[first <= pd.Timestamp("2026-11-16 23:59:59")].index
fw = act.groupby("ma_hv").wk.min()
wk_set = act.groupby("ma_hv").wk.apply(set)
ret = [u for u in cohort if (fw[u] + 1) in wk_set[u]]
res["W1_retention"] = [len(ret), len(cohort)]
# Phương án so sánh: chỉ tính hành vi học thật (04/05/07/08), bỏ 02
act2 = act[act.src != "02"]
fw2 = act2.groupby("ma_hv").wk.min(); ws2 = act2.groupby("ma_hv").wk.apply(set)
co2 = [u for u in fw2.index if act2[act2.ma_hv == u].t.min() <= pd.Timestamp("2026-11-16 23:59:59")]
res["W1_retention_chi_hanh_vi_hoc"] = [sum((fw2[u] + 1) in ws2[u] for u in co2), len(co2)]

# ---------- N4: Sổ hiểu bài ----------
if N8 is not None and N7 is not None:
    opened = set(N8[N8.su_kien == "so_hieu_bai_opened"].ma_hv)
    wrote = set(N7[N7.hoc_vien_viet.fillna("").str.strip() != ""].ma_hv)
    after = set(act[act.t >= LAUNCH].ma_hv)
    res["N4"] = {
        "mo_so": len(opened), "viet_>=1_y": len(wrote),
        "active_toan_ky": len(active), "active_tu_17_11": len(after),
        "mo/active_toan_ky": round(len(opened & active) / len(active), 4),
        "mo/active_tu_17_11": round(len(opened & after) / len(after), 4),
        "viet/active_toan_ky": round(len(wrote & active) / len(active), 4),
        "viet/active_tu_17_11": round(len(wrote & after) / len(after), 4),
        "viet/nguoi_mo_so": round(len(wrote & opened) / max(len(opened), 1), 4),
    }
    byday = []
    for ev in ["so_hieu_bai_opened", "so_hieu_bai_reviewed"]:
        x = N8[N8.su_kien == ev].assign(d=lambda d: pd.to_datetime(d[tcol(N8)]).dt.date)
        byday.append(x.groupby("d").ma_hv.nunique().rename(ev))
    w = N7.assign(d=pd.to_datetime(N7[tcol(N7)]).dt.date).groupby("d").ma_hv.nunique().rename("nguoi_viet")
    pd.concat(byday + [w], axis=1).fillna(0).astype(int).to_csv(f"{a.out}/so_theo_ngay.csv")
    res["so_review_lai_ge2"] = [int((N7.groupby("ma_hv").so_lan_nho_nhan_xet.max() >= 2).sum()), len(wrote)]

# ---------- Video: xem hết N3 + đường cong giữ chân ----------
def merge(segs, dur):
    iv = []
    for p in str(segs).split(";"):
        m = re.match(r"\s*([\d.]+)-([\d.]+)", p)
        if m:
            s, e = float(m[1]), float(m[2])
            if dur: e = min(e, dur)
            if e > s: iv.append((s, e))
    iv.sort(); out = []
    for s, e in iv:
        if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)
        else: out.append([s, e])
    return out
if E is not None:
    dur = {}
    if V is not None: dur = dict(zip(V.video, V.do_dai_giay))
    f = E[E.su_kien == "video_segments_flushed"].dropna(subset=["cac_doan_da_xem"])
    if not dur:
        print("!! thiếu 03: tạm lấy độ dài = giây xa nhất đã phát (chỉ để thử)")
        mx = {}
        for v, s in zip(f.video, f.cac_doan_da_xem):
            for x in merge(s, None): mx[v] = max(mx.get(v, 0), x[1])
        dur = mx
    pairs = {}
    for u, v, s in zip(f.ma_hv, f.video, f.cac_doan_da_xem):
        pairs.setdefault((u, v), []).append(s)
    opened_pairs = set(zip(E.ma_hv, E.video))
    curve = [0] * 100; n_play = 0; full = 0; n_valid = 0
    for (u, v), ss_ in pairs.items():
        d = dur.get(v)
        if not d or pd.isna(d): continue
        iv = merge(";".join(ss_), d)
        cov = sum(e - s for s, e in iv) / d
        n_play += 1; full += cov >= 0.8
        for b in range(100):
            lo, hi = b * d / 100, (b + 1) * d / 100
            if any(s < hi and e > lo for s, e in iv): curve[b] += 1
    n_open = sum(1 for (u, v) in opened_pairs if dur.get(v) and not pd.isna(dur.get(v)))
    res["video"] = {"cap_da_mo": n_open, "cap_co_phat": n_play, "cap_xem_>=80%": full,
                    "tren_cap_da_mo": round(full / max(n_open, 1), 4)}
    pd.DataFrame({"pct_video": range(100), "so_cap_con_xem": curve}).to_csv(f"{a.out}/duong_cong_giu_chan.csv", index=False)

# ---------- Chat: vị trí hỏi AI (scatter, chỉ số, không chữ) ----------
if C is not None:
    cols = [c for c in ["ma_tin", "ngay_hoc", "vi_tri_trong_video_giay", "kieu", "kenh"] if c in C.columns]
    C[cols].to_csv(f"{a.out}/chat_vi_tri.csv", index=False)
    txt = C.cau_hoc_vien_viet.fillna("")
    btn = txt.str.startswith("giải thích giúp mình đoạn này") | txt.str.contains("Vì sao mình chọn sai câu này", regex=False)
    res["chat"] = {"tong_tin": len(C), "tin_bam_nut_theo_mau": int(btn.sum()),
                   "ti_le_bam_nut": round(float(btn.mean()), 4),
                   "nguoi_co_tin_tu_viet": int(C[~btn].ma_hv.nunique()),
                   "nguoi_co_bat_ky_tin": int(C.ma_hv.nunique())}

json.dump(res, open(f"{a.out}/ket_qua.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2, default=str)
print(json.dumps(res, ensure_ascii=False, indent=2, default=str))

# ---------- Xuất log Pro user (RIÊNG TƯ, không push) ----------
if a.export:
    os.makedirs(a.private, exist_ok=True)
    for u in a.export:
        for nm, df in [("05_chat", C), ("07_so", N7), ("04_video", E), ("08_sukien", N8)]:
            if df is not None: df[df.ma_hv == u].to_csv(f"{a.private}/{u}_{nm}.csv", index=False, encoding="utf-8-sig")
        print("đã xuất", u, "->", a.private, "(KHÔNG đưa vào repo)")