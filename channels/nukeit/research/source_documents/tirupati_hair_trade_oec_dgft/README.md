# Tirupati hair trade: OEC trade data and DGFT notification

**Supports:** reel idea **pil-3**, "Where your Tirupati hair goes". It is **Reel 4** in the reels brief (TIMELESS).

The fact-check is in `../../reels_topic_research_and_factcheck.json`, entry `verified` with id `pil-3`.

## Key figures these files back (BACI data via OEC, pulled 20 Oct 2026)

- India supplied about **84%** of world raw human hair exports (HS 0501): **$189.4M in 2024** ($195.5M in 2023).
- About **98%** of India's raw hair exports went to Myanmar ($185.4M).
- India shipped about 3,500 tonnes at an average of about $54/kg.
- In 2024 India exported **$578M** of processed hair (HS 6703), 83.5% of it to China, but only about **$7M** of finished wigs (HS 6704).
- China made **65.5%** of world wig exports: **$2.58B of $3.93B**.
- **DGFT Notification 59/2024-25 (10 Feb 2025):** raw human hair (ITC HS 05010010 and 05010020) moved from "Restricted" to "Prohibited". Export is allowed ("Free") only if the FOB value is US$65/kg or more.

The share figures were made with `../../analysis_scripts/oecsum.py`, for example (run from the repo root):

```
python -I channels/nukeit/research/analysis_scripts/oecsum.py channels/nukeit/research/source_documents/tirupati_hair_trade_oec_dgft/india_0501_all.json "Importer Country"
python -I channels/nukeit/research/analysis_scripts/oecsum.py channels/nukeit/research/source_documents/tirupati_hair_trade_oec_dgft/world_6704_exporters.json "Exporter Country"
```

## HS codes used

| OEC id | HS code | Product |
|---|---|---|
| 10501 | 0501 | Raw human hair (unworked) |
| 126703 | 6703 | Processed human hair (dressed or worked, for making wigs) |
| 126704 | 6704 | Wigs, false beards, eyebrows and similar |

Country codes in the queries: `asind` = India, `asmmr` = Myanmar (OEC calls it "Burma").

## Files and the exact API query behind each

Every query starts with `https://oec.world/api/olap-proxy/data.jsonrecords?cube=trade_i_baci_a_92&` and then adds the part below.

| File | Query part | What it holds |
|---|---|---|
| `india_0501.json` | `drilldowns=Year,Exporter+Country,Importer+Country&measures=Trade+Value&Exporter+Country=asind&HS4=10501&Year=2021,2022,2023` | India raw hair exports by buyer, 2021-2023 |
| `india_0501_all.json` | same as above with `Year=2019,2020,2021,2022,2023,2024` | India raw hair exports by buyer, 2019-2024 |
| `world_0501_exporters.json` | `drilldowns=Year,Exporter+Country&measures=Trade+Value&HS4=10501&Year=2023,2024` | World raw hair exports by country |
| `world_6703_exporters.json` | `drilldowns=Year,Exporter+Country&measures=Trade+Value&HS4=126703&Year=2023,2024` | World processed hair exports by country |
| `world_6704_exporters.json` | `drilldowns=Year,Exporter+Country&measures=Trade+Value&HS4=126704&Year=2023,2024` | World wig exports by country |
| `world_6704_importers.json` | `drilldowns=Year,Importer+Country&measures=Trade+Value&HS4=126704&Year=2024` | World wig imports by country, 2024 |
| `ind_126703.json` | `drilldowns=Year,Exporter+Country,Importer+Country&measures=Trade+Value&Exporter+Country=asind&HS4=126703&Year=2022,2023,2024` | India processed hair exports by buyer |
| `ind_126704.json` | same with `HS4=126704` | India wig exports by buyer |
| `mmr_126703.json` | same with `Exporter+Country=asmmr&HS4=126703` | Myanmar processed hair exports by buyer |
| `mmr_126704.json` | same with `Exporter+Country=asmmr&HS4=126704` | Myanmar wig exports by buyer |
| `q_10501.json` | `drilldowns=Year,Exporter+Country&measures=Trade+Value,Quantity&Exporter+Country=asind&HS4=10501&Year=2022,2023,2024` | India raw hair value and quantity (for the price per kg) |
| `q_126703.json` | same with `HS4=126703` | India processed hair value and quantity |

## Other files

| File | What it is | Source |
|---|---|---|
| `DGFT_notif59_raw_hair_2025-02-10.pdf` | DGFT Notification No. 59/2024-25, 10 Feb 2025 (1 page) | https://content.dgft.gov.in/Website/dgftprod/cda30880-9f9f-45b7-92d9-797596eae47f/Notification%2059%20-English.pdf |
| `DGFT_notif59_raw_hair_2025-02-10.png` | The same page as an image, made with `../../analysis_scripts/pdfimg.py` | from the PDF above |
| `PLEXCONCIL_hair_circular_2025.pdf` | PLEXCONCIL report on the first Human Hair Exporters' Meet (30 Jul, Digha). Backs: raw hair goes in bulk to Myanmar and Bangladesh; about 10 lakh jobs in West Bengal; about 2 lakh hawkers; Tamil Nadu named as a hub | https://plexconcil.org/public/custom/files/circulars/1754904487.pdf |

The two PDFs were recovered on 21 Oct 2026 from the chat-3 session's saved web fetches.

## Warnings (from the fact-check)

- **Do not quote ₹200 cr as a yearly figure.** It is TTD's auction income for 2011-12 only, and it is not export value. No current yearly TTD hair figure was found.
- **"Remy" means cuticles intact and running one way.** It does not mean "never coloured" (that is "virgin").
- **Myanmar mostly passes Indian hair on to China.** Do not say Myanmar makes the wigs.
- Use **BACI/OEC** numbers and name the source. Do not use the $169.23M (Parliament, secondhand) or $187.9M (Shiprocket) figures.
- Keep it respectful of faith. Put the joke on the friend's motta, never on the offering.
