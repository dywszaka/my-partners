---
title: AI Cycle Source Ledger
artifact: true
type: source-ledger
domain: data
status: ongoing
created: 2026-06-03
updated: 2026-06-09
agent: investment-analyst-agent
tags:
  - source-ledger/ai-cycle
  - topic/ai-infrastructure
related:
  - "[[AI Cycle]]"
  - "[[AI Cycle Daily Notes]]"
source_notes: []
---

# AI Cycle Source Ledger

Data cutoff: 2026-06-03, Asia/Shanghai.

## Source Reliability Rules

- High: primary filings, SEC XBRL/companyfacts, official earnings releases, official investor presentations, or regulator/exchange filings where the metric directly matches the claim.
- Medium: official management commentary or reputable media summaries where the metric is clear but not directly auditable from a filing.
- Low: unresolved access, third-party estimates, ambiguous metric definitions, or inference that depends on missing assumptions.

## Sources Used On 2026-06-03

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Microsoft FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-04-29 | https://www.sec.gov/Archives/edgar/data/789019/000119312526191507/ | 2026 Q1 and FY2026 YTD PP&E purchase values | High |
| Meta Platforms 2026 Q1 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/1326801/000162828026028526/ | 2026 Q1 PP&E purchase value and 2025 Q1 comparison | High |
| Alphabet 2026 Q1 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000048/ | 2026 Q1 PP&E purchase value and 2025 Q1 comparison | High |
| Amazon 2026 Q1 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000014/ | 2026 Q1 productive-assets purchase value and 2025 Q1 comparison | High for metric; Medium for comparability |
| Oracle FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-03-11 | https://www.sec.gov/Archives/edgar/data/1341439/000119312526101045/ | FY2026 first nine months PP&E purchase value and prior-year comparison | High for metric; Medium for calendar-year comparability |

## Access Notes

- Direct website checks for Microsoft, Meta, Alphabet, and Amazon investor pages returned 403/challenge responses in this environment for several URLs.
- SEC companyfacts was accessible when queried slowly. Batch requests triggered non-JSON rate-limit responses, so future runs should throttle requests and validate JSON before parsing.
- Supply-side records for Micron, NVIDIA, Applied Materials, Lam Research, KLA, TSMC, and ASML are initialized as research targets rather than confirmed facts in `supply.csv`.

## Sources Added On 2026-06-04

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Micron FY2026 Q2 Form 10-Q / SEC companyfacts | 2026-03-19 | https://www.sec.gov/Archives/edgar/data/723125/000072312526000006/ | Micron first-half PP&E purchases and quarter revenue | High |
| Micron COMPUTEX 2026 press release PDF | 2026-06-01 | https://investors.micron.com/node/50566/pdf | AI memory/storage product readiness, HBM4/SOCAMM/RDIMM/SSD product signals | High for product claims; Medium for supply-cycle inference |
| NVIDIA Q1 FY2027 earnings release | 2026-05-20 | https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx | Data Center revenue and AI accelerator shipment-throughput signal | High |
| NVIDIA Q1 FY2027 Form 10-Q / SEC companyfacts | 2026-05-20 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/ | Productive-assets purchases and total revenue | High |
| Applied Materials FY2026 Q2 Form 10-Q / SEC companyfacts | 2026-05-21 | https://www.sec.gov/Archives/edgar/data/6951/000162828026037227/ | Wafer-fab-equipment revenue and PP&E purchases | High |
| Lam Research FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-04-23 | https://www.sec.gov/Archives/edgar/data/707549/000070754926000022/ | Wafer-fab-equipment revenue and productive-assets purchases | High |
| KLA FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/319201/000031920126000016/ | Process-control equipment revenue and PP&E purchases | High |
| ASML Q1 2026 financial results | 2026-04-15 | https://www.asml.com/en/news/press-releases/2026/q1-2026-financial-results | Lithography net sales, 2026 outlook, and order-demand commentary | High |
| TSMC Q4 2025 results / 2026 capital budget guidance | 2026-01-15 | https://pr.tsmc.com/japanese/news/3281 | 2026 capital budget guidance | High |
| TSMC Q1 2026 results | 2026-04-16 | https://pr.tsmc.com/schinese/news/3297 | Q1 2026 foundry revenue | High |
| Reuters via The Star: SK hynix capacity plan | 2026-06-02 | https://www.thestar.com.my/tech/tech-news/2026/06/02/sk-hynix-plans-to-double-wafer-capacity-in-next-five-years-group-chairman-says | SK hynix wafer capacity doubling target and bottleneck commentary | Medium |

## Sources Added On 2026-06-05

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Microsoft FY2026 Q3 earnings call | 2026-04-29 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3 | Calendar 2026 capex expectation and capacity-constraint commentary | High |
| Alphabet proposed equity capital raise release | 2026-06-01 | https://s206.q4cdn.com/479360582/files/doc_news/2026/Jun/01/attachments/2026-June-Alphabet-Equity-Capital-Raise-Press-Release-PDF.pdf | 2026 capex range, AI infrastructure funding, 2027 capex direction | High |
| Meta 2026 Q1 earnings release | 2026-04-29 | https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-First-Quarter-2026-Results/ | 2026 capex guidance range and reasons for guidance increase | High |
| Amazon 2026 Q1 earnings release | 2026-04-29 | https://s2.q4cdn.com/299287126/files/doc_earnings/2026/q1/earnings-result/AMZN-Q1-2026-Earnings-Release.pdf | AI-driven property/equipment spending and AI chip deployment figures | High |
| Oracle 2026 equity and debt financing plan | 2026-02-01 | https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Equity-and-Debt-Financing-Plan-for-Calendar-Year-2026/default.aspx | OCI expansion financing plan; not direct capex guidance | High for financing; Medium for capex inference |
| Datacentres.com power bottleneck report | 2026-05-31 | https://www.datacentres.com/news/ai-power-crisis-to-dominate-data-centre-markets-as-transformer-bottleneck-stretc-2026-05-31 | High-voltage transformer lead-time and possible capex deferral risk | Medium-low |
| TrendForce optical component capacity report | 2026-06-03 | https://www.trendforce.com/presscenter/news/20260603-13077.html | EML/CW-DFB laser diode capacity expansion for AI optical interconnects | Medium |
| TrendForce HBM pricing and wafer allocation report | 2026-06-02 | https://www.trendforce.com/presscenter/news/20260602-13074.html | HBM wafer allocation and bit-supply share estimate | Medium |
| WinBuzzer TSMC symposium summary | 2026-05-18 | https://winbuzzer.com/2026/05/18/tsmc-cowos-yields-top-98-as-capacity-expands-xcxwbn/ | CoWoS/SoIC capacity growth and yield claims; needs primary confirmation | Medium |

## Sources Added On 2026-06-06

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Vertiv Q1 2026 results | 2026-04-22 | https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-First-Quarter-with-Diluted-EPS-Growth-of-136-Adjusted-Diluted-EPS-Growth-of-83-Raises-Full-Year-Guidance/default.aspx | Revenue, organic growth, raised guidance and capacity expansion | High |
| Eaton Q1 2026 results | 2026-04-30 | https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-first-quarter-2026-results.html | Electrical orders, backlog, book-to-bill and data-center demand | High |
| Schneider Electric Q1 2026 revenues | 2026-04-30 | https://www.se.com/ww/en/about-us/investor-relations/financial-results/ | Energy Management organic growth and data-center demand | High |
| Siemens Energy Q1 FY2026 results | 2026-02-11 | https://www.siemens-energy.com/us/en/home/press-releases/earnings-release-q1-fy-2026.html | Grid Technologies orders, group backlog and U.S. data-center orders | High |
| Trane Technologies Q1 2026 results | 2026-04-29 | https://investors.tranetechnologies.com/news-and-events/news-releases/news-release-details/2026/Trane-Technologies-Reports-Strong-First-Quarter-Results-Raises-Full-Year-Revenue-and-EPS-Guidance/default.aspx | Bookings, revenue, backlog and commercial HVAC demand | High |
| Johnson Controls Q2 FY2026 results | 2026-05-06 | https://investors.johnsoncontrols.com/news/news-details/2026/Johnson-Controls-Reports-Strong-Q2-Results-Raises-FY26-Guidance/default.aspx | Orders, backlog, sales, guidance and data-center demand | High |
| EMCOR Q1 2026 results | 2026-04-29 | https://emcorgroup.com/investor-relations/press-releases/2026-news/emcor-group-inc-reports-first-quarter-2026-results | Revenue, RPO and raised guidance | High |
| Comfort Systems USA Q1 2026 results | 2026-04-23 | https://investors.comfortsystemsusa.com/news-releases/news-release-details/comfort-systems-usa-reports-first-quarter-2026-results | Revenue, organic growth, backlog and pipeline commentary | High |
| Quanta Services Q1 2026 results | 2026-04-30 | https://investors.quantaservices.com/news-events/press-releases/detail/396/quanta-services-reports-first-quarter-2026-results | Revenue, backlog, RPO and raised expectations | High |
| Sterling Infrastructure Q1 2026 results | 2026-05-04 | https://www.strlco.com/news/sterling-reports-record-first-quarter-results-and-raises-full-year-2026-guidance/ | Revenue, backlog and raised guidance | High |
| Equinix Q1 2026 results | 2026-04-29 | https://investor.equinix.com/news-events/press-releases/detail/1107/equinix-reports-first-quarter-results-and-raises-full-year | Revenue, bookings, backlog, guidance and capex | High |
| Digital Realty Q1 2026 results | 2026-04-23 | https://investor.digitalrealty.com/news-releases/news-release-details/digital-realty-reports-first-quarter-2026-results | Leasing, signed-not-commenced backlog and delivery lag | High |

## Sources Added On 2026-06-07

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Google and Intersect Texas announcement | 2026-06-04 | https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Google_Intersect_Texas_Announcement_-_June_2026.pdf | Meitner construction start, more than 1GW co-located power, and Haskell project construction/energy timing | High |

## Sources Added On 2026-06-08

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Tom's Hardware / Cleanview Energy report on Meta rapid-deployment structures | 2026-06-05 | https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-putting-up-tents-across-the-us-to-house-ai-servers-like-a-scene-out-of-the-movie-mad-max-structures-take-three-months-to-build-and-use-jet-engines-for-power | Meta rapid-deployment structures, New Albany permit/satellite timing, behind-the-meter power workaround | Medium |

## Sources Added On 2026-06-09

| Source | Date | Link | Supports | Confidence |
|---|---:|---|---|---|
| Samsung HBM4 commercial shipment release | 2026-02-12 | https://news.samsung.com/global/samsung-ships-industry-first-commercial-hbm4-with-ultimate-performance-for-ai-computing | HBM4 mass production, stable-yield claim and commercial customer shipments | High |
| Samsung HBM4E sample shipment release | 2026-05-29 | https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples | HBM4E customer sampling and forward product readiness | High |
| ASE automated panel-level packaging launch | 2026-05-26 | https://ase.aseglobal.com/press-room/310x310/ | Automated 310mm panel-level packaging for AI chiplet/ASIC/HBM integration | High |
