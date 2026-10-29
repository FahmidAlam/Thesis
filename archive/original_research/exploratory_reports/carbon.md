
## 6. Carbon- and Energy-Aware Computing for Sustainable Data Centers & Edge Systems

**Research problem.** Data centers and large-scale computing (including AI training/inference) consume enormous and growing amounts of electricity and water. Grid carbon intensity varies significantly by time and location — so the research question is: how do you schedule, place, and scale computation to minimize carbon/water footprint while respecting cost, latency, and correctness constraints?

**Why it matters now.** This has become a first-class systems research topic at the very top venues: CarbonScaler won **Best Student Paper at ACM SIGMETRICS 2024**, and GAIA (carbon-cost tradeoff optimization) was published at **ASPLOS 2024** ([UMass Amherst, Hanafy et al.](https://people.cs.umass.edu/~whanafy/projects/1_project/)); more recent 2025–2026 work extends this to water footprint and workflow-level carbon-aware scheduling (ICPP '25, SoCC '25/'26) ([GreenDirector, arXiv:2609.12602](https://arxiv.org/pdf/2609.12602)).

**Why it will remain important.** Climate commitments, energy costs, and the sheer scale of AI-driven compute growth make this a structurally durable research direction — it's not tied to any one technology trend and will matter as long as computing consumes non-trivial global energy.

**Current activity and maturity.** Rapidly maturing: multiple new systems (CarbonScaler, CarbonFlex, GAIA) and a growing set of dedicated venues/workshops (LOCO — Low Carbon Computing workshop; IGSC — Green and Sustainable Computing conference) indicate an area transitioning from niche to mainstream within systems research.

**Influential recent work.** CarbonScaler (SIGMETRICS 2024, Best Student Paper); GAIA (ASPLOS 2024); SPADE signal-aware DAG scheduling (OSDI 2026); Green Scheduling on the Edge (Euro-Par 2025); water-footprint studies of data centers (SoCC 2025/2026).

**Venues.** SIGMETRICS, ASPLOS, OSDI/EuroSys, SoCC, IGSC, Euro-Par, and the ACM GREENS/LOCO workshops (good, less-competitive entry points).

**Competitiveness.** High at SIGMETRICS/ASPLOS/OSDI; the workshop tier (LOCO, GREENS, IGSC) is realistically achievable for a strong undergraduate thesis and still a legitimate, citable publication venue.

**Undergraduate thesis potential.** Strong — you can build a carbon-aware job scheduler simulation using public grid-carbon-intensity APIs (e.g., ElectricityMaps) and public cloud workload traces (e.g., Google/Alibaba cluster traces), which requires no expensive hardware.

**Grad-school/scholarship value.** High — this is a genuinely differentiated niche (most applicants show "AI" projects; very few show sustainability-systems work), and it directly appeals to a growing number of funded PhD positions and NSF/EU grants specifically earmarked for sustainable computing.

**Bangladesh relevance.** High, reframed locally: Bangladesh's grid has a very different carbon-intensity profile (heavy reliance on gas, growing solar) and severe cost sensitivity — a "carbon/cost-aware batch scheduling for Bangladeshi data centers/university HPC clusters" angle is both novel and genuinely useful, and almost no research targets this specific grid context.

**Possible thesis directions.**
- Carbon-aware job scheduler simulator using real grid-carbon-intensity data (compare Bangladesh grid profile vs. a renewable-heavy grid like a Nordic country).
- Carbon-cost-performance trade-off study replicating/extending GAIA's framework on public cluster traces.
- Water-footprint-aware workload placement study (an even less-explored sub-angle than pure carbon).
- Energy-efficiency benchmarking of ML training/inference pipelines (a concretely scoped "green AI" measurement thesis).

**Skills/resources/difficulty.** Systems/scheduling algorithms, Python/Go, basic understanding of electricity markets/carbon-intensity data, discrete-event simulation. No expensive hardware needed — simulation-based work uses public traces and APIs. Difficulty: Medium.

**Limitations/risks.** Access to real production traces can be limited; lean on public traces (Google Cluster Data, Azure Public Dataset, Alibaba Cluster Trace) and be explicit about simulation vs. real-deployment limitations.

---
