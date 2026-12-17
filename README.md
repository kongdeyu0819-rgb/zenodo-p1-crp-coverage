# Reproduction package — P1

**Article.** Inequality in recorded medicine-registration coverage across 71 low- and middle-income countries: a product × country analysis of the WHO Collaborative Registration Procedure, 2013–2025.

**Authors.** Kong Deyu (ORCID 0009-0002-3621-5719); Huang Minghao (ORCID 0000-0001-9129-1744); Dong Jige (ORCID 0009-0006-5606-8305). Affiliations: Wangjing Hospital, China Academy of Chinese Medical Sciences, Beijing, China; aSSIST University (Seoul School of Integrated Sciences and Technologies), Seoul, Republic of Korea.

**Contents.**
- `code/` — analysis scripts (risk-set rebuild, main re-analysis, figure generation, timeliness audit, digit/word-close scan, final verification).
- `results/` — derived results: main re-analysis JSON (aHR 2.147, 95% CI 1.442–3.196), segmented results CSV (full/0-12m/12-36m/>36m), timeliness records, sensitivity experiments.
- `figures/` — the three published figures.
- `docs/` — the identification-boundary argument and supplementary material.

**Reproduction order.** 1) `_p1_rebuild_risk_2026-12-04.py` rebuilds the risk set from the source registration list; 2) `_p1_rerun_main_2026-12-04.py` refits the Cox models and writes the main/segmented results; 3) `_p1_redraw_figures_2026-12-03.R` redraws the figures; 4) `_p1_timeliness_audit_2026-12-03.py` audits the timeliness fields; 5) `_p1_digit_close_scan.py` and `_p1_final_verify.py` check number and word closure against the manuscript.

**Path dependencies.** The scripts were run on the authors' local machine and contain absolute input/output paths (e.g. `D:/D/...`, `D:/p1fig_in`, `D:/p1fig_out`). Replace these with your local data/output directories before re-running. Relative structure and all numeric settings are unchanged.

**Restricted data — not redistributed.** The raw WHO prequalification and collaborative registration lists, the NMPA source list, and `src_PQ_CRP_2026H1.csv` are not included. The derived risk set and all result tables are included. Source URLs and access dates are stated in the article's Data availability statement. 21 of 39 records with unresolved timeliness fields remain disclosed as NOT_VERIFIED; row-level source attribution is supplied by the authors at deposition time where permitted.

**Superseded values.** A pre-rebuild backup contained aHR 2.137; it is superseded and excluded from this package. All reported estimates use the rebuilt 2.147 dataset.

**Licence.** CC BY 3.0 IGO, consistent with the article.
