# Data dictionary

All data are synthetic. Reporting cutoff is 31 December 2025. Money is NGN; dates are calendar dates. Intended field types are documented below; CSV itself has no schema.

## data/raw/courses.csv

Rows: **12**.

| Column | Definition |
|---|---|
| course_id | Integer. Course primary key; foreign key in enrolments. Raw 999 is intentionally invalid. |
| course_name | Text. Fictional course title. |
| category | Text. Course subject grouping. |
| total_lessons | Integer. Number of lessons needed to complete the course. |
| list_price_ngn | Integer. Base 2024 price in NGN before discounts; generator increases by 8% in 2025. |
| difficulty | Integer. Scenario difficulty level 1–3, used to simulate dropout; not measured learner ability. |

## data/raw/enrollments.csv

Rows: **8,080**.

| Column | Definition |
|---|---|
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| learner_id | Integer. Synthetic learner primary key; foreign key in enrolments. |
| course_id | Integer. Course primary key; foreign key in enrolments. Raw 999 is intentionally invalid. |
| enrolled_at | Date. Enrolment date; ISO YYYY-MM-DD except 100 DD/MM/YYYY anomalies in raw. |
| channel | Text. Acquisition channel; cleaned to lowercase and trimmed. |
| discount_rate | Decimal. Fraction 0, 0.15 or 0.30 applied to the applicable yearly list price. |
| paid_ngn | Decimal. Payment collected at enrolment in NGN; 20 raw negatives deliberately invalid. |

## data/raw/learners.csv

Rows: **5,000**.

| Column | Definition |
|---|---|
| learner_id | Integer. Synthetic learner primary key; foreign key in enrolments. |
| age_band | Text. Age bracket; synthetic demographic category. |
| region | Text. Broad fictional operating region; no precise addresses. |
| employment | Nullable text. Student, Employed or Seeking work; missing values become Unknown. |
| device | Text. Learner primary device: Mobile, Desktop or Tablet; fixed across enrolments. |

## data/raw/refunds.csv

Rows: **660**.

| Column | Definition |
|---|---|
| refund_id | Integer. Unique refund primary key. |
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| refund_date | Date. Refund event date; 1–14 days after enrolment, no later than cutoff. |
| refund_ngn | Decimal. Full payment reversal in refunds; total observed reversals per enrolment in mart (zero if none observed). |
| reason | Text. Schedule conflict, Wrong course or Technical access; synthetic stated reason. |

## data/raw/weekly_activity.csv

Rows: **60,903**.

| Column | Definition |
|---|---|
| activity_id | Integer. Unique weekly activity primary key. |
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| week_number | Integer. Week since enrolment, 1–8; (enrollment_id, week_number) also unique. |
| week_end | Date. Inclusive last date of seven-day interval: enrolled_at + 7*week_number - 1 days. |
| sessions | Integer. Sessions within the observed interval, including zero activity. |
| minutes | Decimal. Learning minutes in interval; in enrollment_mart this is the sum across observed weeks. |
| lessons_completed | Integer. New lessons completed in interval; in enrollment_mart this is the sum across observed weeks, capped at course length. |

## data/clean/courses.csv

Rows: **12**.

| Column | Definition |
|---|---|
| course_id | Integer. Course primary key; foreign key in enrolments. Raw 999 is intentionally invalid. |
| course_name | Text. Fictional course title. |
| category | Text. Course subject grouping. |
| total_lessons | Integer. Number of lessons needed to complete the course. |
| list_price_ngn | Integer. Base 2024 price in NGN before discounts; generator increases by 8% in 2025. |
| difficulty | Integer. Scenario difficulty level 1–3, used to simulate dropout; not measured learner ability. |

## data/clean/enrollment_mart.csv

Rows: **7,960**.

| Column | Definition |
|---|---|
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| learner_id | Integer. Synthetic learner primary key; foreign key in enrolments. |
| course_id | Integer. Course primary key; foreign key in enrolments. Raw 999 is intentionally invalid. |
| enrolled_at | Date. Enrolment date; ISO YYYY-MM-DD except 100 DD/MM/YYYY anomalies in raw. |
| channel | Text. Acquisition channel; cleaned to lowercase and trimmed. |
| discount_rate | Decimal. Fraction 0, 0.15 or 0.30 applied to the applicable yearly list price. |
| paid_ngn | Decimal. Payment collected at enrolment in NGN; 20 raw negatives deliberately invalid. |
| course_name | Text. Fictional course title. |
| category | Text. Course subject grouping. |
| total_lessons | Integer. Number of lessons needed to complete the course. |
| device | Text. Learner primary device: Mobile, Desktop or Tablet; fixed across enrolments. |
| employment | Nullable text. Student, Employed or Seeking work; missing values become Unknown. |
| lessons_completed | Integer. New lessons completed in interval; in enrollment_mart this is the sum across observed weeks, capped at course length. |
| minutes | Decimal. Learning minutes in interval; in enrollment_mart this is the sum across observed weeks. |
| observed_weeks | Integer. Number of fully observed weeks (0–8); partial final weeks are not stored. |
| activated_week1 | Nullable flag. 1 if first-week sessions > 0, 0 if none; null until full first week is observed. |
| mature_8w | Integer flag. 1 if enrolled_at + 55 days <= 2025-12-31, otherwise 0. |
| completed_8w | Nullable flag. All lessons completed by week 8 among mature enrolments; null for immature enrolments. |
| active_week8 | Nullable flag. At least one session in week 8 among mature enrolments; null if week 8 unobserved. |
| refund_ngn | Decimal. Full payment reversal in refunds; total observed reversals per enrolment in mart (zero if none observed). |
| net_collections_ngn | Decimal. paid_ngn minus observed refund_ngn; not recognized revenue or profit. |

## data/clean/enrollments.csv

Rows: **7,960**.

| Column | Definition |
|---|---|
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| learner_id | Integer. Synthetic learner primary key; foreign key in enrolments. |
| course_id | Integer. Course primary key; foreign key in enrolments. Raw 999 is intentionally invalid. |
| enrolled_at | Date. Enrolment date; ISO YYYY-MM-DD except 100 DD/MM/YYYY anomalies in raw. |
| channel | Text. Acquisition channel; cleaned to lowercase and trimmed. |
| discount_rate | Decimal. Fraction 0, 0.15 or 0.30 applied to the applicable yearly list price. |
| paid_ngn | Decimal. Payment collected at enrolment in NGN; 20 raw negatives deliberately invalid. |

## data/clean/learners.csv

Rows: **5,000**.

| Column | Definition |
|---|---|
| learner_id | Integer. Synthetic learner primary key; foreign key in enrolments. |
| age_band | Text. Age bracket; synthetic demographic category. |
| region | Text. Broad fictional operating region; no precise addresses. |
| employment | Nullable text. Student, Employed or Seeking work; missing values become Unknown. |
| device | Text. Learner primary device: Mobile, Desktop or Tablet; fixed across enrolments. |

## data/clean/quarantine_activity.csv

Rows: **309**.

| Column | Definition |
|---|---|
| activity_id | Integer. Unique weekly activity primary key. |
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| week_number | Integer. Week since enrolment, 1–8; (enrollment_id, week_number) also unique. |
| week_end | Date. Inclusive last date of seven-day interval: enrolled_at + 7*week_number - 1 days. |
| sessions | Integer. Sessions within the observed interval, including zero activity. |
| minutes | Decimal. Learning minutes in interval; in enrollment_mart this is the sum across observed weeks. |
| lessons_completed | Integer. New lessons completed in interval; in enrollment_mart this is the sum across observed weeks, capped at course length. |

## data/clean/quarantine_enrollments.csv

Rows: **40**.

| Column | Definition |
|---|---|
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| learner_id | Integer. Synthetic learner primary key; foreign key in enrolments. |
| course_id | Integer. Course primary key; foreign key in enrolments. Raw 999 is intentionally invalid. |
| enrolled_at | Date. Enrolment date; ISO YYYY-MM-DD except 100 DD/MM/YYYY anomalies in raw. |
| channel | Text. Acquisition channel; cleaned to lowercase and trimmed. |
| discount_rate | Decimal. Fraction 0, 0.15 or 0.30 applied to the applicable yearly list price. |
| paid_ngn | Decimal. Payment collected at enrolment in NGN; 20 raw negatives deliberately invalid. |
| quality_reason | Text. Reason for quarantining an invalid enrolment. |

## data/clean/quarantine_refunds.csv

Rows: **4**.

| Column | Definition |
|---|---|
| refund_id | Integer. Unique refund primary key. |
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| refund_date | Date. Refund event date; 1–14 days after enrolment, no later than cutoff. |
| refund_ngn | Decimal. Full payment reversal in refunds; total observed reversals per enrolment in mart (zero if none observed). |
| reason | Text. Schedule conflict, Wrong course or Technical access; synthetic stated reason. |

## data/clean/refunds.csv

Rows: **656**.

| Column | Definition |
|---|---|
| refund_id | Integer. Unique refund primary key. |
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| refund_date | Date. Refund event date; 1–14 days after enrolment, no later than cutoff. |
| refund_ngn | Decimal. Full payment reversal in refunds; total observed reversals per enrolment in mart (zero if none observed). |
| reason | Text. Schedule conflict, Wrong course or Technical access; synthetic stated reason. |

## data/clean/weekly_activity.csv

Rows: **60,594**.

| Column | Definition |
|---|---|
| activity_id | Integer. Unique weekly activity primary key. |
| enrollment_id | Integer. Enrolment primary key after deduplication; raw has 80 repeated copies. Foreign key in activity and refunds. |
| week_number | Integer. Week since enrolment, 1–8; (enrollment_id, week_number) also unique. |
| week_end | Date. Inclusive last date of seven-day interval: enrolled_at + 7*week_number - 1 days. |
| sessions | Integer. Sessions within the observed interval, including zero activity. |
| minutes | Decimal. Learning minutes in interval; in enrollment_mart this is the sum across observed weeks. |
| lessons_completed | Integer. New lessons completed in interval; in enrollment_mart this is the sum across observed weeks, capped at course length. |

## Grains and relationships

Learners and courses have one row per ID. Enrolments have one row per purchase after deduplication; repeat purchases of a course by a learner are allowed. Weekly activity contains one fully observed week per enrolment. Refunds contain one event per refunded enrolment. The enrollment_mart has one row per retained enrolment and combines separately aggregated child tables. Child records excluded with their parent remain in quarantine_activity and quarantine_refunds.

## Report fields

Grouping labels retain the definitions above. `month` and `cohort` mean enrolment month (YYYY-MM), not activity calendar month. `enrollments` counts all retained purchases in a group. `mature_enrollments` counts eligible eight-week records. `gross_ngn` sums paid_ngn; `refunds_ngn` sums refund_ngn; `net_ngn` sums net_collections_ngn. `activation` is the mean non-null activated_week1 flag. `completion` is the mean non-null completed_8w flag. `refund_value_rate` is refunded value divided by paid value. `observed_enrollments` counts complete weekly intervals for that cohort/week. `active_share` is the share of those intervals with sessions > 0. Rates are stored as fractions 0–1 and formatted as percentages on charts.

Report denominators differ by metric. No refund event is represented as zero observed refunds, not proof that no later refund will occur. Unknown employment is not imputed to a known category. A missing future activity interval is unobserved, whereas an existing row with zero sessions is observed inactivity. See README.md for reporting-window limitations.
