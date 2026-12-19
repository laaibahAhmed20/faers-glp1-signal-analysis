# faers-glp1-signal-analysis
Pharmacovigilance data pipeline analyzing real-world adverse events for GLP-1 drugs using SQL, Python, and Excel.
# FDA 2026 Q3 Pharmacovigilance Analysis: Semaglutide (GLP-1)

## Objective
Analyze real-world post-marketing adverse event reports for **Semaglutide** (Ozempic, Wegovy, Rybelsus) using the **FDA 2026 Q3** dataset (`DRUG26Q3.txt` and `REAC26Q3.txt`) to identify top reported MedDRA Preferred Terms and potential safety signals.

## Tools & Workflow
- **Python (`pandas`, `openpyxl`)**: Filtered 1.58M+ drug records down to **10,697 Primary Suspect (`PS`)** Semaglutide rows, deduplicated by `primaryid`, and joined with `REAC26Q3.txt`.
- **Microsoft Excel**: Aggregated MedDRA Preferred Terms and built the Top 10 horizontal bar chart.

## Key Findings
![Top 10 Reported Adverse Events for Semaglutide (FDA 2026 Q3)](top10_semaglutide_2026Q3.png)

- **Expected GI Profile:** `Nausea` (1,305), `Impaired gastric emptying` (983), `Vomiting` (861), `Diarrhoea` (678), and `Constipation` (603) dominated reported events.
- **Usage & Efficacy Reports:** High volume of `Off label use` (1,035), `Drug ineffective` (519), and `Weight loss poor` (475).
- **Serious Signals to Monitor:** `Optic ischaemic neuropathy` (292 reports) and `Intestinal obstruction` (271 reports) appeared in the top 25, warranting further disproportionality analysis (PRR/ROR) in future iterations.

## Limitations
Spontaneous reporting databases cannot prove causation or calculate true incidence rates due to under-reporting and lack of total patient exposure data.
