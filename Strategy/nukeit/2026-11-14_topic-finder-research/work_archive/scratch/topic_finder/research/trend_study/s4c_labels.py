"""Step 4c: event-type labels. Manual labels from title + date (+ my knowledge of the 2026 calendar),
then corrected with Wikidata: a person whose date of death (P570) is within 5 days before the peak becomes
SUDDEN/death. Types:
  SCHED  scheduled event (match, final, tournament, election vote/results, swearing-in, launch on a known date)
  SUDDEN sudden news (death, disaster, crime, attack, conflict, scandal) incl. articles pulled up by it
  FILM   film / series / TV show release or trailer, incl. cast articles pulled up by it
  BIZ    business / economy / company news
  POLICY policy / government / court / infrastructure announcement
  PERSON person suddenly in the news (not a death): sport, politics, entertainment
  RECUR  recurring yearly topic (festival, observance day, birth or death anniversary)
  OTHER  unclear cause (viral, quiz, unknown)  |  JUNK = exclude (adult or bot-like)
"""
import os, re
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = """
Mohsina_Kidwai|PERSON|politics
Hezbollah|SUDDEN|conflict
Government_of_Karnataka|POLICY|politics
Rahul_Dev_Burman|SUDDEN|death-related
List_of_awards_and_nominations_received_by_Asha_Bhosle|SUDDEN|death-related
Viktor_Orbán|SCHED|election
Delhi–Dehradun_Expressway|POLICY|infra-launch
Syed_Ata_Hasnain|PERSON|appointment
Delimitation_Commission_of_India|POLICY|policy
Quinton_de_Kock|PERSON|sport
Siddharth_Venugopal|PERSON|unknown
Matthew_Short|PERSON|sport
Daya_Nayak|PERSON|unknown
Saraya_Bevis|PERSON|entertainment
Do_Deewane_Seher_Mein|FILM|film
Devadarshini|PERSON|entertainment
2025_Pahalgam_attack|RECUR|anniversary
Earth_Day|RECUR|observance
Matka_King|FILM|series
Pangolin|OTHER|unknown
Election_ink|SCHED|election
Jacob_Bethell|PERSON|sport
Ashok_Mittal|PERSON|politics
Swati_Maliwal|PERSON|politics
Punjab_Legislative_Assembly|POLICY|politics
Parineeti_Chopra|PERSON|entertainment
Joe_Jackson_(talent_manager)|FILM|cast-related
Happy_Raj|FILM|film
Jermaine_Jackson|FILM|cast-related
Akashdeep_Saigal|PERSON|entertainment
Ganga_Expressway|POLICY|infra-launch
Blog|OTHER|unknown
Labor_Day|RECUR|observance
Donovan_Ferreira|PERSON|sport
Elections_in_Kerala|SCHED|election
Postal_voting|SCHED|election
S._A._Chandrasekhar|PERSON|politics
2024_Odisha_Legislative_Assembly_election|SCHED|election
Kanimozhi_Karunanidhi|PERSON|politics
Bally_Assembly_constituency|SCHED|election
Baharampur_Assembly_constituency|SCHED|election
Panihati_Assembly_constituency|SCHED|election
Sarbananda_Sonowal|PERSON|politics
Anil_Chauhan|PERSON|politics
Chief_minister_(India)|SCHED|election
P._Venkataramanan|PERSON|politics
Revanth_Reddy|PERSON|politics
K._G._Arunraj|PERSON|politics
Somnath_Temple|SCHED|anniversary-event
Sujit_Bose_(politician)|PERSON|politics
Radhan_Pandit|PERSON|unknown
The_Punisher:_One_Last_Kill|FILM|series
Dream_Warrior_Pictures|FILM|film
Bhojshala|POLICY|court
Editor_Mohan|PERSON|entertainment
O._J._Janeesh|PERSON|politics
Thulasi_Teacher|PERSON|unknown
Shefali_Shah|PERSON|entertainment
Harsh_Chhaya|PERSON|entertainment
Madhuvidhu_(2026_film)|FILM|film
The_Mandalorian_and_Grogu|FILM|film
2024_Pune_Porsche_car_crash|SUDDEN|crime-followup
Jairam_Kumar_Mahato|PERSON|politics
Andoni_Iraola|PERSON|sport
Suvendu_Adhikari_ministry|POLICY|government
2026_Indonesia_Open|SCHED|sport
List_of_leaders_of_the_opposition_in_the_West_Bengal_Legislative_Assembly|POLICY|government
K._S._Bharat|PERSON|sport
French_Open|SCHED|sport
Preethi_Asrani|PERSON|entertainment
Taj_Mahal_(1999_film)|SUDDEN|death-related
Meenakshi_Natarajan|PERSON|politics
Ilaiyaraaja|SUDDEN|death-related
Sigappu_Rojakkal|SUDDEN|death-related
Vajiralongkorn|PERSON|politics
Geeta_and_Sanjay_Chopra_kidnapping_case|FILM|true-crime-release
List_of_FIFA_World_Cup_top_goalscorers|SCHED|sport
Suhasini_Mulay|PERSON|entertainment
West_Bengal_Day|RECUR|observance
Yashasvi_Jaiswal|PERSON|sport
Giancarlo_Esposito|PERSON|entertainment
Cred_(company)|BIZ|company
Lohagad|OTHER|unknown
Murder_of_Raja_Raghuvanshi|SUDDEN|crime-followup
Mangala_Bansode|PERSON|entertainment
Raj_&_DK|PERSON|entertainment
Husayn_ibn_Ali|RECUR|festival
Champat_Rai|PERSON|politics
Bhama_Rukmani|SUDDEN|death-related
Arjun_Chidambaram|PERSON|entertainment
Idhu_Namma_Aalu_(1988_film)|SUDDEN|death-related
Parijatham_(2006_film)|SUDDEN|death-related
D._Sarathkumar|PERSON|unknown
Ben_Stokes|PERSON|sport
Morocco|SCHED|sport
Cody_Gakpo|PERSON|sport
Mesut_Özil|PERSON|sport
Azzedine_Ounahi|PERSON|sport
G.D._Chaves|PERSON|sport
Mona_Singh|PERSON|entertainment
Kanwar_Pal_Singh_Gill|PERSON|entertainment
Sanjeeda_Sheikh|PERSON|entertainment
Double_Occupancy|FILM|series
Tamim_bin_Hamad_Al_Thani|PERSON|politics
Georgia_Voll|PERSON|sport
Heaven_on_Earth_(2008_film)|OTHER|unknown
France–Spain_football_rivalry|SCHED|sport
Dibyasingha_Deba|RECUR|festival
Jagannath_Temple,_Puri|RECUR|festival
Christopher_Nolan_filmography|FILM|film
2022_FIFA_World_Cup|SCHED|sport
Leandro_Paredes|SCHED|sport
Spain_national_football_team|SCHED|sport
Eva_Grover|PERSON|unknown
H._Vinoth|PERSON|entertainment
Third_Modi_ministry|POLICY|government
Saurav_Das_(Politician)|PERSON|politics
Kanhaiya_Kumar|PERSON|politics
Darshan_Jariwala|PERSON|entertainment
Weightlifting_at_the_2026_Commonwealth_Games_–_Women's_48_kg|SCHED|sport
Ryan_Gosling_filmography|FILM|film
Adarsh_Baal_Vidyalaya|OTHER|unknown
Kapil_Sibal|PERSON|politics
Dev_Anand|SUDDEN|death-related
T._G._Mohandas|PERSON|unknown
Suneil_Anand|PERSON|entertainment
Weightlifting_at_the_2026_Commonwealth_Games_–_Men's_+110_kg|SCHED|sport
Dave_McCary|PERSON|entertainment
Taslima_Nasrin|PERSON|politics
Bhogapuram|POLICY|infra-launch
Boxing_at_the_2026_Commonwealth_Games|SCHED|sport
Alluri_Sitarama_Raju|POLICY|infra-launch
Ruhanika_Dhawan|PERSON|entertainment
Khatron_Ke_Khiladi_15|FILM|tv-show
Friendship_Day|RECUR|observance
Spider-Man_(2002_film)|FILM|film
Spider-Man:_Far_From_Home|FILM|film
Dr._Ajeenkya_D_Y_Patil|PERSON|unknown
Ruturaj_Patil|PERSON|unknown
Sye_(2004_film)|FILM|film
Ramayana_(2026_film)|FILM|film
Abdul_El-Sayed|SCHED|election
Ramandeep_Singh_(cricketer)|PERSON|sport
Vadhandhi_season_2|FILM|series
Nooru_Saami|FILM|film
Skill_India|POLICY|scheme
Deepak_Dhar|PERSON|unknown
Balochistan,_Pakistan|SUDDEN|conflict
Devdutt_Padikkal|PERSON|sport
Pingali_Venkayya|RECUR|observance
Jansen_Panettiere|PERSON|unknown
Varalakshmi_Vratam|RECUR|festival
Vaishnavi_(Malayali_actress)|PERSON|entertainment
Shoriful_Islam|PERSON|sport
Bindu_(actress)|PERSON|entertainment
European_T20_Premier_League|SCHED|sport
Aruna_Irani|PERSON|entertainment
Akshay_Oberoi|PERSON|entertainment
Kavya_Kalyanram|PERSON|entertainment
Newton's_3rd_Law|OTHER|unknown
Andrew_Huberman|PERSON|unknown
A_Mosquito_in_the_Ear|FILM|film
Samyuktha_Viswanathan|PERSON|entertainment
Mohit_Malik|PERSON|entertainment
The_Gentlemen_(2024_TV_series)|FILM|series
G._D._Naidu|FILM|biopic-release
Bigg_Boss_(Tamil_TV_series)_season_10|FILM|tv-show
Mahhi_Vij|PERSON|entertainment
Maintenance_of_Internal_Security_Act,_1971|OTHER|unknown
Oppam|FILM|film
Fame_Gurukul|FILM|tv-show
Chumbak_(TV_series)|FILM|series
Mandakini_(actress)|PERSON|entertainment
National_Students'_Union_of_India|POLICY|politics
Gondhal|FILM|film
The_Scandal_(2026_TV_series)|FILM|series
Pawan_Singh|PERSON|entertainment
K._Chandrashekar_Rao|PERSON|politics
The_Love_Hypothesis_(film)|FILM|film
The_Indian_Express|OTHER|unknown
Gyanesh_Kumar|PERSON|politics
Deendayal_Upadhyaya|RECUR|anniversary
Radhika_Apte|PERSON|entertainment
Harleen_Sethi|PERSON|entertainment
Kabaddi_at_the_Asian_Games|SCHED|sport
Matthew_VanDyke|PERSON|unknown
Anahat_Singh|SCHED|sport
Agadha|FILM|film
Ancy_Sojan|SCHED|sport
Duan_Jansen|PERSON|sport
Athletics_at_the_2026_Asian_Games|SCHED|sport
Rishikanth|PERSON|unknown
East_of_Eden_(2026_miniseries)|FILM|series
Harilal_Gandhi|RECUR|anniversary
Lovlina_Borgohain|SCHED|sport
Family_of_Mahatma_Gandhi|RECUR|anniversary
Drishyam_(2015_film)|FILM|film
Match_cut|OTHER|unknown
Uzbekistan_at_the_2026_Asian_Games|SCHED|sport
China_at_the_2026_Asian_Games|SCHED|sport
Shai_Hope|PERSON|sport
India_at_the_1982_Asian_Games|SCHED|sport
India_at_the_1954_Asian_Games|SCHED|sport
Jaideep_Ahlawat|PERSON|entertainment
Harmanpreet_Kaur|PERSON|sport
Parinda|SUDDEN|death-related
Sir_J.J._Institute_of_Applied_Art|OTHER|unknown
Territorial_Army_(India)|RECUR|observance
Shakti:_The_Power|SUDDEN|death-related
Manisha_Koirala|SUDDEN|death-related
Pradyut_Bordoloi|PERSON|politics
K._Maragatham|PERSON|unknown
List_of_equations|OTHER|unknown
Jean_Drèze|PERSON|unknown
Suraj_Venjaramoodu|PERSON|entertainment
Lekha_Washington|PERSON|entertainment
Sun_Group|BIZ|company
Karunanidhi_family|BIZ|family-business
Rajinikanth_filmography|FILM|film
Krishna_Shroff|PERSON|entertainment
Arnold_Vosloo|PERSON|entertainment
Daler_Mehndi|PERSON|entertainment
2026_Asian_Para_Games_medal_table|SCHED|sport
Shraddha_Das|PERSON|entertainment
ஜே._சி._டி._பிரபாகர்|PERSON|politics
பாக்யராஜ்|PERSON|entertainment
எஸ்._ஜானகி|PERSON|entertainment
பாரதிராஜா|PERSON|entertainment
கிருஷ்ணராஜ்|PERSON|unknown
காமராசர்|RECUR|anniversary
தமிழ்நாடு_சட்டமன்றத்_தேர்தல்,_2026|SCHED|election
ஆதவ்_அர்ஜுனா|PERSON|politics
தேவா_(இசையமைப்பாளர்)|PERSON|entertainment
சாலமன்_பாப்பையா|PERSON|entertainment
கொறடா|POLICY|government
இம்மானுவேல்_சேகரன்|RECUR|anniversary
ச._ஜோசப்_விஜய்|PERSON|politics
ஆர்._பி._சௌத்ரி|PERSON|entertainment
நா._மரிய_வில்சன்|PERSON|politics
எஸ்._கீர்த்தனா|PERSON|politics
விஜய்|PERSON|politics
முள்ளிவாய்க்கால்_நினைவு_நாள்|RECUR|anniversary
கே._ஏ._செங்கோட்டையன்|PERSON|politics
வேலுப்பிள்ளை_பிரபாகரன்|RECUR|anniversary
2026-2031_தமிழ்நாடு_சட்டமன்ற_இடைத்தேர்தல்கள்|SCHED|election
தமிழ்நாட்டு_முதலமைச்சர்களின்_பட்டியல்|SCHED|election
எக்ஸ்_வீடியோஸ்|JUNK|adult
வந்தே_மாதரம்|OTHER|unknown
ராஜ்மோகன்|PERSON|politics
அயோத்தி_தாசர்|RECUR|anniversary
ஜி._வி._பிரகாஷ்_குமார்|FILM|film
தபால்_வாக்கு|SCHED|election
சீமான்_(அரசியல்வாதி)|PERSON|politics
கு._அண்ணாமலை|PERSON|politics
தமிழக_வெற்றிக்_கழகம்|SCHED|election
சௌகார்_ஜானகி|PERSON|entertainment
தொல்._திருமாவளவன்|PERSON|politics
குறை_ஒன்றும்_இல்லை_(பாடல்)|OTHER|unknown
உள்_நாட்டுப்_பாதுகாப்புப்_பராமரிப்புச்_சட்டம்,_1973|OTHER|unknown
ஓணம்|RECUR|festival
எம்._வி._கருப்பையா|PERSON|politics
ஆஷா_போஸ்லே|PERSON|entertainment
கலைஞர்_மகளிர்_உரிமைத்_திட்டம்|POLICY|scheme
முள்ளிவாய்க்கால்_படுகொலைகள்|RECUR|anniversary
நானா_படேகர்|PERSON|entertainment
தீரன்_சின்னமலை|RECUR|anniversary
கருப்பு_(திரைப்படம்)|FILM|film
வரலட்சுமி_நோன்பு|RECUR|festival
நா._பார்த்தசாரதி|PERSON|unknown
நிர்மல்_குமார்_தாரா|PERSON|politics
வன்னி_அரசு|PERSON|politics
ஜெய்|SUDDEN|death-related
ஜன_நாயகன்|FILM|film
இந்தியாவின்_விடுதலை_நாள்|RECUR|observance
விநாயக_சதுர்த்தி|RECUR|festival
பீம்ராவ்_ராம்ஜி_அம்பேத்கர்|RECUR|anniversary
டி._வி._வெங்கட்ராமன்|PERSON|politics
ஆ._ப._ஜெ._அப்துல்_கலாம்|RECUR|anniversary
மனோஜ்_பாரதிராஜா|SUDDEN|death-related
புஸ்சி_ஆனந்த்|PERSON|politics
சரண்யா_பாக்யராஜ்|SUDDEN|death-related
கோபால்சாமி_துரைசாமி|FILM|biopic-release
Martin_Group_(company)|BIZ|company
Tata_family|BIZ|family-business
Tata_Group|BIZ|company
Governor_of_the_Reserve_Bank_of_India|BIZ|economy
Essel_Group|BIZ|company
Essar_Group|BIZ|company
Torrent_Group|BIZ|company
Yash_Birla_Group|BIZ|company
Tamil_Nadu_Industrial_Development_Corporation|BIZ|economy
IDBI_Bank|BIZ|company
Volkswagen|BIZ|company
Spirit_Airlines|BIZ|company
Chennai_Metro|POLICY|infra-launch
Apple_Inc.|BIZ|product-launch
Aditya_Birla_Group|BIZ|company
Noida_International_Airport|POLICY|infra-launch
Noel_Tata|BIZ|company
Cursor_(company)|BIZ|company
Swiggy|BIZ|company
Zomato|BIZ|company
HMT_Limited|BIZ|company
Modi_Group|BIZ|company
The_Times_Group|BIZ|company
National_Stock_Exchange_of_India|BIZ|economy
Chennai_Parandur_Airport|POLICY|infra-launch
Pink_Line_(Namma_Metro)|POLICY|infra-launch
Air_India_Flight_171|RECUR|anniversary
"""

def build():
    rows = [l.split("|") for l in RAW.strip().splitlines()]
    lab = pd.DataFrame(rows, columns=["article", "type", "sub"])
    wd_fn = os.path.join(HERE, "wikidata_facts.csv")
    m_fn = os.path.join(HERE, "event_metrics.csv")
    lab["death_fix"] = ""
    if os.path.exists(wd_fn) and os.path.exists(m_fn):
        wd = pd.read_csv(wd_fn).drop_duplicates("article")
        m = pd.read_csv(m_fn)[["article", "peak_date"]].drop_duplicates("article")
        j = lab.merge(wd[["article", "P570", "desc"]], on="article", how="left").merge(m, on="article", how="left")
        for i, r in j.iterrows():
            if isinstance(r.get("P570"), str) and isinstance(r.get("peak_date"), str):
                for d in r["P570"].split(";"):
                    try:
                        gap = (pd.Timestamp(r["peak_date"]) - pd.Timestamp(d)).days
                    except Exception:
                        continue
                    if -1 <= gap <= 5:
                        lab.loc[i, "type"] = "SUDDEN"; lab.loc[i, "sub"] = "death"; lab.loc[i, "death_fix"] = d
        lab["desc"] = j["desc"]
    lab.to_csv(os.path.join(HERE, "labels.csv"), index=False, encoding="utf-8")
    return lab

if __name__ == "__main__":
    lab = build()
    print(lab.type.value_counts())
    print(lab[lab.death_fix != ""][["article", "death_fix"]].to_string())
