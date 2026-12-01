# ShopSense Operations Manual

## Daily Tasks
- **Monitor Logs:** Inspect `logs/system.log` for API requests, validation runs, and model health alerts.
- **Validate Models:** Run `python backend/analytics/validation.py` and confirm `Model Healthy` (`MAE <= 300`).
- **Review Dashboard:** Check `dashboard/executive_dashboard.py` and `dashboard/admin_portal.py` for KPI anomalies.

## Weekly Tasks
- **Backup Database:** Archive `data/transactions_100k.csv` and relational database snapshots.
- **Validate APIs:** Run `pytest backend/tests/ -p no:locust -v` to confirm all integration and service tests pass.

## Monthly Tasks
- **Retrain Models:** If `MAE > 300` (`Retraining Required`), retrain forecasting and recommendation models.
- **Load & Performance Testing:** Run `locust -f locustfile.py --host=http://localhost:8000` to verify throughput and latency.
