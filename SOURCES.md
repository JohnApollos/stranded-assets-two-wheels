# Public-source retrieval and evidence notes

Source retrieval snapshot: **16 December 2026**, with citation metadata
verification completed on **18 December 2026**. Links below were retrieved
from the public web or public downloads; no login bypass or private lender data
was used. The machine-readable source index and extracts are in
[`data/source_register.csv`](data/source_register.csv),
[`data/external_observations.csv`](data/external_observations.csv) and
[`data/knbs_epra_registration_comparison.csv`](data/knbs_epra_registration_comparison.csv),
and [`data/market_price_observations.csv`](data/market_price_observations.csv).
The currently verified source/input checksums are in
[`outputs/source_hash_manifest.csv`](outputs/source_hash_manifest.csv). The
manifest distinguishes **Class A** retained, privacy-minimized extracts,
whose contents can be re-hashed and checked by a third party, from **Class B**
response-body hashes where the body was not retained. Class B attests only to
the response observed on the capture date; it cannot be independently
re-verified from this repository. Local project-input hashes are identified
separately and are not represented as external-source snapshots. The manifest
includes the EPRA PSSR response hash, local analysis-input CSVs, two retained
privacy-minimized extracts, one HTTP 403 retrieval, a journal article whose
DOI and publisher metadata were verified but whose full text was not retained,
and an underlying open dataset whose DOI metadata was verified without
downloading the dataset. Some companion links in the source register were not
separately retrieved or hashed. The retained extracts preserve only the
specific public facts needed for this analysis.

## Retrieved sources

| ID | Source and public link | Retrieval and use |
|---|---|---|
| `EPRA_PSSR_2026` | [EPRA — Report on Promotion of Supply-Side Regulatory Measures for Electric Two- and Three-Wheelers (PDF)](https://www.epra.go.ke/sites/default/files/2026-12/PSSR-Report.pdf) | Primary source for the 2010–2025 ICE registration cohorts, Weibull survival parameters, retirement recommendation, and published fleet check. Tables 4-13, 5-1, 6-3, and 6-4; Section 5.4.3; and Annex A9 support the actual/projected market comparisons, policy-design, infrastructure-unit, Nepal-precedent, and readiness-gate context. Privacy-minimized extracts of the used facts are in `data/snapshots/epra_policy_extract_2026-12-16.md`. |
| `MOGO_TERMS` | [Mogo Kenya — Boda Boda Financing](https://www.mogo.co.ke/boda-boda) | Official product page: minimum down payment from 20%, terms of 52–78 weeks, and starting deposits shown for used/new bikes. Advertised terms are not a representative loan distribution. |
| `MOGO_ESG_2025` | [Mogo Kenya — 2025 ESG & Impact Report notice](https://www.mogo.co.ke/news/44/report2025) | Company report page says more than 72,000 mobility assets financed across 36 counties in Kenya in 2025. The category is not limited to motorcycles. |
| `ELEVING_Q3_2026` | [Eleving Group 9M/Q3 2026 report (Nasdaq Baltic)](https://nasdaqbaltic.com/market/upload/reports/elev/2026_q3_en_con.pdf) | Primary listed-group report: group net loan portfolio and country distribution include Kenya. Kenya's reported portfolio is not an ICE-motorcycle-only balance or an age/tenor distribution. |
| `EPRA_STATS_2026` | [EPRA Energy & Petroleum Statistics Report 2026 (PDF)](https://epra.go.ke/sites/default/files/2026-09/Energy%20%26%20Petroleum%20Statistics%20Report%202026.pdf) | Official report records 12.25 GWh e-mobility electricity consumption for the year to June 2026 (+143.01% y/y), 543 tariff customers in one narrative section, and 143 TOU tariff beneficiaries in another. It describes a 50% off-peak discount and says the 15,000 kWh cap was removed effective 1 July 2026. Table 2.5 also lists differentiated base bands; reconcile the schedule and customer definitions before modelling. |
| `MOGO_FUNDING_NEWS` | [The Star — Mogo doubles local bank funding](https://www.the-star.co.ke/business/2026-11-11-mogo-doubles-local-bank-funding-to-sh16bn-as-kenyan-institutional-investors-deepen-support); [Daily Handle — Mogo expands local funding](https://dailyhandle.co.uk/news/business/banking/2026/11/mogo-expands-funding-to-kes-9-billion-73-5m-locally/) | Secondary reporting on local facilities, portfolio growth, and a GCR-attributed boda-boda NPL ratio. It does not disclose loan collateral age or residual-value exposure. |
| `WATU_ESG_2025` | [Watu — ESG performance in 2025](https://watu.com/from-delivery-to-direction-reflecting-on-watus-esg-performance-in-2025/) | Company's 65,000-plus mobility-asset figure is group-wide; the article also reports 4,988 electric/eco-friendly vehicles financed in 2025. Neither is a Kenya ICE-bike loan count. |
| `WATU_LOGBOOKS` | [Tech-ish — Watu logbook distribution](https://tech-ish.com/2025/03/26/watu-gps-trackers-kenya/) | Reports more than 70,000 uncollected logbooks being returned to customers who had completed repayment. This does **not** show 70,000 live loans or active collateral documents. |
| `WATU_KENYA_8000` | [Swala Nyeti — Watu's 2025 mobility financing](https://swalanyeti.co.ke/business/article/11391/0733206352) | Secondary press report of about 8,000 Kenya mobility assets; not independently confirmed in Watu's group ESG disclosure. |
| `WATU_DEPOSIT_NEWS` | [Hivileo — Watu deposit change](https://www.hivileo.co.ke/riders-to-pay-lower-deposit-as-watu-cuts-motorcycle-financing-cost) | Secondary report of October 2026 changes. Treat the customer/deposit terms as an advertised campaign pending direct lender confirmation. |
| `WB_EBODA_2026` | [World Bank — E-Bodas are reshaping Kenya's transport labor market](https://blogs.worldbank.org/en/africacan/e-bodas-are-reshaping-kenyas-transport-labor-market) | Retrieved full blog (2 April 2026): reports an eight-week pilot using GPS, platform data and driver surveys; 37% productivity change, doubled energy efficiency, 40% more working hours, +70 km/day and +4.6 km/h. These are pilot effects, not national rider averages. The blog links the underlying report at [World Bank Documents](https://hdl.handle.net/10986/44406). |
| `VIFFA_BODA_BOOM` | [Viffa Consult — Kenya's New Boda-boda Boom (PDF)](https://www.viffaconsult.co.ke/wp-content/uploads/2025/05/BODA-BOOM-REPORT-UPDATED-.pdf) | Downloaded and text-extracted. Report describes a 1,200-operator survey across six associations and a local-financier TCO case study. It flags self-report and sampling limitations; use its earnings/TCO only as reported scenario evidence. The KSh 60bn fuel-tax figure is attributed to KIPPRA by Viffa but was not independently verified here. |
| `KIPPRA_BODA_2022` | [KIPPRA — Five Strategies to Regulate the Boda-Boda Transport Subsector in Kenya](https://kippra.or.ke/five-strategies-to-regulate-the-boda-boda-transport-subsector-in-kenya/) | Direct KIPPRA blog (23 August 2022) states estimated KSh 60bn annual fuel taxes and KSh 300 average daily fuel spend. This verifies the attribution but is a 2022 estimate, not a current audited tax receipt. |
| `STRATFORD_BOOYSEN_2026_FUEL_ECONOMY` | [ScienceDirect article record — On-road fuel economy of Nairobi boda-boda motorcycle taxis from fill-to-fill telematics](https://doi.org/10.1016/j.aftran.2026.100114) | Crossref metadata confirms the PII `S2950196226000384`, article title, authors, journal, volume 4 and article number 100114. EPRA cites this work for its empirical 3.02 L/100 km motorcycle baseline and 2.93–3.15 urban/peri-urban range (PSSR §2.4.2, §3.5, Table 4-6 note, Table 4-18 note, §6.2 and Annex A2). The full article was not retained; its fuel-economy values are not inputs to this collateral model and neither the paper nor dataset is redistributed here. |
| `MBUTURA_DATASET_2025` | [Mendeley Data — Nairobi Motorcycle Transit Comparison Dataset: Fuel vs. Electric Vehicle Performance Tracking (2023)](https://doi.org/10.17632/nv3rkn24zv.1) | DataCite metadata identifies this public 2025 dataset and its CC BY 4.0 rights. It is the underlying open dataset referenced by Stratford and Booysen; it was not downloaded, retained, or used as an input to this project. |
| `EMAK_2025` | [EMAK — Electrifying Kenya's Transportation Sector (2025 PDF)](https://e-mobilitykenya.org/wp-content/uploads/2025/07/Emak-2025-White-Paper-FINAL.pdf) | Downloaded and text-extracted. Table 1 reports 4,862 new electric motorcycles in 2024 and 8,097 cumulative 2018–2024; Table 3 gives 7.07% for 2024. The paper attributes its registration table to NTSA; reconcile with KNBS/EPRA definitions before combining. |
| `KNBS_2026` | [KNBS — 2026 Economic Survey page](https://www.knbs.or.ke/reports/2026-economic-survey/), [Table 13.4 workbook](https://www.knbs.or.ke/wp-content/uploads/2026/10/Chapter-13-Transportation-and-Storage.xlsx) | Official workbook retrieved. Table 13.4, sourced to NTSA, reports annual motor/autocycle and three-wheeler registrations; extracted into the comparison CSV. |
| `JIJI_2012_BOXER` | [Jiji — 2012 Bajaj Boxer listings](https://jiji.co.ke/motorcycles-and-scooters/bajaj-boxer-2012) | Three 2012 local-used Bajaj Boxer direct listings were captured at KSh 45,000, 53,000 and 75,000. Vehicle-specific details, displayed listing dates, and URLs are in `market_price_observations.csv` and `data/snapshots/jiji_listing_extracts_2026-12-16.md`. |
| `JIJI_USED_AGE_BAND_2026` | [Jiji — used motorcycle listings](https://jiji.co.ke/motorcycles-and-scooters) | Three additional usable direct listings were captured: 2011 Bajaj Boxer 150 UG at KSh 62,000; 2013 Honda SP 125 at KSh 55,000; and 2014 TVS HLX 125 at KSh 95,000. A 2012 listing at KSh 54,000 was excluded because its description ambiguously mentions another bike. The six-listing sample is used only as a scenario-band plausibility check; the medians are KSh 58,500 across all six and KSh 55,000 excluding the modified 2014 TVS. It is not representative transaction evidence or a market valuation. |
| `CARGEN_HLX_PRICE_LIST` | [Car & General — HLX 150-4G](https://cargen.com/product/hlx-150-4g/), [HLX 150 5 Gear](https://cargen.com/product/hlx-150-5-gear/), [HLX 150X 5G](https://cargen.com/product/hlx-150x-5g/) | Dealer product pages retrieved 16 December 2026 list KSh 199,500, 204,600 and 207,200 respectively, inclusive of VAT as displayed. These are mutable dealer list prices, not transaction prices or guaranteed quotes. |
| `CARGEN_BOXER_PRICE_COMPARISON` | [Car & General — TVS HLX 150 vs Boxer 150](https://cargen.com/news/blog/tvs-hlx-150-vs-boxer-150-kenya/) | Dealer comparison article reports KSh 195,960 for Bajaj Boxer BM 150UG, attributed to Bajaj East Africa. The current Bajaj product page retrieved here did not display a cash price. |
| `XTRA_ROAM_PRICE_2026` | [Smart Shopping Kenya — Roam Air review](https://www.xtra.co.ke/news/roam-air-review-in-kenya-price-range-charging-battery-running-costs) | Secondary article dated 30 September 2026 reports approximate single-battery cash prices of KSh 295,000–350,000 and dual-battery prices of KSh 380,000–420,000. Not a current manufacturer quotation; configuration and battery ownership need confirmation. |
| `MOBILITY_RISING_EV_PRICE` | [Mobility Rising — Roam launches new motorcycle model](https://www.mobility-rising.com/p/roam-launches-new-model-of-its-pioneer-motorcycle) | Specialist-sector newsletter dated 11 June 2025 reports Roam Air Gen 2 at KSh 296,000 and competing model prices. Older and secondary; package and battery details are not stated. |
| `ROAM_FORTUNE_CREDIT_2025` | [Roam — Fortune Credit financing programme](https://www.roam-electric.com/newsletter-roam-partner-with-fortune-credit) | Primary company announcement dated 9 July 2025 states KSh 25,000 deposit and KSh 527 daily for 24 months, with motorcycle and battery ownership, insurance, health cover and charging access. The financed bundle is not a comparable cash price. |
| `MKOPA_BOLT` | [M-KOPA/Bolt electric motorcycle announcement](https://www.m-kopa.com/newsroom/bolt-and-m-kopa-launch-electric-motorcycles-in-kenya-to-improve-driver-earnings-and-combat-climate-change) | Company announcement (22 April 2024): planned 5,000-bike rollout over three years and KSh 10,000–15,000 access through financing/partners. These are plans/marketing claims, not realized fleet counts or cash prices. |
| `NCBA_BASIGO` | [BasiGo/NCBA electric-van financing announcement](https://www.basi-go.com/in-the-news/basigo-and-ncba-partner-to-finance-1000-electric-vans-for-kenyas-psv-market) | Company announcement (26 August 2026): plan for 1,000 vans; up to 90%/60 months for SACCOs and established PSV companies, and 80%/48 months for individual SACCO members. Adjacent commercial-vehicle terms only. |
| `KRA_VAT_ACT_2026` | [KRA-hosted Value Added Tax Act, 2026 (PDF)](https://www.kra.go.ke/images/publications/Value-Added-Tax-Act-2026.pdf) | Downloaded and text-extracted. Second Schedule item 30 lists supply of motorcycles under tariff 8711.60.00 as zero-rated, citing Finance Act 2023. The proposal's assertion that Finance Act 2026 moved electric motorcycles from zero-rated to exempt is contradicted by this consolidated text. |
| `EPRA_PETROL_2025` | [EPRA December 2025–January 2026 price-cycle release](https://www.epra.go.ke/index.php/maximum-retail-petroleum-prices-kenya-period-15th-december-2025-14th-january-2026) | Official release and PDF located. The Nairobi Super Petrol maximum is KSh 184.52/L for 15 December 2025–14 January 2026; this differs from the proposal's KSh 178.28/L claim and is a specific historical price cycle. |
| `NEMA_EPR_2024` | [NEMA — Sustainable Waste Management (EPR) Regulations, 2024 PDF](https://nema.go.ke/wp-content/uploads/2025/06/LN176_2024.pdf), [Kenya Law text](https://kenyalaw.org/akn/ke/act/ln/2024/176/eng@2024-12-06) | Official PDF downloaded and text-extracted. The First Schedule lists electrical/electronic equipment and batteries/accumulators; application to particular motorcycle/battery products needs legal review. |
| `E_MOBILITY_POLICY` | [Ministry of Roads and Transport — National E-Mobility Policy PDF](https://www.transport.go.ke/sites/default/files/Emobility%20Policy%20Final.pdf) | Official policy downloaded and text-extracted. It states a target that all motorcycles on the road be electric by 2050 and summarizes the road-maintenance fuel-levy issue. It does not itself specify the proposed 15-year rule. |
| `MOGO_COMPLAINTS_NEWS` | [Eastleigh Voice — parliamentary scrutiny report](https://eastleighvoice.co.ke/news/416329/mogo-faces-parliamentary-grilling-over-110-complaints-of-predatory-lending-to-boda-boda-riders) | Secondary report says a committee received 110 complaints. These are allegations/inquiry material, not established findings and not evidence for the collateral model. |
| `EPRA_TARIFF_SECONDARY` | [Streamline — e-mobility tariff coverage](https://streamlinefeed.co.ke/news/epra-gazette-notice-sets-half-price-off-peak-ev-charging-tariff); [Khusoko — EPRA removes e-mobility tariff cap](https://ftp.khusoko.com/2026/09/21/epra-removes-e-mobility-tariff-cap-2026/) | Secondary sources identify Gazette Notice 15188 (18 September 2026) and report KSh 16/kWh standard / KSh 8/kWh off-peak. EPRA's own FY2025/26 report independently confirms the 50% off-peak TOU discount and cap removal, but gives a July 1 effective date and tariff bands that need reconciliation. |

## Reconciliation and source-quality issues

1. **KNBS versus EPRA registration series:** Table 13.4 in the 2026 KNBS
   workbook reports 241,763 motor/autocycles for 2025, while EPRA's 2025
   cohort input is 128,512 ICE two-wheelers. The categories are not identical
   (KNBS does not disaggregate that row by fuel; EPRA's input is ICE-only and
   described as reconciled). The series are retained separately in
   `knbs_epra_registration_comparison.csv`; do not splice them until NTSA
   definitions and reconciliation rules are established.
2. **Watu logbooks:** the 70,000 figure is reported as documents being
   distributed to customers who had completed repayment, not a count of
   outstanding loans secured by retained logbooks.
3. **Income and operating costs:** Viffa's 1,200-person survey and local
   financier case study are useful scenario inputs but have sample/recruitment
   and self-report limitations. The World Bank findings describe a specific
   e-boda business-model pilot. Neither supports treating all riders as a
   homogeneous income population.
4. **VAT:** status is contested across the materials. EPRA's PSSR describes a
   move to exemption from 1 July 2026; the KRA-hosted consolidated VAT Act
   lists motorcycles under tariff 8711.60.00 in the zero-rated schedule, and
   press reporting says the proposed reclassification was dropped. Do not
   select one interpretation silently; flag the conflict and keep VAT out of
   load-bearing replacement-price calculations until the enacted Finance Act
   text and applicable notices are reconciled.
5. **No lender age profile is public in the sources retrieved.** Portfolio
   totals, annual assets financed, deposits and NPLs do not reveal what share
   of ICE motorcycles is aged 12–15, loan outstanding at forced retirement,
   or residual value. Those outputs must remain explicit scenarios, not
   measured lender exposure.
6. **EPRA tariff metrics need definition-level reconciliation:** the 2026
   statistics report narratively cites 543 e-mobility tariff customers but
   separately reports 143 tariff beneficiaries. It also says the 15,000 kWh
   cap removal was effective 1 July 2026, while secondary reports identify a
   Gazette notice dated 18 September. Do not combine these counts or dates
   without the underlying schedule and tariff definitions.
7. **Replacement-price evidence is heterogeneous:** Car & General product
   pages retrieved on 16 December list three new TVS models at KSh 199,500–
   207,200, while its September comparison article reports slightly different
   list prices. The Jiji sample now contains six usable direct asking listings
   across three models and model years 2011–2014. They are used only as a
   scenario-band plausibility check, not valuation evidence; the sample
   medians are KSh 58,500 across all six and KSh 55,000 excluding the modified
   2014 TVS. Electric-bike prices are from secondary sources and vary with
   battery/configuration; the official Roam finance offer bundles insurance,
   health cover and charging access. None of these observations is a
   transaction-price panel. No complete-motorcycle scrap quote was verified.
8. **EPRA bibliography omission:** the PSSR cites Stratford and Booysen
   (2026) in its text and tables for the 3.02 L/100 km empirical motorcycle
   baseline, but Chapter 11 does not provide a complete reference for that
   article. This repository cites EPRA as the proximate source for the
   modelled fleet inputs and gives the underlying article's verified DOI,
   `10.1016/j.aftran.2026.100114`. The article is citation context only; its
   fuel-economy value is not a collateral-model input.

## Still requiring primary-source retrieval or verification

- The original EPRA Gazette Notice 15188 for the September 2026 e-mobility
  tariff, including why the Gazette date is September while EPRA's annual
  report says the cap change was effective from 1 July.
- A current EPRA petrol-price cycle if fuel prices are later included in rider
  operating-cost scenarios; the existing KSh 184.52/L value is for the
  15 December 2025–14 January 2026 Nairobi price cycle only.
- A current update to KIPPRA's 2022 fuel-tax/fuel-spend estimate; the 2022
  source is verified but should not be treated as a current receipt.
- Direct lender confirmation/source for Watu's October 2026 deposit offer and
  the Kenya-specific 8,000-assets figure.
- Full text of the Stratford & Booysen article remains unavailable in this
  repository. Its DOI and bibliographic record are verified; a separate
  source is still needed for the proposal's KSh 1,000/day and KSh 300/day
  rider-economics figures.
- Optional current first-party electric-bike cash quote for context; it is
  not a release gate. The available six-listing asking-price snapshot is
  limited to scenario-band plausibility and does not support a market
  valuation or transaction-price estimate.
