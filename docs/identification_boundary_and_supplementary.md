# Supplementary material

**Manuscript.** Inequality in recorded medicine-registration coverage across 71 low- and middle-income countries: a product × country analysis of the WHO Collaborative Registration Procedure, 2013–2025.

**Contents.** Deposited with the article: the derived risk set, analysis scripts, figures, tables and the identification-boundary argument. The analysis code and derived risk set are available from the corresponding author on reasonable request. All numbers below were produced by reproducible scripts from the archived source data.

---

## 1. Figures deposited in the data repository (6 figures)

| Original no. | Figure | Reason for deposit |
|---|---|---|
| Fig. 1 | Two institutionally exclusive reliance pathways and the analysis universe they delimit | Architectural background; the main-text methods section carries a single sentence |
| Fig. 2 | Annual counts of recorded registrations under the two available list versions, and the list-version availability boundary | Version sensitivity; does not carry the main line of argument |
| Fig. 4 | Recorded-registration rates differ across regions, cohorts and binding layers (denominators are not interchangeable) | The figure caption itself states that the three denominators are not interchangeable |
| Fig. 7 | Seven-cell pre-specified judgement with dual-track standard errors and four right-end dispositions | Defensive methodological detail |
| Fig. 8 | Composition of the use gap: three meanings of zero-event countries and nominal at-risk share | Merged into the identification-boundary argument |
| Fig. 9 | Observed versus difference-corrected annual counts between two CRP snapshots | Two-snapshot differencing is a version detail and is not read as a trend |

## 2. Tables deposited in the data repository (7 tables)

| Original no. | Table | Reason for deposit |
|---|---|---|
| Table 2 | Time axes, entry rules and risk-set identifiers | Three-time-axis methodological detail |
| Table 3 | Estimation settings and reading conventions | Estimation settings and reading conventions |
| Table 5 | Pairs, events and pair-outcome rates by product line | Full stratified detail; overlaps with main Tables 1–2 |
| Table 6 | Profile of the 33 zero-event countries | Main Table 2 retains denominators and zero-event counts only |
| Table 7 | Three denominator layers for the descriptive triple | Denominator detail for the descriptive triple |
| Table 9 | Right-end censoring treatments and the one-pair construction repair | Defensive detail on right-end sensitivity |
| Table 10 | Risk person-years by calendar year and prequalification-year cohort | Nominal risk-time detail; the 97.2% statement appears in the main-text limitations |

---

## 3. Identification boundary (the main text states the boundary; the argument is developed here)

The main text states the boundary neutrally: **This design contains no pre-adoption comparison; the estimates describe associations among recorded registrations within the procedure, not the effect of joining it.** The substantive argument and all numbers are preserved below.

1. **Constructive zeros.** The risk set uses `entry = max(entry0, S)` and `dur > 0`; therefore all 1,000 event rows among the 18,095 risk-set rows lie in countries with a signing date. Zero events on and before the signing date, zero rows whose risk-period start precedes the signing date, and 0.0 of 101,481.0 person-years before signature are identities of the sampling frame, not empirical evidence about earlier registration. Numbers are quoted as reported and were not recomputed for this argument.

2. **97.2% nominal person-years.** The full grid contributes 101,481.0 pair-years (exact value 101,480.95), of which 98,608.8 (97.2%) come from rows without an event. This is nominal risk time on a constructed grid, not observed follow-up. The empty upper triangle of the person-year triangle consists of structural zeros; the 2026 row contains the residual years of the 37 post-snapshot events. All cells appear in the original Table 10 and `Table0_personyear_triangle.csv`.

3. **Boundary on estimating an adoption effect.** The list records only registrations completed through the procedure; joining the procedure is a condition of entry into the sample. The adoption indicator takes a single value within a country, the sampling frame contains no pre-adoption comparison, and a counterfactual cannot be constructed. Adding signing dates, changing strata, adding covariates, introducing country random effects or adding entry-year dummies cannot generate pre-adoption risk time; an entry-year interaction tests within-period heterogeneity, which is a different quantity. The estimand is therefore a record-level association; the paper reports associations only and makes no causal claim.

---

## 4. Three time axes / seven-cell judgement / four right-end dispositions (the main text points to each; details here)

1. **Three time axes.** The primary axis `dur` starts at `max(entry0, S)` (main result C_PQ/10324/τ₁/773); the secondary axis `dur0_pq` starts at `entry0`, with delayed entry `S − entry0`; the comparison axis `T` uses a fixed calendar boundary W = 2013-01-10. The three axes share the same endpoint and the same event set but have different origins; they are different estimands, not mutual robustness checks, and are neither merged nor averaged. Penalizer 0 and 0.01 are likewise reported separately; the latter did not converge to the main specification. Entry rules are in the original Table 2.

2. **Seven-cell judgement.** Two-sided thresholds of 1.10 and its reciprocal 0.909 were pre-specified; a distance below 0.05 from a threshold triggers the edge rule; the >36-month segment is exploratory and does not enter the judgement. Both standard-error tracks (model-based and product-clustered robust) are reported row by row. In the rebuilt analysis the 0–12-month reproductive-health estimate is 2.556 (1.009–6.477, p = 0.0479) under model-based errors, 0.099 above the 0.909 threshold, which does not trigger the edge rule; under clustering the lower bound falls to 0.811 (p = 0.109) and the cell moves to 7. Both tracks are disclosed; neither is selected over the other. Details are in the original Fig. 7.

3. **Four right-end dispositions.** Thirty-seven event records fall after the 2025-12-25 snapshot; the latest is 2026-06-10. This date follows the MM/DD/YYYY convention of the source 2026H1 list, whose second component reaches 30 and therefore excludes a DD/MM reading. An earlier derived risk set had mis-read two `4/12/2026` entries as DD/MM; the source convention makes them 2026-04-12. Both are post-τ₁ events and do not enter the τ₁-truncated estimate. Six further 2026H1 event dates were likewise corrected from the source list and one negative left-truncation interval was clipped to zero; the main table was refitted on the rebuilt risk set, moving the reproductive-health hazard ratio from 2.137 (the pre-rebuild value; see this section) to 2.147 with no change in direction or significance. The source date field mixes DD/MM and MM/DD: of 1319 dated records, 776 admit one calendar-valid reading and are read that way, while 543 are ambiguous and are read as DD/MM for consistency with the registration ledger; this places 364 events in a different calendar year than the source's own parsed date column. Re-parsing those 543 ambiguous records as MM/DD yields 18,091 pairs / 996 events and a reproductive-health hazard ratio of 2.159 (95% CI 1.450–3.213), within 0.03 of the reported 2.147. The single pair with a prequalification date after the cut-off (HA809/TZA) enters the duration-axis layer with its left-truncation interval clipped to zero; excluding it yields 18,094 pairs / 999 events and a hazard ratio of 2.146 (95% CI 1.441–3.194), indistinguishable from the main estimate. Four dispositions are reported side by side: keep as recorded; censor at the snapshot; delete the rows; truncate the exit time while retaining the event indicator. The reproductive-health hazard ratio is 2.147 (keep), 2.179 (censor), 2.181 (delete) and 2.145 (truncate). The main-table value 2.147 lies within this range. A separately constructed one-pair repair gives 2.079 (10,325 pairs / 774 events). Each row carries its own denominator and right-end rule; no row replaces the main table, and no midpoint is taken as a conclusion. Details are in the original Table 9 and Fig. 7.

---

## 5. Contents of the data repository (deposited on acceptance)

- Derived risk set `timescale_riskset.csv` (18,095 rows × 29 columns)
- All result tables and scripts (Python 3.14.4 / numpy 2.4.4 / pandas 2.3.3 / lifelines 0.30.3)
- The original graphics and data tables for the 6 figures and 7 tables listed above
- The full identification-boundary argument and the original result files named in Section 3
- The two-snapshot difference records `res_snapshot_diff_records.csv` and `res_snapshot_diff.csv`
- The person-year triangle `Table0_personyear_triangle.csv`
- The country-level analysis script and its read-only inputs (country marker table, risk set, World Bank population / GDP per capita / health expenditure per capita long tables, WHO GHO indicator long tables)
- The original result and plotting data behind Tables S1–S7

---

## 6. Country-level ecological associations: full coefficient tables S1–S7 and sensitivity results (supplementary use only)

> **Scope.** The outcome is observed record coverage (country event count divided by country pair count), which reflects both registered activity and recording completeness; these cannot be separated in these data. It is not a use rate, revealed use or transparency measure. All coefficients are associations; no causal claim is made, and country-level results are not pushed down to the product or individual level. The main text reports directional conclusions with the qualifier that registered activity and recording completeness are not separable and does not quote numbers from this section.
> The three denominators (71 / 61 / 40) and zero-event counts (33 / 23 / 2) are not interchangeable; the main denominator is 71. The identification boundary is stated in Section 3.
> Covariates are fixed at a single annual cut-off, 2012 (the year before the observation window); no cross-year averaging is used. IRR = incidence-rate ratio; OR = odds ratio; both are associations.

**Table S1. Full main model coefficients (NB2, offset = log pairs).** Covariates: log(population) + log(health expenditure per capita) + sub-Saharan Africa indicator; fitted separately under the three denominators, which are not interchangeable. Intercepts are not interpreted.

| Denominator | n | alpha | Term | coef | IRR | 95% CI | p |
|---|---:|---:|---|---:|---:|---:|---:|
| 71 | 71 | 3.4695 | log(population) | 0.6846 | 1.983 | 1.348–2.918 | 0.00051 |
| 71 | | | log(health exp. per capita) | 0.6406 | 1.898 | 1.084–3.321 | 0.0249 |
| 71 | | | SSA | 2.2508 | 9.495 | 3.311–27.232 | 0.000028 |
| 61 | 61 | 2.5998 | log(population) | 0.6291 | 1.876 | 1.313–2.681 | 0.00055 |
| 61 | | | log(health exp. per capita) | 0.7322 | 2.080 | 1.213–3.565 | 0.0077 |
| 61 | | | SSA | 2.1460 | 8.551 | 3.081–23.732 | 0.000038 |
| 40 | 40 | 0.8282 | log(population) | 0.2914 | 1.338 | 1.027–1.744 | 0.031 |
| 40 | | | log(health exp. per capita) | 0.5370 | 1.711 | 1.161–2.522 | 0.0067 |
| 40 | | | SSA | 1.7233 | 5.603 | 2.635–11.916 | 0.0000076 |

Intercepts: −18.7374 (p = 2.86e−06) for 71, −18.0279 (p = 1.18e−06) for 61 and −10.9126 (p = 0.00011) for 40; all three models converged.

**Table S2. Sensitivity A: GDP per capita replacing health expenditure per capita (NB2).** Eritrea has no 2012 GDP value; no imputation was made and the valid n falls by one.

| Denominator | n (valid) | Term | IRR | p |
|---|---:|---|---:|---:|
| 71 | 70 | log(population) | 1.724 | 0.0061 |
| 71 | | log(GDP per capita) | 1.337 | 0.325 |
| 71 | | SSA | 6.811 | 0.00023 |
| 61 | 60 | log(population) | 1.632 | 0.0095 |
| 61 | | log(GDP per capita) | 1.479 | 0.168 |
| 61 | | SSA | 5.999 | 0.00044 |
| 40 | 39 | log(population) | 1.184 | 0.217 |
| 40 | | log(GDP per capita) | 1.348 | 0.152 |
| 40 | | SSA | 4.420 | 0.00017 |

GDP per capita is not significant under any denominator; this is reported as no pattern.

**Table S3. Sensitivity B: without the region covariate (NB2).**

| Denominator | n | Term | IRR | p |
|---|---:|---|---:|---:|
| 71 | 71 | log(population) | 1.751 | 0.024 |
| 71 | | log(health exp. per capita) | 1.323 | 0.317 |
| 61 | 61 | log(population) | 1.688 | 0.022 |
| 61 | | log(health exp. per capita) | 1.455 | 0.156 |
| 40 | 40 | log(population) | 1.158 | 0.363 |
| 40 | | log(health exp. per capita) | 1.224 | 0.299 |

Health expenditure per capita loses significance once SSA is removed: its main-model association is region-conditional and is not interpreted as an independent finding.

**Table S4. Sensitivity C: Poisson with robust standard errors (HC0, denominator 71).**

| Term | IRR | 95% CI | p |
|---|---:|---:|---:|
| log(population) | 1.530 | — | 5.47e−05 |
| log(health exp. per capita) | 1.510 | — | 0.0121 |
| SSA | 7.598 | — | 2.51e−06 |

Directions match the main model; the dispersion difference between Poisson and NB2 is reflected in alpha = 3.47.

**Table S5. Sensitivity D: zero-event binary logistic.** Outcome = presence of any event (yes/no).

| Denominator | n | Term | OR | p | Note |
|---|---:|---|---:|---:|---|
| 71 | 71 | log(population) | 2.605 | 0.00040 | Same direction as main |
| 71 | | log(health exp. per capita) | 1.785 | 0.106 | Not significant |
| 71 | | SSA | 6.979 | 0.012 | Same direction as main |
| 61 | 61 | log(population) | 2.416 | 0.00087 | Same direction as main |
| 61 | | log(health exp. per capita) | 2.060 | 0.066 | Borderline |
| 61 | | SSA | 5.737 | 0.027 | Same direction as main |
| 40 | 40 | log(population) | 4.214 | 0.156 | Separation; not adopted |
| 40 | | log(health exp. per capita) | 158.486 | 0.236 | Separation; not adopted |
| 40 | | SSA | 144.621 | 0.145 | Separation; not adopted |

With only two zero-event countries under the 40-country denominator, the logistic fit is completely separated; coefficients and intervals are not interpretable and are explicitly not adopted or reported as a direction in the main text.

**Table S6. Crude (unadjusted) associations, denominator 71.**

| Term | IRR | p | Reading |
|---|---:|---:|---|
| log(population) | 1.520 | 0.035 | Positive, significant |
| log(health exp. per capita) | 0.946 | 0.832 | No association |
| log(GDP per capita) | 0.786 | 0.416 | No association |

Neither health expenditure nor GDP per capita is associated before adjustment, confirming that their main-model results are conditional on adjustment for region and population.

**Table S7. UHC and disease burden: coverage and usability judgement.**

| Covariate | 2012 matches, 71 countries | Usability judgement |
|---|---:|---|
| UHC service coverage index | 18/71 | Subsample n = 18 (92 events, 12 zero-event countries); UHC coefficient IRR = 261.6, 95% CI 0.29–234,060, p = 0.11; unstable, not taken into conclusions |
| Tuberculosis incidence | 11/71 | Insufficient coverage; to be obtained |
| Malaria incidence | 21/71 | Insufficient coverage; to be obtained |
| HIV prevalence | 0/71 (local table covers 2000–2006 only) | No data before the window; to be obtained |

Population and health expenditure per capita match for 71/71 countries in 2012 and form the common available subset for the main analysis; GDP per capita matches for 70/71. The four GHO indicators are sparse panels; at a single fixed annual cut-off, restricting to a common available subset would sacrifice representativeness, so they are not merged into the main model and no figure is drawn from them.

**Reproduction and environment.** The country-level analysis script and its read-only inputs are deposited with the article. Dependencies: pandas, numpy, scipy, statsmodels and matplotlib (tested on Python 3.14). Read-only source SHA-256 (first 16 characters): iso3_map.csv `f7d0abdf5b1ac568`; timescale_riskset.csv `ab710f951a79a01b`; cmp_n11_riskset_defect.csv `c1b0d58940d493b1`; wb_pop.csv `f2949b5a5a2534ac`; wb_gdp_pc.csv `83f7a89b5c0971e5`; wb_che_pc.csv `01401bceae815c36`; gho_uhc.csv `d61eef7c1a368618`; gho_tb_inc.csv `363cf7efec4939e2`; gho_mal_inc.csv `c6d30180cd90f766`; gho_hiv_pl.csv `bfa9c8000468e3c7`. Cross-platform and host-preview checks were not performed and are reported as not verified.

---

## 7. Sensitivity denominators and timeliness-field provenance (main-text parenthetical and data not shown)

1. **Sensitivity denominator for constructive zeros.** The main specification is 1,000/18,095 = 5.53%. Excluding the 2,550 structural-zero cells from countries without a signing date gives 1,000/15,545 = 6.43%. These are two denominators for the same event set and do not replace each other; the main table and model specification are unchanged.

2. **The 39 timeliness records.** These come from the field `≤ or > 90 working days` in the WHO CRP 2026H1 incremental list `src_PQ_CRP_2026H1.csv`. All 39 entries are non-empty: 21 are `≤90` and 18 are `>90`. The field is an administrative timeliness indicator for one list batch and is not an event-history duration. The source table's local timestamp is 2026-10-08 14:18:12; a row-by-row copy and the verification record are deposited with the article. The main text points to this section as data not shown and does not report approval durations separately.
