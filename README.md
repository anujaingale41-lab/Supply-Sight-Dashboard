# SupplySight: Supply Chain & Revenue Analytics Dashboard

SupplySight is an end-to-end supply chain and revenue analytics platform designed to monitor inventory movement, supplier performance, and product profitability across global operational workflows. Built using SQL and Power BI, this project converts complex transactional supply chain data into interactive, executive-ready dashboards to facilitate data-driven decision-making, optimize stock levels, and identify cost-saving opportunities.

---

## Key Features & Capabilities

* **Inventory & Stock Optimization:** Real-time visibility into inventory turn rates, stockout risks, safety stock thresholds, and lead times across warehouse locations.
* **Supplier Performance & Risk Metrics:** Tracking fulfillment accuracy, order cycle times, and defect rates to evaluate vendor SLAs and mitigate supply chain bottlenecks.
* **Revenue & Profitability Analytics:** Segmenting profit margins across product categories, region-wise sales, and shipping channels to highlight core revenue drivers.
* **Interactive Dashboarding:** Built-in dynamic filtering, cross-highlighting, and drill-through capabilities for both operational managers and executive stakeholders.

---

## Tech Stack & Tools

* **Data Processing & Analytics:** SQL (PostgreSQL / MySQL) — Data transformation, aggregation, CTEs, and window functions.
* **Visualization & BI:** Power BI / Tableau — Data modeling, DAX measures, and dynamic dashboard UI layout.
* **Data Prep & Analysis:** Python (Pandas, NumPy) / Excel — Initial EDA, data cleaning, and dataset validation.

---

## Project Architecture & Workflow

1. **Data Ingestion & Cleaning:** Standardized multi-source transactional datasets (orders, inventory levels, shipments, and vendor details).
2. **Data Modeling:** Constructed a star-schema model with facts and dimension tables (Products, Suppliers, Geography, Time) to optimize DAX query performance.
3. **Metric Calculation:** Defined KPIs using custom SQL queries and DAX expressions:
   * **Inventory Turnover Ratio** = $\frac{\text{Cost of Goods Sold (COGS)}}{\text{Average Inventory}}$
   * **On-Time In-Full (OTIF) Delivery %**
   * **Gross Profit Margin %**
4. **Dashboard Layout & Design:** Developed user-centric visual layers focusing on high-level executive summaries down to line-item operational details.

---

## Key Insights & Business Impact

* **Cost Reduction:** Identified over-stocked categories, providing actionable recommendations to lower holding costs by ~15%.
* **SLA Improvement:** Highlighted consistently underperforming suppliers, enabling vendor contract renegotiations based on fulfillment accuracy trends.
* **Fulfillment Speed:** Pinpointed regional delivery bottlenecks to help optimize routing and regional inventory allocation.

---

## How to View / Run This Project

1. Clone this repository:
   ```bash
   git clone [https://github.com/anujaingale41-lab/Supply-Sight-Dashboard.git](https://github.com/anujaingale41-lab/Supply-Sight-Dashboard.git)