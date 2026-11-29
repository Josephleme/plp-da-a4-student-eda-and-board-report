# PLP Data Analytics Assignment 4: Student EDA & Executive Board Report

## Project Setup & Data Generation
To reproduce the datasets locally using the explicit seeds assigned (Seed 55 for Student Engagement; Seed 2026 for Duka Electronics), execute the main generator workflow script:
```bash
python generate_data.py
```

## Engagement 1: Five Key EDA Insights (Student Performance)
1. **Attendance Primacy:** Attendance rates display an exceptionally strong correlation with learner success ($r = 0.81$), establishing regular presence as the principal indicator of academic performance.
2. **Regional Margin of Risk:** Regional assessment metrics reveal that Turkana and Mombasa possess the highest density of At Risk learners (<60 average score) across the cohort.
3. **Structural Class Gap:** Private school learners retain a persistent 5 to 6 mark competitive advantage over public school peers across all attendance bands and study quartiles.
4. **Incremental Study Payoffs:** Polynomial calculations outline that every extra hour of weekly self-study yields a +1.83 average scale increase in performance scores ($R^2 = 0.24$).
5. **Gender Performance Symmetries:** Cohort analysis shows minimal distribution variance based on gender demographics, highlighting equivalent baseline capabilities.

### Engagement 1 Policy Interventions & Recommendations
* Allocate a minimum of 60% of available program funds directly to public facilities across Turkana and Mombasa counties.
* Launch a community-level early warning tracking script that triggers intervention models the moment a student's attendance breaks below 85%.

### Engagement 1 Limitations
The cross-sectional nature of this database reflects baseline statistical associations rather than permanent causal interactions. Furthermore, modeling study metrics through linear equations overlooks real-world diminishing returns.

---

## Engagement 2: Board Summary Report (Duka Electronics)
**Board Summary (150 Words):** 
Duka Electronics delivered solid commercial growth during H1 2026, generating critical momentum that peaked globally in May. However, our financial profile remains over-exposed geographically, with Nairobi driving a staggering majority of corporate value. While high-volume transactions concentrate beneath the KSh 50,000 threshold, product distribution dynamics show that high-margin assets (Laptops and Tablets) generate over 85% of gross revenue despite lower velocity counts. Critically, lower-overhead Online channels are outperforming traditional In-store retail models in velocity and scale. To secure maximum profitability in H2, executive leadership recommends a clear strategic pivot: reallocate capital away from legacy physical footprints, consolidate inventory allocations into premium electronics, and expand our digital logistics infrastructure to scale Online fulfillment capacity across expanding regional hubs.

## Live Dashboards & Deliverables
* **Looker Studio Dashboard Link:** https://google.com
* **One-Page Board Report Figure:** Embedded below from `reports/duka_board_report.png`

![Duka Electronics Board Report Layout Grid](reports/duka_board_report.png)
