---
title: AI Cycle Daily Notes
artifact: true
type: research-log
domain: data
status: ongoing
created: 2026-06-03
updated: 2026-06-09
agent: investment-analyst-agent
tags:
  - research-log/ai-cycle
  - topic/ai-infrastructure
related:
  - "[[AI Cycle]]"
source_notes:
  - "[[AI Cycle Source Ledger]]"
---

# AI Cycle Daily Notes

## 2026-06-03 Initial Baseline

Data cutoff: 2026-06-03, Asia/Shanghai.

### What Was Confirmed

Demand-side AI infrastructure capex proxy is accelerating strongly, based on SEC XBRL capex/profitable-asset purchase data for major cloud and AI infrastructure buyers.

Confirmed 2026 Q1 values:

| Company | Metric | 2026 Q1 value | 2025 Q1 comparison | YoY |
|---|---|---:|---:|---:|
| Microsoft | PP&E purchases | USD 30.876bn | USD 16.745bn | +84.39% |
| Meta | PP&E purchases | USD 18.997bn | USD 12.941bn | +46.80% |
| Alphabet | PP&E purchases | USD 35.674bn | USD 17.197bn | +107.44% |
| Amazon | Productive-assets purchases | USD 44.203bn | USD 25.019bn | +76.68% |

The four-company 2026 Q1 total is USD 129.750bn, versus USD 71.902bn in 2025 Q1, a YoY increase of about 80.45%. Amazon's metric is productive-assets purchases, so this total is directionally useful but not perfectly accounting-comparable.

Oracle separately reported FY2026 first-nine-month PP&E purchases of USD 39.170bn, versus USD 12.135bn for the comparable prior-year fiscal period, a YoY increase of about 222.79%. It is not added to the calendar-Q1 total because Oracle's fiscal period runs 2025-06-01 to 2026-02-28.

### What Was Not Yet Confirmed

The current run did not reliably extract supply-side facts for HBM/DRAM, foundry, advanced packaging, lithography, or wafer-fab equipment. Supply-side rows have been initialized in `supply.csv` as research targets only.

Priority supply checks for the next run:

- Micron: latest capex, HBM bit supply/capacity commentary, whether HBM output is sold out or supply constrained.
- SK hynix and Samsung: HBM capacity expansion, capex, customer qualification, and shipment timing.
- TSMC: 2026 capital budget, HPC/AI demand commentary, advanced packaging/CoWoS capacity expansion.
- ASML: net bookings, EUV demand, memory/logic split, commentary on AI/HBM-driven equipment demand.
- Applied Materials, Lam Research, KLA: orders/revenue/backlog by memory/foundry/logic and any AI/HBM/advanced packaging indicators.
- NVIDIA: accelerator supply commentary, inventory, purchase obligations, and data center segment growth.

### Cycle Read

Facts:

- Large AI infrastructure buyers are increasing physical infrastructure spending at a very high YoY rate in 2026 Q1.
- The confirmed demand-side evidence is much stronger than the confirmed supply-side evidence in this first run.

Reasonable inference:

- The AI infrastructure chain appears to be in an expansion phase where demand-side capex remains aggressive.
- Because supply-side confirmation is incomplete, it is not yet possible to conclude whether supply is catching up rapidly or whether bottlenecks remain severe.

Current evidence-bounded stage label:

- Demand side: aggressive expansion.
- Supply side: insufficient verified data in this run.
- Overall cycle label: expansion with unresolved supply response; not enough verified supply data to call late-cycle oversupply.

### Next Automation Run Instructions

On the next daily run, search for new disclosures since 2026-06-03 and update:

- [[capex.csv]] for new buyer capex disclosures or corrected AI-specific capex guidance.
- [[supply.csv]] for confirmed supply-side capacity, equipment, HBM, foundry, advanced packaging, and accelerator availability facts.
- [[AI Cycle Source Ledger]] with every new source and confidence label.
- This file with a concise daily change note and revised cycle-stage evidence boundary.

## 2026-06-04 Daily Update

Data cutoff: 2026-06-04 10:08 Asia/Shanghai.

### New Demand-Side Facts

No new confirmed hyperscaler/customer capex filings were added after the 2026-06-03 baseline. The demand-side baseline remains:

- Microsoft, Meta, Alphabet, and Amazon 2026 Q1 capex/productive-assets proxy total: USD 129.750bn, about +80.45% YoY.
- Oracle FY2026 first-nine-month PP&E purchases: USD 39.170bn, about +222.79% YoY.

### New Supply-Side Facts Added

Confirmed official/filing data added to `supply.csv`:

| Segment | Company | New fact | Confidence |
|---|---|---|---|
| HBM/DRAM | Micron | FY2026 first-half PP&E purchases were USD 11.776bn, about +62.18% YoY; quarter revenue was USD 23.860bn, about +196.30% YoY. | High for metric; Medium for HBM-specific inference |
| HBM/storage | Micron | COMPUTEX release says several AI memory/storage products are in high-volume production or sampling, including HBM4 36GB 12H and high-capacity SOCAMM/RDIMM products. | High for product claims |
| AI accelerators | NVIDIA | Q1 FY2027 Data Center revenue was USD 75.2bn, up 92% YoY; productive-assets purchases were USD 1.757bn, about +43.20% YoY. | High for revenue/capex metrics |
| Wafer fab equipment | Applied Materials | Latest quarter revenue was USD 7.910bn, about +12.82% YoY. | High |
| Wafer fab equipment | Lam Research | Latest quarter revenue was USD 5.841bn, about +23.75% YoY. | High |
| Process control | KLA | Latest quarter revenue was USD 3.415bn, about +11.49% YoY. | High |
| Lithography | ASML | Q1 2026 net sales were EUR 8.8bn; company expected 2026 net sales of EUR 36bn to EUR 40bn. | High |
| Foundry | TSMC | 2026 capital budget guidance was USD 52bn to USD 56bn; Q1 2026 revenue was NT$1,134.10bn. | High |
| HBM/DRAM | SK hynix | Reuters reported management target to double wafer capacity over five years, while bottlenecks could persist through 2030. | Medium |

### Cycle Read

Facts:

- The demand-side capex proxy remains extremely strong and broad across the major AI infrastructure buyers.
- Supply-side evidence is now stronger than yesterday: memory, accelerator, foundry, lithography, and wafer-fab-equipment data all point to expansion.
- Equipment and foundry investment signals are growing, but several key constraints remain only partly quantified: HBM output, advanced packaging/CoWoS capacity, power/data-center delivery, and Blackwell-class accelerator availability.

Reasonable inference:

- The AI infrastructure chain is still in an expansion phase, with both demand-side spending and supply-side investment rising.
- Supply is responding, but the SK hynix bottleneck comment and the need for advanced-packaging/HBM detail argue against assuming supply has already caught up.

Current evidence-bounded stage label:

- Demand side: aggressive expansion, unchanged from yesterday.
- Supply side: accelerating response, upgraded from "insufficient verified data" to "confirmed expansion with unresolved bottlenecks."
- Overall cycle label: mid-expansion with active capacity catch-up; not enough evidence yet to call broad late-cycle oversupply.

### Watch Items For Next Run

- Whether hyperscaler capex guidance is revised upward or downward in new filings/call transcripts.
- TSMC CoWoS/advanced packaging capacity figures, not just total capex.
- HBM shipment/capacity split across SK hynix, Micron, and Samsung.
- ASML net bookings and memory/EUV mix in the next release.
- Whether equipment revenue growth is converting into actual wafer starts or only backlog/order normalization.

## 2026-06-05 Daily Update

Data cutoff: 2026-06-05 10:06 Asia/Shanghai.

### New Demand-Side Facts Added

Today added full-year or forward capex/funding guidance that was not yet in `capex.csv`:

| Company | New fact | Source confidence | Interpretation confidence |
|---|---|---|---|
| Microsoft | Management expected about USD 190bn of calendar-year 2026 capex and expected capacity constraints to persist through at least 2026. | High | High |
| Alphabet | 2026 capex guidance range added at USD 180bn to USD 190bn; company also announced expected USD 80bn equity offerings to fund AI compute infrastructure and said 2027 capex should rise significantly versus 2026. | High | High |
| Meta | 2026 capex guidance range added at USD 125bn to USD 145bn, raised from USD 115bn to USD 135bn. | High | High |
| Amazon | Official Q1 release linked USD 59.3bn higher trailing-twelve-month property/equipment purchases mainly to AI investments and reported 2.1mn+ AI chips landed in the past 12 months plus one million+ NVIDIA GPUs to deploy from 2026. | High | Medium |
| Oracle | Official financing plan added: expected USD 45bn to USD 50bn gross proceeds in 2026 to build additional OCI capacity. This is funding, not direct capex guidance. | High for funding | Medium |

### New Supply-Side Facts Added

| Segment | New fact | Confidence |
|---|---|---|
| Data center power | Specialist media reported custom high-voltage transformer lead times above 36 months and possible 2026 capex deferral risk. | Medium-low |
| Optical interconnect | TrendForce estimated combined monthly EML and CW-DFB LD capacity will double to about 50.7mn units in 2026. | Medium |
| HBM/DRAM | TrendForce estimated top-three supplier HBM wafer input share will reach about 22% of total DRAM wafer input by end-2026, while HBM bit supply will be about 9% of total DRAM bit supply. | Medium |
| Advanced packaging | Secondary reporting of TSMC symposium materials says CoWoS/SoIC capacity may grow more than 80% annually through 2027; primary confirmation still needed. | Medium |

### Cycle Read

Facts:

- The demand-side capex picture is stronger after adding forward guidance: Microsoft, Alphabet, and Meta alone imply a very large 2026 AI infrastructure spending program, while Amazon and Oracle show continued AI infrastructure deployment/funding intensity.
- Supply-side signals also expanded: memory allocation, optical interconnect capacity, and advanced packaging are all being scaled.
- Power infrastructure is now a more explicit bottleneck in the file; transformer lead times are a separate constraint from chips, HBM, and advanced packaging.

Reasonable inference:

- The AI chain still looks like a capital-expenditure acceleration cycle, not a demand rollover.
- Supply is responding quickly in multiple layers, but the response is uneven. HBM share rising to 22% of DRAM wafer input and optical capacity doubling are strong supply responses; transformer lead times and the need for primary CoWoS capacity confirmation keep the bottleneck thesis alive.

Current evidence-bounded stage label:

- Demand side: aggressive expansion with forward guidance confirmation.
- Supply side: accelerating capacity catch-up, but bottleneck mix is shifting from only chips/HBM/packaging toward broader data-center infrastructure, especially power equipment.
- Overall cycle label: mid-expansion / capacity catch-up phase. The evidence still does not support a broad oversupply call; the more relevant near-term risk is execution delay and bottleneck migration across the stack.

### Watch Items For Next Run

- Primary TSMC source for CoWoS/SoIC capacity growth and yield claims.
- Whether power/transformer bottlenecks show up in company capex timing comments.
- Whether any hyperscaler revises 2026 capex after new financing or supply constraints.
- Whether HBM wafer allocation starts to crowd out conventional DRAM enough to create second-order pricing pressure.

## 2026-06-05 Scope Update: Power And Facility Delivery Companies

Added [[power-facility-delivery.csv]] as a separate collection track for companies responsible for power equipment, cooling, electrical/mechanical contracting, grid work, site infrastructure, and data center facility delivery.

Purpose:

- Use revenue growth, order growth, backlog, book-to-bill, remaining performance obligations, guidance, and project pipeline changes to judge whether physical data-center expansion is still accelerating, plateauing, or rolling over.
- Track future project indicators separately from current revenue because revenue can stay high after new project starts have already slowed.
- Look specifically for signs of peak or slowdown: backlog decline, book-to-bill below 1, guidance cuts, project cancellations, delayed energization, lower leasing, shrinking signed-not-open backlog, normalized lead times, or management comments that data center growth is decelerating.

Initial coverage universe:

- Power equipment: Vertiv, Eaton, Schneider Electric, ABB, Siemens Energy.
- Cooling/HVAC: Trane Technologies, Johnson Controls.
- Electrical/mechanical and grid contractors: EMCOR, Comfort Systems USA, Quanta Services, Sterling Infrastructure.
- Data center operators/developers: Equinix, Digital Realty.

Daily automation should add confirmed rows to this file when new filings, earnings releases, call transcripts, investor presentations, or credible industry sources update these metrics.

## 2026-06-06 Daily Update

Data cutoff: 2026-06-06 10:01 Asia/Shanghai.

### New Facts

No material new hyperscaler capex or semiconductor-supply disclosure was confirmed since the prior run. Today established the first company-level baseline for power and data-center facility delivery using the latest official quarterly disclosures.

Representative forward indicators:

| Company | Current delivery indicator | Forward indicator | Initial read |
|---|---|---|---|
| Vertiv | Revenue +30.1%; organic sales +22.6% | Raised 2026 organic-growth guidance to 29%-31% | Accelerating |
| Eaton | Electrical growth remains strong | Electrical backlog +48%; Americas orders +42%; book-to-bill 1.2 | Accelerating |
| Trane | Revenue +6% | Bookings +27%; applied-equipment bookings above +160% | Future demand outpacing current revenue |
| Johnson Controls | Sales +8% | Orders +30%; backlog +26% to USD 20bn | Accelerating |
| EMCOR | Revenue +19.7% | RPO +32.9% to USD 15.62bn | Future workload outpacing revenue |
| Comfort Systems USA | Revenue +56.8%; organic +51% | Backlog +80.7% to USD 12.45bn | Accelerating despite high burn rate |
| Quanta Services | Revenue +26.3% | Backlog +37.4% to USD 48.5bn | Accelerating |
| Sterling Infrastructure | Revenue +92% | Signed backlog +78%; combined backlog +131% | Accelerating |
| Equinix | Revenue +9.8% | Record first-quarter bookings and backlog; guidance raised | Expanding |
| Digital Realty | Strong leasing | USD 1.8bn signed-not-commenced backlog with 19-month lag | Expansion already contracted into future periods |

### Peak / Rollover Test

Verified facts:

- Across the companies with comparable data, forward indicators generally grew faster than current revenue.
- Eaton's electrical book-to-bill was above 1, while multiple contractors and cooling suppliers reported record or sharply higher backlog.
- Both Equinix and Digital Realty reported strong leasing/backlog, indicating projects already contracted but not yet revenue-producing.

Reasonable inference:

- Physical data-center construction and delivery have not reached a broad revenue peak in the latest reported quarter.
- The stronger signal is continued acceleration: orders and backlog are still replenishing faster than revenue recognition for many representative suppliers.
- Delivery constraints can delay revenue without reducing underlying demand; this is visible in Digital Realty's 19-month signed-not-commenced lag and the previously recorded transformer lead-time evidence.

Uncertainties:

- Aggregate backlog can include non-data-center projects, especially at Eaton, Siemens Energy, Quanta and EMCOR.
- ABB has not yet been populated with a directly comparable numeric baseline.
- A true peak may first appear in bookings, book-to-bill and new project starts before revenue slows; quarterly revenue alone is a lagging indicator.

### Cycle Read

- Demand-side capex: aggressive expansion.
- Chip/equipment supply: accelerating capacity catch-up with remaining HBM, packaging and power constraints.
- Power/facility delivery: no broad peak signal; bookings and backlog indicate continued expansion.
- Overall stage: mid-expansion / active physical build-out. Current evidence points more toward delayed delivery and backlog conversion than toward declining future project demand.

### Leading Reversal Signals

Future runs should notify on any combination of:

- Book-to-bill below 1 for two consecutive quarters.
- Backlog or RPO declining YoY while revenue still grows.
- New bookings, leasing or signed-not-commenced backlog falling materially.
- Guidance cuts attributed to cancellations or weaker demand rather than supply delays.
- Project pipeline MW declining, energization dates moving out, or customers releasing reserved capacity.

## 2026-06-07 Daily Update

Data cutoff: 2026-06-07 18:01 Asia/Shanghai.

### New Confirmed Fact

- Google and Intersect officially announced construction of the Meitner Energy Center in Gray and Roberts Counties, Texas. The data center is being built alongside more than 1GW of wind, solar and battery systems, with a minority of demand supported by on-site gas.
- The same official release says Google's Haskell County data center has begun construction; its co-located 640MW solar and 1.3GWh storage project is scheduled to begin operations in June 2026.

Source: Google and Intersect press release dated 2026-06-04. Confidence: High.

### Cycle Read

Verified fact:

- At least two Google/Intersect Texas sites have moved into construction or near-term energy operation, so the latest evidence is physical execution rather than only announced capex or leasing.

Reasonable inference:

- Power scarcity is changing project architecture toward simultaneous or co-located energy and compute construction.
- This supports continued physical build-out, while also showing that grid interconnection constraints are material enough for hyperscalers to internalize more energy-development responsibility.

No change to the overall stage:

- Demand side: aggressive expansion.
- Chip/equipment supply: accelerating capacity catch-up.
- Power/facility delivery: active build-out with power-first workarounds; no broad peak signal.
- Overall stage: mid-expansion / active physical build-out.

## 2026-06-08 Daily Update

Data cutoff: 2026-06-08 18:02 Asia/Shanghai.

### New Confirmed / Medium-Confidence Fact

- Tom's Hardware, citing Cleanview Energy permit and satellite tracking, reported that Meta has built or is constructing three rapid-deployment data center sites using tent-like structures.
- At New Albany, Ohio, reported permits show construction beginning in April 2026 and recent satellite images showing the structures already completed.
- The same report says Meta is using behind-the-meter turbines at the Ohio site, allowing faster compute deployment without waiting fully on grid power.

Source: Tom's Hardware / Cleanview Energy report dated 2026-06-05. Confidence: Medium, because the report is reputable and cites permits/satellite imagery, but it is not a Meta filing or official project release.

### Cycle Read

Verified / sourced fact:

- Hyperscalers are not only increasing capex and signing energy deals; at least Meta is reportedly changing the physical deployment model itself to shorten build time.

Reasonable inference:

- This is another sign that the bottleneck is not demand. The pressure point is delivery speed: buildings, power, cooling and interconnection are being redesigned or bypassed to get AI capacity online faster.
- Rapid-deployment structures and behind-the-meter generation support the current "active physical build-out" label and reduce the likelihood that near-term revenue has already peaked for power/facility suppliers.

No change to the overall stage:

- Demand side: aggressive expansion.
- Chip/equipment supply: accelerating capacity catch-up.
- Power/facility delivery: active build-out with more workaround behavior.
- Overall stage: mid-expansion / capacity catch-up, with delivery bottlenecks driving non-standard construction methods rather than broad project retrenchment.

## 2026-06-09 Daily Update

Data cutoff: 2026-06-09, Asia/Shanghai.

### New Facts Added

No new material hyperscaler capex revision or power/facility revenue-peak signal was confirmed today. Three previously missing official supply-side milestones were added:

- Samsung announced HBM4 mass production and commercial customer shipments on 2026-02-12. Confidence: High.
- Samsung announced shipment of 12-layer HBM4E samples to major global customers on 2026-05-29. Confidence: High; sampling is not mass production.
- ASE launched an automated 310mm panel-level packaging capability on 2026-05-26 for heterogeneous integration involving chiplets, ASICs and HBM. Confidence: High for the launch; installed capacity and utilization were not disclosed.

### Cycle Read

Verified facts:

- HBM supply response now has evidence from all three major memory suppliers in the tracking set: SK hynix capacity plans, Micron capex/product rollout, and Samsung HBM4 production plus HBM4E sampling.
- Advanced packaging supply is broadening beyond TSMC CoWoS through OSAT investment and new panel-level processes, though comparable capacity figures remain unavailable.
- Power and facility-delivery indicators remain unchanged from the latest quarterly baseline: orders and backlog generally exceed current revenue growth, with no broad rollover signal.

Reasonable inference:

- The semiconductor supply response is becoming broader and more credible, especially in HBM and packaging.
- This reduces the probability that HBM technology readiness alone remains the dominant bottleneck, but does not prove adequate qualified volume. Customer qualification, yield, packaging capacity and power delivery remain coupled constraints.

Current evidence-bounded stage:

- Demand side: aggressive expansion.
- Semiconductor supply: accelerating catch-up, with HBM product readiness improving.
- Power/facility delivery: active build-out; no broad peak signal.
- Overall: mid-expansion / capacity catch-up. No evidence today supports a broad oversupply or revenue-peak conclusion.
