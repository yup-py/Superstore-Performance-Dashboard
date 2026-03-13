import streamlit as st
import pandas as pd
import sqlalchemy
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Configuration de la page
st.set_page_config(page_title="Superstore Analytics", layout="wide")

# Connexion à la base de données
engine = sqlalchemy.create_engine("postgresql+psycopg2://postgres:198237@localhost:5432/superstore_db")

@st.cache_data
def load_data():
    query = """
    SELECT 
        o.order_date, 
        d.sales, 
        d.profit, 
        p.product_name, 
        cat.category_name AS category, 
        r.region_name AS region,
        c.segment
    FROM order_details d
    JOIN orders o ON d.order_id = o.order_id
    JOIN products p ON d.product_id = p.product_id
    JOIN categories cat ON p.category_id = cat.category_id
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN states s ON c.state_id = s.state_id
    JOIN regions r ON s.region_id = r.region_id
    """
    data = pd.read_sql(query, engine)
    data['order_date'] = pd.to_datetime(data['order_date'])

    # --- FIX: Creer profit_margin hna bach mat-tla3ch KeyError ---
    data['profit_margin'] = (data['profit'] / data['sales'] * 100).fillna(0)

    return data

df = load_data()

# 2. Barre latérale (Filtres Interactifs)
st.sidebar.header("Filtres du Dashboard")

# Sélection des Régions
region_list = sorted(df['region'].unique())
selected_regions = st.sidebar.multiselect("Sélectionner les Régions", region_list, default=region_list)

# Sélection des Catégories
category_list = sorted(df['category'].unique())
selected_categories = st.sidebar.multiselect("Sélectionner les Catégories", category_list, default=category_list)

# --- Moteur de Filtrage ---
mask = (df['region'].isin(selected_regions)) & (df['category'].isin(selected_categories))
df_filtered = df[mask].copy() # .copy() bach n-avoidiw SettingWithCopyWarning

# 3. En-tête et KPIs
st.title("📊 Superstore Performance Dashboard")
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    total_sales = df_filtered['sales'].sum()
    st.metric("Ventes Totales", f"${total_sales:,.2f}")

with col2:
    total_profit = df_filtered['profit'].sum()
    st.metric("Profit Total", f"${total_profit:,.2f}")

with col3:
    avg_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    st.metric("Marge Bénéficiaire Moyenne", f"{avg_margin:.2f}%")

st.markdown("---")

# 4. Visualisations Graphiques
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Ventes par Catégorie")
    cat_sales = df_filtered.groupby('category')['sales'].sum().reset_index()
    st.bar_chart(data=cat_sales, x='category', y='sales')

with row1_col2:
    st.subheader("Profit vs Ventes par Région")
    fig, ax = plt.subplots()
    sns.scatterplot(data=df_filtered, x='sales', y='profit', hue='region', ax=ax)
    plt.grid(True, linestyle='--', alpha=0.6)
    st.pyplot(fig)

# --- Full width charts ---
st.subheader("Top 10 Produits par Ventes")
top_products = df_filtered.groupby('product_name')['sales'].sum().sort_values(ascending=False).head(10).reset_index()
st.bar_chart(data=top_products, x='product_name', y='sales')

st.subheader("Distribution de la Marge Bénéficiaire")
fig, ax = plt.subplots(figsize=(10,5))
# Db profit_margin ghada t-khdem hit creyina-ha f load_data
sns.histplot(df_filtered['profit_margin'], kde=True, bins=30, ax=ax, color='skyblue')
ax.set_xlabel("Profit Margin (%)")
ax.set_ylabel("Nombre de Commandes")
st.pyplot(fig)

st.subheader("Ventes par Segment")
segment_sales = df_filtered.groupby('segment')['sales'].sum().reset_index()
st.bar_chart(segment_sales, x='segment', y='sales')

# 5. Tendance Temporelle
st.subheader("Évolution Mensuelle des Ventes")
df_filtered['month'] = df_filtered['order_date'].dt.to_period('M').astype(str)
trend_data = df_filtered.groupby('month')['sales'].sum().reset_index()
st.line_chart(data=trend_data, x='month', y='sales')

st.success(f"Affichage de {len(df_filtered)} lignes de données filtrées.")
