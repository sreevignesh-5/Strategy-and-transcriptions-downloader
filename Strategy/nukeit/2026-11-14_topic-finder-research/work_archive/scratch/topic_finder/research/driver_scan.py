"""Test whether title-level proxies of the 'why people watch' drivers predict outperformance
in 8,700+ Tamil long videos (views / own channel median). Correlational, keyword-based.
Output: driver_scan_results.tsv + printed tables."""
import os, re, math
import numpy as np, pandas as pd

HERE = os.path.dirname(__file__)
df = pd.read_csv(os.path.join(HERE, "tamil_longform_all.csv"))
df = df.dropna(subset=["views", "dur", "ts"])
PULLED = pd.Timestamp("2026-11-11").timestamp()
df = df[(df.dur >= 240) & (df.ts <= PULLED - 21 * 86400) & (df.views > 0)].copy()
df = df[df.handle != "NukeIt_Official"]
cnt = df.groupby("handle").size()
df = df[df.handle.isin(cnt[cnt >= 20].index)].copy()
df = df.sort_values(["handle", "ts"])
# local baseline: median of the channel's 20 nearest uploads in time (10 before, 10 after), so channel growth eras do not confound
def local_med(v):
    out = []
    arr = v.values
    for i in range(len(arr)):
        lo, hi = max(0, i - 10), min(len(arr), i + 11)
        nb = list(arr[lo:i]) + list(arr[i + 1:hi])
        out.append(float(np.median(nb)) if nb else float(arr[i]))
    return pd.Series(out, index=v.index)
df["med"] = df.groupby("handle", group_keys=False).views.apply(local_med)
df["ratio"] = df.views / df.med
df["lr"] = np.log2(df.ratio)

BUSINESS = {"BusinessTamizha", "MoneyPechu", "NanayamVikatanYT", "bosswallahtamil", "ettamil", "almosteverything",
            "finance.boosan", "Mr.tamilancasestudy", "TheLeadermindset-h4m", "MaduraiVeeranMoneyCoach",
            "thekatshow.official", "BrandHistoryTamil", "paisaastories", "biznezstoriesoffl", "ENNUVATHELLAMUYARVU",
            "epaphraa", "SharanyaTuradiOG"}
df["group"] = np.where(df.handle.isin(BUSINESS), "business_finance", "general_explainer")

D = {
 "curiosity_hidden": r"secret|hidden|truth|untold|unknown|myster|real reason|behind|reveal|expos|nobody|no one knows|ரகசிய|உண்மை|மர்ம|மறைக்க|தெரியாத|யாருக்கும்",
 "why_how_question": r"\bwhy\b|\bhow\b|ஏன்|எப்படி|தெரியுமா|\byen\b|eppadi|\?",
 "you_self": r"\byou\b|\byour\b|உங்க|நீங்க|unga\b|neenga|பாருங்க|உங்கள்",
 "money_stake": r"₹|\brs\.?\s?\d|crore|\bcr\b|lakh|கோடி|லட்சம்|ரூ\.?|money|salary|price|விலை|பணம்|profit|லாப|earn|income|\btax|\bemi\b|loan|கடன்|rich|பணக்கார|சம்பள",
 "loss_threat": r"scam|fraud|trap|\bloss|danger|warning|mistake|avoid|don'?t|never|\bfine\b|penalty|jail|cheat|alert|beware|\brisk|மோசடி|ஏமாற|ஆபத்து|எச்சரிக்கை|நஷ்ட|தவறு|அபராத|கவனம்|மாட்டிக்|ஜாக்கிரதை",
 "tn_local": r"tamil ?nadu|\btn\b|chennai|madurai|coimbatore|kovai|trichy|salem|tirupur|erode|tirunelveli|தமிழ்நாடு|தமிழக|சென்னை|மதுரை|கோவை|திருச்சி|சேலம்|திருப்பூர்|தமிழர்|தமிழன்",
 "brand_company": r"ambani|adani|\btata\b|reliance|\bjio\b|airtel|bsnl|zomato|swiggy|amazon|flipkart|apple|iphone|samsung|google|coca|\bcoke\b|pepsi|campa|nestle|maggi|parle|amul|aavin|zudio|d-?mart|ikea|mcdonald|\bkfc\b|domino|starbucks|nike|adidas|tesla|netflix|\bola\b|uber|rapido|paytm|phonepe|\blic\b|\bsbi\b|hdfc|icici|irctc|indigo|air india|sun ?tv|saravana|lalitha|tanishq|royal enfield|maruti|\btvs\b|hatsun|britannia|cadbury|colgate|patanjali|byju|\boyo\b|\bmrf\b|hyundai|toyota|nokia|microsoft|facebook|meta\b|whatsapp|instagram|youtube|nirma|lays|\bitc\b|dabur|zoho|infosys|tcs\b|wipro|hcl",
 "mass_passion": r"\bipl\b|\bcsk\b|cricket|dhoni|kohli|virat|rajini|\bvijay\b|ajith|kamal|cinema|movie|box office|\bfilm|gold|தங்க|petrol|பெட்ரோல்|diwali|தீபாவளி|pongal|பொங்கல்|wedding|கல்யாண|திருமண",
 "magnitude": r"biggest|largest|richest|world'?s|no\.? ?1|number ?1|\bmost\b|billion|trillion|மிகப்பெரிய|உலகின்|உலக|பெரிய",
 "rise_fall_conflict": r"\bfall\b|collapse|downfall|killed|destroy|fail|bankrupt|\bvs\.?\b|\bwar\b|fight|battle|comeback|empire|\brise\b|வீழ்ச்சி|சரிவு|போர்|அழி|எதிர்|சண்ட|சாம்ராஜ்ய",
 "power_who": r"who (controls|owns|runs|really)|\bowner|family|billionaire|government|\bmodi\b|politic|\bwho\b|யார்|அரசு|குடும்ப",
 "shock_social": r"shock|அதிர்ச்சி|😱|😳|unbelievable|crazy|insane|facts|weird|unusual|வினோத",
 "practical_howto": r"how to|tips|guide|step|rules|full details|complete|explained|வழி|விதி|டிப்ஸ்|முழு",
 "news_peg": r"2025|2026|\bnew\b|latest|today|breaking|budget|\brbi\b|news|இன்று|புதிய|அதிரடி|விரைவில்",
 "system_reveal": r"business model|how .{0,30}(make|makes|made|earn|earns) money|case study|who profits|பணம் சம்பாதி|எப்படி சம்பாதி|லாபம்|strategy|marketing|psychology",
}
# strip channel self-tags so channel names do not trigger drivers
STRIP = re.compile(r"mr\.? ?tamilan( case study)?( in tamil)?|case study( in tamil)?|business tamizha( reveals)?|money pechu|nanayam vikatan|almost everything|ae|finance boosan|madurai veeran|the kat show|tamil pokkisham|pokkisham|madan gowri|big bang bogan|karka kasadara|varun talks|psychology in tamil|boss wallah|positivitea|tf|lmes|gobinath|israel jebasingh|epaphra", re.I)
df["clean"] = df.title.fillna("").apply(lambda t: STRIP.sub(" ", t))
for k, pat in D.items():
    rx = re.compile(pat, re.I)
    df[k] = df.clean.apply(lambda t: 1 if rx.search(t) else 0)

feats = list(D.keys())

def ols_fe_cluster(sub, feats):
    # within-channel demeaning (channel fixed effects), cluster-robust SE by channel
    y = sub.lr - sub.groupby("handle").lr.transform("mean")
    X = sub[feats].astype(float)
    X = X - X.groupby(sub.handle).transform("mean")
    Xv, yv = X.values, y.values
    XtX_inv = np.linalg.pinv(Xv.T @ Xv)
    b = XtX_inv @ Xv.T @ yv
    e = yv - Xv @ b
    meat = np.zeros((len(feats), len(feats)))
    for h, idx in sub.groupby("handle").indices.items():
        s = Xv[idx].T @ e[idx]
        meat += np.outer(s, s)
    G = sub.handle.nunique(); N = len(sub); K = len(feats)
    adj = G / (G - 1) * (N - 1) / (N - K)
    V = adj * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(np.diag(V))
    return b, se

rows = []
for grp, sub in [("all", df), ("business_finance", df[df.group == "business_finance"]),
                 ("general_explainer", df[df.group == "general_explainer"])]:
    b, se = ols_fe_cluster(sub, feats)
    for i, k in enumerate(feats):
        w = sub[sub[k] == 1]; wo = sub[sub[k] == 0]
        rows.append(dict(group=grp, driver=k, n_with=len(w), share=round(len(w) / len(sub), 3),
                         med_ratio_with=round(w.ratio.median(), 2) if len(w) else None,
                         med_ratio_without=round(wo.ratio.median(), 2),
                         p2x_with=round((w.ratio >= 2).mean(), 3) if len(w) else None,
                         p2x_without=round((wo.ratio >= 2).mean(), 3),
                         fe_mult=round(2 ** b[i], 3), fe_lo=round(2 ** (b[i] - 1.96 * se[i]), 3),
                         fe_hi=round(2 ** (b[i] + 1.96 * se[i]), 3)))
    print(grp, "videos", len(sub), "channels", sub.handle.nunique())

res = pd.DataFrame(rows)
res.to_csv(os.path.join(HERE, "driver_scan_results.tsv"), sep="\t", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
for grp in ["all", "business_finance", "general_explainer"]:
    print("\n==", grp)
    print(res[res.group == grp].drop(columns="group").sort_values("fe_mult", ascending=False).to_string(index=False))

# driver count (stacking) effect
df["n_drivers"] = df[feats].sum(axis=1)
print("\nStacking: median ratio and share>=2x by number of drivers present (all channels)")
print(df.groupby(df.n_drivers.clip(upper=7)).agg(n=("lr", "size"), med_ratio=("ratio", "median"),
                                                  p2x=("ratio", lambda r: (r >= 2).mean())).round(3).to_string())
bf = df[df.group == "business_finance"]
print("\nStacking (business_finance)")
print(bf.groupby(bf.n_drivers.clip(upper=7)).agg(n=("lr", "size"), med_ratio=("ratio", "median"),
                                                  p2x=("ratio", lambda r: (r >= 2).mean())).round(3).to_string())
df.to_csv(os.path.join(HERE, "driver_scan_tagged.csv"), index=False, encoding="utf-8")
