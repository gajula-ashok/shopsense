# ShopSense – Multi-Vendor E-Commerce Analytics Platform


ShopSense is a multi-vendor e-commerce analytics platform designed to help marketplace administrators and individual vendors track sales, manage inventory, and analyze business performance in real time.

This repository contains the complete implementation for **Milestone 1**, which covers vendor onboarding, product catalog management, real-time stock and inventory tracking, transaction processing, and live interactive analytics dashboards.

---

## Project Overview

In a typical multi-vendor marketplace, managing different sellers, dynamic stock levels, and daily sales numbers across categories can get complicated quickly. ShopSense solves this by separating the concerns into a high-performance **FastAPI REST backend** paired with an interactive **Streamlit dashboard** for visualization.

### What Milestone 1 Delivers:
- **Authentication & RBAC:** Secure JWT-based login with role-based permissions (`ADMIN`, `VENDOR`, and `CUSTOMER`).
- **Modern E-Commerce Storefront UI:** Premium marketplace UI with customizable themes (ShopSense Modern, Royal Blue, Dark Slate, Vibrant Magenta), top brand ribbon, category pills, high-definition product cards with star ratings, discounts, delivery badges, and Seller Central KPI styling.
- **Vendor Onboarding:** Seller registration with validation (business name, category, commission rates, duplicate email prevention) and lifecycle statuses (`PENDING`, `ACTIVE`, `SUSPENDED`).
- **Product Catalog:** Full catalog management with search, category filtering, and strict vendor isolation.
- **Inventory Tracking:** Automatic stock synchronization, reorder level alerts, and statuses (`IN STOCK`, `LOW STOCK`, `OUT OF STOCK`).
- **Transaction Processing:** Atomic order placement that validates stock availability and prevents negative inventory.
- **Marketplace Analytics:** Dynamic KPI cards, daily sales trends, product category breakdowns, and top seller rankings using Pandas and Plotly.

---

## Tech Stack

- **Backend:** Python 3.11+, FastAPI, Uvicorn
- **Database:** MySQL 8.0, PyMySQL
- **ORM:** SQLAlchemy 2.0
- **Frontend Dashboard:** Streamlit, Plotly
- **Data Analytics:** Pandas
- **Validation & Security:** Pydantic v2, Bcrypt password hashing, PyJWT
- **Testing:** Pytest

---

## System Architecture

```
                 +--------------------------+
                 |  Streamlit Dashboard UI  |
                 |     (Port: 8501)         |
                 +------------+-------------+
                              |
                     REST API | (JWT Bearer)
                              v
                 +--------------------------+
                 |   FastAPI REST Backend   |
                 |     (Port: 8000)         |
                 +------------+-------------+
                              |
                    SQLAlchemy ORM
                              v
                 +--------------------------+
                 |   MySQL 8.0 Database     |
                 |   (Database: shopsense)  |
                 +--------------------------+

Analytics Flow:
MySQL Ledger -> SQLAlchemy -> Pandas DataFrames -> Plotly Visuals -> Streamlit
```

---

## Database Schema

The database consists of 5 normalized relational tables:

1. **`users`** – Stores user credentials, hashed passwords, and assigned roles (`ADMIN` or `VENDOR`).
2. **`vendors`** – Stores vendor business details, contact info, commission rate, and approval status.
3. **`products`** – Stores product catalog items linked to specific vendors.
4. **`inventory`** – Tracks
### 3. Set Up Virtual Environment & Dependencies
```powershell
# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install r current quantity, warehouse location, and reorder levels per product.
5. **`transactions`** – Immutable log of completed sales orders with item quantities and totals.

---

## Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- MySQL Server 8.0+ running locally on port `3306`
- Git

equirements
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to create your `.env` file:
```powershell
Copy-Item .env.example .env
```
Open `.env` and set your local MySQL root password:
```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/shopsense
SECRET_KEY=supersecretjwtkey_shopsense_internship_2026_demo_key_min32chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=120
BACKEND_HOST=127.0.0.1
BACKEND_PORT=8000
API_BASE_URL=http://127.0.0.1:8000
```
*(Note: If your MySQL password has special characters like `@`, URL-encode it, e.g. `%40`)*.

### 5. Initialize Database & Seed Demo Data
```powershell
# Create tables in MySQL
python create_tables.py

# (Optional) Seed realistic demo records
python seed_data.py
```

---

## Running the Project

### ⚡ Single Command Startup (Recommended)
Run both the **FastAPI Backend** and **Streamlit Dashboard** simultaneously with a single command:
```powershell
python run.py
```
- **Dashboard UI:** [http://localhost:8501](http://localhost:8501)
- **API Docs (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **API Health Check:** [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

*(Press `Ctrl+C` in the terminal to cleanly terminate both servers at any time).*

<details>
<summary><b>Alternative: Run services in two separate terminals</b></summary>

#### Terminal 1: Start FastAPI Backend
```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

#### Terminal 2: Start Streamlit Dashboard
```powershell
python -m streamlit run dashboard/dashboard.py
```
</details>

---

## Demo Login Credentials

For quick evaluation, use these pre-seeded demo accounts:

| Role | Email | Password | Access Scope |
|---|---|---|---|
| **Admin** | `admin@shopsense.com` | `Admin@123` | Full marketplace access (all vendors, products, inventory, transactions & analytics) |
| **Vendor** | `techworld@example.com` | `Vendor@123` | Apex Electronics (scoped to their own catalog, stock & sales) |
| **Vendor** | `trendsfashion@example.com` | `Vendor@123` | Aura Fashion Hub |
| **Vendor** | `bookoasis@example.com` | `Vendor@123` | Book Haven Store |

*(Or register a new account directly from the login page!)*

---

## Running Automated Tests

Run the test suite using pytest:
```powershell
python -m pytest
```

All 25 tests pass successfully, covering:
- Password hashing and JWT generation
- Duplicate email prevention and input validation
- Negative price & stock rejection
- Vendor authorization boundaries (a vendor cannot modify another vendor's goods)
- Atomic transactions & stock deduction consistency
- Live aggregation calculations

---

## Project Structure

```
ShopSense/
├── app/
│   ├── main.py              # FastAPI app configuration & route mounts
│   ├── config.py            # Environment variables loader
│   ├── database.py          # SQLAlchemy engine & session setup
│   ├── models/              # Database models (User, Vendor, Product, Inventory, Transaction)
│   ├── schemas/             # Pydantic schemas for request & response validation
│   ├── routes/              # API endpoints (/auth, /api/vendors, /api/products, etc.)
│   ├── services/            # Business logic and database queries
│   └── utils/               # Password hashing & validation utilities
├── dashboard/
│   ├── dashboard.py         # Streamlit frontend app
│   └── api_client.py        # HTTP client interacting with FastAPI
├── tests/                   # Pytest test cases
├── create_tables.py         # Table creation script
├── seed_data.py             # Demo data population script
├── requirements.txt         # Project dependencies
├── .env.example             # Sample environment variables
└── README.md                # Documentation
```

---

## Milestone 2 – Inventory Intelligence, Customer Analytics & Recommendations

Milestone 2 extends ShopSense with machine learning pipelines and advanced inventory operations backed by PostgreSQL:
- **Inventory & Warehouse Management:** Stock movements ledger (`GET/POST /api/inventory/movements`), inventory turnover (`COGS / Avg Inventory`), low-stock alerts (`GREEN`/`YELLOW`/`RED`), replenishment recommendations, warehouse capacity tracking, and hierarchical category trees (`/api/categories/tree`).
- **Demand Forecasting (`app/inventory/inventory_forecasting.py`):** Monthly aggregation with lag features (`lag_1`, `lag_2`, `lag_3`), 3-month/6-month rolling averages, seasonal features, chronological train/test split, and Random Forest vs. Gradient Boosting selection (**81.28% accuracy**, target ≥ 80%).
- **Customer Segmentation (`app/customer/segmentation.py`):** RFM & AOV feature engineering with `StandardScaler`, K-Means clustering, and dynamic Silhouette analysis (`k=4`, Silhouette **0.4428**).
- **Product Recommendation Engine (`app/recommendation/recommendation.py`):** User-based collaborative filtering with cosine similarity (`k_neighbors=25`), cold-start fallback, and held-out **Precision@5 = 77.33%** (target ≥ 75%).

---

## Milestone 3 – Advanced Analytics, MLflow, Workflows & Reporting

Milestone 3 adds enterprise-grade analytics, model tracking, automated pipelines, and reporting:
- **FastAPI Analytics Services (`app/routes/revenue_routes.py`):** `/analytics/revenue`, `/analytics/revenue/monthly`, `/analytics/revenue/growth`, `/analytics/forecast`, `/analytics/customers`, `/analytics/customer-segments`, `/analytics/recommendations/{customer_id}`, and `/analytics/vendor-performance` (vectorized & TTL-cached with P95 latency **186–222 ms**).
- **MLflow Model Registry (`app/services/mlflow_service.py`):** Tracks parameters, metrics, and `PRODUCTION` versions for Forecasting, Segmentation, and Recommendation models in `mlflow_data/`.
- **Automated Workflow Scheduler (`app/services/workflow_service.py`):** Executes daily inventory/revenue syncs and ML model updates with PostgreSQL audit logging (**100% success rate**, 28/28 runs).
- **Business Intelligence & Reporting (`dashboard/bi_dashboard_ui.py`, `dashboard/reports_ui.py`):** 7-tab executive BI hub, 10-sheet OpenPyXL Excel export (`/analytics/reports/excel`), and ReportLab PDF executive summary (`/analytics/reports/pdf`) with strict vendor isolation.
- **Data Consistency Validation (`app/services/validation_service.py`):** Automated cross-system audit comparing PostgreSQL ground truth against dashboard outputs (**100% consistency**, 6/6 metrics).
- **Profile & Address Management (`app/routes/profile_routes.py`):** Full Vendor & Customer profile editing, avatar support, and multi-address delivery management (`/api/vendor/profile`, `/api/customer/profile`, `/api/addresses`).

---

## Milestone 4 – Optimization, Testing & Finalization

Milestone 4 packages ShopSense for production scale, 100k-row vectorized analytics, and containerized deployment:
- **100k Synthetic Dataset (`data/generate_large_dataset.py`):** Generates 100,000 transactions into `data/transactions_100k.csv`.
- **Vectorized Analytics (`backend/analytics/data_loader.py`):** Fast `pd.read_csv(..., low_memory=False)` loader and vectorized `revenue_kpi(df)`, `avg_sales(df)`, and `top_vendor(df)` executing in **0.0196s** (`< 1.0s`).
- **Modular FastAPI Backend (`backend/api/main.py`):** Exposes `/executive`, `/system-status`, `/sales`, `/forecast`, and `/recommendations/{product_id}`.
- **Executive & BI Dashboards (`dashboard/executive_dashboard.py`, `dashboard/business_intelligence.py`):** Streamlit + Plotly Express dashboards over the 100k dataset.
- **Validation, Monitoring & Logging (`backend/analytics/validation.py`, `backend/monitoring/`):**
  - `validate(actual, pred)` using `sklearn.metrics.mean_absolute_error` (`MAE = 218.57`), `monitor(mae)` drift check (`"Model Healthy"` when `MAE <= 300`), and `logs/system.log` via `backend/monitoring/logger.py`.
  - `python backend/analytics/validation.py` — Verifies 100,000 rows, zero nulls, KPI latency `< 1.0s` (`0.0045s`), 30-step forecast shape, non-empty recommendations, and model health.
- **Admin Portal & Testing:**
  - `dashboard/admin_portal.py` — Prints and renders the `SHOPSENSE ADMIN PORTAL` production status console.
  - `pytest backend/tests/ -p no:locust -v` — Integration, forecast, and recommendation tests (**4/4 passed**).
  - `locustfile.py` — Load testing against `/executive` and `/system-status`.
- **Documentation & Packaging:** `docs/UAT_REPORT.md` (30 participants, **89% overall**, **PASSED**), `docs/API_DOCUMENTATION.md`, `docs/ARCHITECTURE.md`, `docs/DEPLOYMENT_GUIDE.md`, `docs/MODEL_DOCUMENTATION.md`, `docs/OPERATIONS_MANUAL.md`, `docs/EVALUATION_SUMMARY.md`, `docker/Dockerfile`, and `deployment/docker-compose.yml` (`shopsense` service, `restart: always`).

---

## Author

**GAJULA ASHOK**  

