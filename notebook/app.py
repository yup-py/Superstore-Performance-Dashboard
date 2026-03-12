import streamlit as st
import pandas as pd
import sqlalchemy
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(page_title="Superstore Analytics", layout="wide")

# 1. Database Connection
engine = sqlalchemy.create_engine("postgresql+psycopg2://postgres:198237@localhost:5432/superstore_db")

@st.cache_data
def get_data():
    query = """
    SELECT od.sales, od.profit, od.quantity, o.order_date, 
           cat.category_name AS category, r.region_name AS region,
           c.segment
    FROM order_details od
    JOIN orders o ON od.order_id = o.order_id
    JOIN products p ON od.product_id = p.product_id
    JOIN categories cat ON p.category_id = cat.category_id
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN states s ON c.state_id = s.state_id
    JOIN regions r ON s.region_id = r.region_id;
    """
    data = pd.read_sql(query, engine)
    data['order_date'] = pd.to_datetime(data['order_date'])
    return data

df = get_data()

# 2. Sidebar Filters (The Interactivity Hub)
st.sidebar.header("Dashboard Filters")
region_list = df['region'].unique()
category_list = df['category'].unique()

selected_regions = st.sidebar.multiselect("Select Regions", region_list, default=region_list)
selected_categories = st.sidebar.multiselect("Select Categories", category_list, default=category_list)

# --- THE FILTER ENGINE ---
# This ensures that ALL subsequent metrics and graphs react to your clicks
mask = (df['region'].isin(selected_regions)) & (df['category'].isin(selected_categories))
df_filtered = df[mask]

# 3. Main KPIs (Required Task)
st.title("📊 Superstore Performance Dashboard")
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    total_sales = df_filtered['sales'].sum()
    st.metric("Total Sales", f"${total_sales:,.2f}")

with col2:
    total_profit = df_filtered['profit'].sum()
    st.metric("Total Profit", f"${total_profit:,.2f}")

with col3:
    # Calculating Average Profit Margin
    avg_margin = (total_profit / total_sales * 100) if total_sales != 0 else 0
    st.metric("Average Profit Margin", f"{avg_margin:.2f}%")

st.markdown("---")

# 4. Interactive Graphics (Multiple Charts)
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Sales by Category")
    # Streamlit native charts are automatically interactive (zoom/hover)
    st.bar_chart(data=df_filtered, x='category', y='sales')

with row1_col2:
    st.subheader("Profit vs. Sales Correlation")
    fig, ax = plt.subplots()
    sns.scatterplot(data=df_filtered, x='sales', y='profit', hue='region', ax=ax)
    st.pyplot(fig)

st.subheader("Monthly Sales Trend")
df_filtered['month'] = df_filtered['order_date'].dt.to_period('M').astype(str)
trend_data = df_filtered.groupby('month')['sales'].sum().reset_index()
st.line_chart(data=trend_data, x='month', y='sales')
