"""Step 2b: business/economy supplement. The random sample holds very few business spikes (Indian Wikipedia
spikes are mostly cinema, politics, sport, deaths), so add business/money articles that entered the India
list (picked by keyword scan of candidate_events.csv, India peak >= 3,000, one article per event cluster).
"""
import os
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
PICK = ["Martin_Group_(company)", "Tata_family", "Tata_Group", "Governor_of_the_Reserve_Bank_of_India", "Essel_Group",
        "Essar_Group", "Torrent_Group", "Yash_Birla_Group", "Tamil_Nadu_Industrial_Development_Corporation", "IDBI_Bank",
        "Volkswagen", "Spirit_Airlines", "Chennai_Metro", "Apple_Inc.", "Aditya_Birla_Group", "Noida_International_Airport",
        "Noel_Tata", "Cursor_(company)", "Swiggy", "Zomato", "HMT_Limited", "Modi_Group", "The_Times_Group",
        "National_Stock_Exchange_of_India", "Chennai_Parandur_Airport", "Pink_Line_(Namma_Metro)", "Air_India_Flight_171"]
c = pd.read_csv(os.path.join(HERE, "candidate_events.csv"))
s = pd.read_csv(os.path.join(HERE, "sample_events.csv"))
b = c[(c.project == "en.wikipedia") & (c.article.isin(PICK))].copy()
b = b[~b.article.isin(s.article)]
b["month"] = pd.to_datetime(b.list_peak_date).dt.to_period("M").astype(str)
b["supplement"] = "biz"
b.to_csv(os.path.join(HERE, "sample_biz.csv"), index=False, encoding="utf-8")
print(len(b), "business supplement events")
