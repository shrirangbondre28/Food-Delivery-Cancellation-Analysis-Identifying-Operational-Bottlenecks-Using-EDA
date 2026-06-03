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
## Synthetic Dataset Overview

Synthetic dataset : 3 relational tables designed to mirror real platform architecture.

| Table               | Key Fields                                                                                                                                 | Rows  |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-------|
| orders             | order_id, user_id, restaurant_id, delivery_partner_id, order_time, delivery_time, order_status, order_value, distance_km                 | 50,000 |
| restaurants        | restaurant_id, restaurant_name, city, cuisine, rating, avg_prep_time                                                                       | 500   |
| delivery_partners  | delivery_partner_id, partner_rating, experience_years, avg_speed_kmph                                                                       | 1,200 |

**Target Variable:**  
`order_status` → Binary classification: `cancelled` vs `delivered`
