import requests
import streamlit as st

st.set_page_config(page_title="ShopSense Executive Dashboard", layout="wide")
st.title("ShopSense Executive Dashboard")

API_URL = "http://localhost:8000/executive"

try:
    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()
    data = response.json()
except Exception as exc:
    st.warning(f"Executive API offline or unreachable ({exc}). Falling back to local service.")
    from backend.services.executive_service import executive_metrics
    data = executive_metrics()

col1, col2, col3 = st.columns(3)
col1.metric("Revenue", f"${data['revenue']:,.2f}")
col2.metric("Average Sales", f"${data['average_sales']:,.2f}")
col3.metric("Top Vendor", f"Vendor #{data['top_vendor']}")
