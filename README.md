# Online Education: Learner Engagement and Course Completion

A reproducible Python and SQL portfolio project examining learning activity, course completion and refunds for a fictional online education provider.

## Business objective
Which courses and acquisition channels combine learner engagement with completion, and where should the platform investigate dropout? The intended audience is a learning operations manager. This project provides descriptive evidence to prioritize investigations, not a causal estimate of teaching effectiveness.

## Calculated findings
- **7,960** valid enrolments; **7,275** have a full eight-week observation window.
- **17.6%** completed all lessons within eight weeks.
- **NGN 223.64 million** in net collections, after **NGN 20.12 million** in observed refunds.
- **68.0%** activated in their first week among eligible enrolments.
- Highest observed course completion: **Business Writing**, **33.6%**. This is unadjusted for learner mix.


## Dashboard
![Executive dashboard](dashboard/dashboard.png)

A single 16:9 page in navy, purple and gold; generated using Python, with PNG and PDF exports. Labels are static, not interactive controls.

## Data and relationships
Five complete CSVs in `data/raw/` describe 5,000 fictional learners, 12 courses, 8,080 raw enrolment rows (8,000 unique before exclusions), weekly activity and refunds. The weekly activity file contains **60,903 rows** and the refunds file contains **660 rows**. See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for exact generated row counts and every source column.

Learners and courses each join one-to-many to enrolments. An enrolment has zero to eight weekly activity rows and at most one full refund. A weekly row represents a fully observed seven-day interval starting on the enrolment date; zero sessions are explicitly recorded. Refunds may be absent because none occurred or the reporting cutoff precedes the refund event. No real names, contacts or personal identifiers are used.

## Simulation assumptions
- Fixed random seed 20261126; purchases span January 2024–December 2025; reporting cutoff is 31 December 2025.
- Demand grows over time with January/September peaks and a weekend preference. Course, demographic and channel shares are unequal.
- Prices vary by course, discount and a fictional 8% list-price increase in 2025. Amounts are invented NGN assumptions, not observed market prices.
- Learner motivation, course difficulty and device are associated with session frequency and dropout. Activity decreases after dropout, with no reactivation modeled.
- Lesson completions never exceed course length. Sessions may continue after lesson completion, representing revision. Completion means all lessons, not passing an assessment or receiving a certificate.
- Refunds are full payment reversals within 14 days. Refund-intending learners have no activity in this simplified model. This intentionally strengthens the association between non-activation and refunds; do not generalize it to real platforms.
- Weekly activity is recorded for only the first eight weeks. No calendar-week aggregation, ongoing subscription, taxes, payment fees, marketing cost, course production cost or learner lifetime value is modeled.
- Re-enrolments in the same course are permitted; enrolments are the analysis unit, not unique people. Several observations can belong to one learner.

## Cleaning and quality controls
The raw data contains 80 exact retransmitted enrolment rows, 20 unknown course IDs, 20 negative payments, 100 mixed-format dates, 100 uppercase/padded channel labels and 100 missing employment values.

`sql/01_clean.sql` standardizes dates and categories, labels employment as Unknown, deduplicates and quarantines invalid enrolments. Child activity and refund records for excluded enrolments are quarantined too. Raw files remain unchanged. Valid extreme activity values are retained.

Reconciliation: **8,080 raw rows − 80 duplicate copies − 40 invalid enrolments = 7,960 retained enrolments**. Deduplication assumes exact repeated copies; conflicting updates need a timestamp/version policy. SQLite unique indexes protect clean IDs. Relationships are checked through joins and validation; CREATE TABLE AS does not declare foreign-key constraints.

Activity and refunds are aggregated separately before joining, avoiding double-counted payments. `sql/03_validation.sql` checks activity dates, lesson bounds, refund timing/value, observation windows and payment reconciliation. `reports/validation.json` records results and table counts. Python also checks row reconciliation and database integrity. These checks validate the supplied scenario, not arbitrary production CSVs.

## Metric definitions
| Metric | Definition |
|---|---|
| Week-1 activation | At least one session in the first seven-day interval; denominator excludes incomplete first weeks |
| Eight-week maturity | Enrolment date + 55 days is no later than cutoff (56 calendar days inclusive) |
| Eight-week completion | All course lessons completed by the end of week 8; denominator is all mature enrolments, including refunds |
| Weekly active share | Enrolments with sessions > 0 / enrolments with that entire week observed |
| Net collections | Payments less observed refunds; not recognized revenue or profit |
| Refund value rate | Observed refunded amount / paid amount; recent cohorts have incomplete refund windows |

Completion and activation have different denominators. Recent, incomplete cohorts receive null completion rather than failure. December 2025 has no mature enrolments. Monthly metrics are grouped by enrolment month and evaluated using observations through cutoff; they are not historical snapshots of what was known at month-end.

## Explanatory analysis
The runnable EDA file is [analysis/eda.py](analysis/eda.py). It creates:

1. **Demand and completion:** separate aligned panels distinguish purchasing from learning outcomes.
2. **Course dumbbell:** compares activation and completion, with explicit denominator differences.
3. **Cohort heatmap:** follows activity across weeks since enrolment; missing future weeks remain blank.
4. **Collections waterfall:** reconciles gross payments, refunds and net collections.
5. **Progress ECDF:** compares full distributions, including zero-progress learners, across devices.
6. **Channel bubble chart:** contrasts completion and refunded value; bubble area represents enrolments.
7. **Activation comparison:** examines the association between first-week activity and completion among mature enrolments.

All seven PNGs are in `charts/`, and calculated findings are in `analysis/findings.md`. SQL outputs in `reports/` retain counts for interpreting small groups. No statistical significance or causal claim is made.

## Business actions and next analysis
- Investigate the largest activation-to-completion gaps with lesson-level exits, learner interviews and course difficulty controls.
- Test an onboarding intervention through randomized assignment rather than interpreting the observed activation association as its effect.
- Review mobile access barriers before attributing differences to the device itself.
- Add acquisition costs before ranking channels by ROI; collections alone cannot establish profitability.
- Separate mature refund cohorts before comparing refund trends. Add refunds after the current cutoff for a full reconciliation.
- Evaluate course completion alongside assessment outcomes and learner goals; lesson counts alone do not measure learning quality.

## Run the project
Requires Python 3.10 or newer. Fully extract the ZIP. Open your terminal inside the folder containing `requirements.txt`:

```bash
python -m pip install -r requirements.txt
python pipeline.py
```

On Windows you can double-click `RUN_WINDOWS.bat`, or use `py` instead of `python`. If requirements.txt cannot be opened, navigate into the extracted project folder first. Opening cmd from the File Explorer address bar starts the terminal in that folder.

`pipeline.py` uses existing raw CSVs, loads SQLite, runs SQL, exports clean data and produces charts, dashboard and README. To deliberately recreate raw data, run `python generate_data.py` first. To rerun only charts and dashboard after preparation, run `python analysis/eda.py`.

Edit `README_TEMPLATE.md` to preserve your documentation edits across reruns. Generated outputs are overwritten. No HTML or external database server is required.

## Repository contents
| Folder/file | Purpose |
|---|---|
| data/raw/ | Complete synthetic source CSVs |
| data/clean/ | Clean tables, enrolment mart and quarantined records |
| sql/ | Cleaning, analysis and validation queries |
| analysis/eda.py | Python explanatory analysis and dashboard source |
| dashboard/ | One-page PNG and PDF |
| charts/ | Seven standalone analytical charts |
| reports/ | Aggregated analysis CSVs and validation audit |
| generate_data.py | Seeded data generation |
| pipeline.py | End-to-end orchestration |
| education.sqlite | Ready-to-query database; reproducible |
| DATA_DICTIONARY.md | Fields, types, units and table row counts |

## GitHub upload
Repository name: `online-education-engagement-analytics`

Description: Python and SQL analytics exploring learner engagement, course completion and refunds using realistic synthetic education data and an executive dashboard.

Initial commit: `Add education analytics with synthetic data, SQL, Python EDA and dashboard`

Upload the extracted contents, preserving folders and keeping README.md at the repository root. Exclude ZIPs, virtual environments and Python caches. The database is optional because the pipeline recreates it. Clearly retain the synthetic-data disclosure when presenting this work.
