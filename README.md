# ✈️ Lou Air Data Pipeline: Multi-Cloud ELT & Analytics Engineering

## 📖 Scenario & Business Objective

Lou Air, a rapidly growing airline, was struggling to identify which fueling vendors were causing flight delays and how much those delays were costing the company. Their data was siloed: fueling logs were generated as raw JSONs, and flight schedules were stored as CSVs.

**The Goal:** Build an automated, multi-cloud ELT pipeline to extract raw operational data, load it into a cloud data warehouse, and transform it into a pristine Data Mart to serve executive dashboards.

---

## 🏗️ 1. Architecture & Data Flow

![Architecture Diagram](images/lou-air-data-flow.png)`

This pipeline operates on a **Multi-Cloud ELT (Extract, Load, Transform)** architecture:

1. **Extract:** Python generates synthetic daily fueling logs (JSON) and flight data (CSV).
2. **Data Lake (AWS):** Raw data is loaded into an Amazon S3 bucket.
3. **Secure Tunnel:** A Cross-Cloud IAM Trust Assumption was established between AWS and Google Cloud (where Snowflake is hosted).
4. **Load (Snowflake):** Data is queried directly from S3 via an External Stage and materialized into Bronze (Raw) tables.
5. **Transform (dbt):** dbt orchestrates the creation of Silver (Staging) views and a final Gold (Data Mart) table using modular SQL and Jinja.

---

## 🛠️ 2. Technologies Used

- **Data Generation / Scripting:** ![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) ![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white) ![Boto3](https://img.shields.io/badge/boto3-%23FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)

- **Cloud Storage (Data Lake):** ![Amazon S3](https://img.shields.io/badge/Amazon_S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white)

- **Cloud Data Warehouse:** ![Snowflake](https://img.shields.io/badge/snowflake-%2329B5E8.svg?style=for-the-badge&logo=snowflake&logoColor=white) ![Google Cloud](https://img.shields.io/badge/GCP-%234285F4.svg?style=for-the-badge&logo=googlecloud&logoColor=white)

- **Transformation Engine:** ![dbt](https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white)

- **Infrastructure as Code:** ![SQL](https://img.shields.io/badge/SQL-003B57?style=for-the-badge&logo=postgresql&logoColor=white) ![YAML](https://img.shields.io/badge/YAML-cb171e?style=for-the-badge)

- **Version Control:** ![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white) ![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

---

## 📊 3. Data Modeling (Medallion Architecture)

The transformation layer was built using dbt following the Medallion Architecture best practices:

- **Bronze (Raw):** `RAW_FLIGHTS`, `RAW_FUELING_LOGS` (Materialized directly from S3 JSON/CSV files).
- **Silver (Staging):** `STG_FLIGHTS`, `STG_FUELING_LOGS` (Cleaned column names, casted data types, created virtual views).
- **Gold (Marts):** `FCT_VENDOR_PERFORMANCE` (Joined flight delays with fueling delays and aggregated costs per vendor).

---

## 📈 4. Business Impact & Results

By querying the final `FCT_VENDOR_PERFORMANCE` data mart, Lou Air executives can now immediately identify:

- Total spend per fueling vendor.
- The exact correlation between truck arrival delays and actual flight departure delays.
- Which vendors are underperforming, allowing for data-driven contract renegotiations.

_(Disclaimer: This is a fictional data engineering real world problem simulation, none of the data used in this project is directly relating to an actual organation's data engineering team.)_
