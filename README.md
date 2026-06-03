# Food-Delivery-Cancellation-Analysis-Identifying-Operational-Bottlenecks-Using-EDA
Analysed food delivery orders to identify key drivers of cancellations using EDA. Discovered peak hour spikes, delivery delays, and distance impacts, and proposed data driven solutions to improve operational efficiency and reduce revenue loss.

## Table of Contents
- [The Business Problem](#the-business-problem)
- [Dataset Description](#dataset-description)
- [Approach](#approach)
- [Key Insights](#key-insights)
- [Tech Stack](#tech-stack)
- [Business Impact](#business-impact)
- [Tech Stack](#tech-stack)
- [Dashboard Snapshots](#dashboard-snapshots)

## The Business Problem
- Order cancellations erode GMV, damage partner trust, and degrade customer retention, yet most ops   teams react to them without knowing why they happen.
- This project identifies the operational, temporal, and partner-level drivers of cancellations in a food delivery platform, quantifies their business impact, and surfaces prioritised actions for product and ops teams.

## Dataset Description
### Synthetic Dataset Overview

Synthetic dataset : 3 relational tables designed to mirror real platform architecture.

| Table               | Key Fields                                                                                                                                 | Rows  |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-------|
| orders             | order_id, user_id, restaurant_id, delivery_partner_id, order_time, delivery_time, order_status, order_value, distance_km                 | 50,000 |
| restaurants        | restaurant_id, restaurant_name, city, cuisine, rating, avg_prep_time                                                                       | 500   |
| delivery_partners  | delivery_partner_id, partner_rating, experience_years, avg_speed_kmph                                                                       | 1,200 |

**Target Variable:**  
`order_status` → Binary classification: `cancelled` vs `delivered`


## Approach
#### 1. Data Quality

- Null audit across all 3 tables; imputed or flagged missing partner assignments
- Detected and removed timestamp anomalies (`delivery_time` < `order_time`)
- Validated referential integrity across foreign keys

#### 2. Feature Engineering

- Extracted `order_hour`, `order_day`, `is_weekend` from `order_time`
- Created `distance_bucket` **(0–3 km, 3–6 km, 6–10 km, 10+ km)**
- Computed `prep_time_bucket` at 10-minute intervals
- Derived `partner_experience_tier` **(New <1yr, Mid 1–3yr, Senior 3+yr)**
- Calculated `estimated_delivery_window` = `distance_km / avg_speed_kmph`

#### 3. Analysis

- **Univariate**: cancellation rate distribution, order value spread, hourly frequency
- **Bivariate**: cancellation rate vs prep time, distance, rating, partner experience
- **Multivariate**: city × cuisine × hour interaction heatmaps, correlation matrix
- **Time-series**: rolling 7-day cancellation rate trend
