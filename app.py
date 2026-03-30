import streamlit as st
import pandas as pd
import mysql.connector


# =========================
# DATABASE CONNECTION
# =========================
conn = mysql.connector.connect(
    host="centerbeam.proxy.rlwy.net",
    user="root",
    password="UCQicohKTAHSERrQmVjwQSkOqHggBnLM",
    database="railway",
    port=36897
)

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="PhonePe Dashboard",
    layout="wide",
    page_icon="📊"
)

st.title("PhonePe Transaction Insights Dashboard")
st.write("* Explore the latest trends and insights from PhonePe's transaction data across India.")
st.write("* Use the filters on the left to customize your view and dive deep into the data!")
st.write("* Data is sourced from the PhonePe Pulse dataset and updated regularly for the most accurate insights.")

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header("🔎 Filters")

# Fetch years
years = pd.read_sql("SELECT DISTINCT year FROM aggregated_transaction", conn)
year = st.sidebar.selectbox("Select Year", sorted(years['year'].tolist()))

# Fetch states
states = pd.read_sql("SELECT DISTINCT state FROM aggregated_transaction", conn)
state = st.sidebar.selectbox("Select State", states['state'].tolist())

# =========================
# KPI SECTION
# =========================

st.caption("---")

st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

# Total Transaction Amount
query1 = f"""
SELECT SUM(amount) as total
FROM aggregated_transaction
WHERE year={year} AND state='{state}'
"""
df1 = pd.read_sql(query1, conn)

# Total Transaction Count
query2 = f"""
SELECT SUM(count) as total
FROM aggregated_transaction
WHERE year={year} AND state='{state}'
"""
df2 = pd.read_sql(query2, conn)

# Total Users
query3 = f"""
SELECT SUM(registered_users) as total
FROM map_user
WHERE year={year}
"""
df3 = pd.read_sql(query3, conn)

def format_indian_number(num):
    if num >= 1_00_00_00_000:  # 1000 Cr+
        return f"₹ {num/1_00_00_00_000:.2f} Lakh Cr"
    elif num >= 1_00_00_000:  # Crores
        return f"₹ {num/1_00_00_000:.2f} Cr"
    elif num >= 1_00_000:  # Lakhs
        return f"₹ {num/1_00_000:.2f} L"
    else:
        return f"₹ {num:,}"

amount = df1['total'][0]
transactions = df2['total'][0]
users = df3['total'][0]

col1.metric(
    "💰 Total Transaction Value",
    format_indian_number(amount),
    help="Total money transacted in selected filters"
)

col2.metric(
    "🔄 Total Transactions",
    f"{transactions/1e7:.2f} Cr",
    help="Number of transactions performed"
)

col3.metric(
    "👥 Total Users",
    f"{users/1e7:.2f} Cr",
    help="Total registered users"
)

# =========================
# STATE-WISE COMPARISON
# =========================
st.caption("---")

import plotly.express as px

st.subheader("1. 🌍 Top States by Transactions")

query = f"""
SELECT state, SUM(amount) as total
FROM aggregated_transaction
WHERE year={year}
GROUP BY state
ORDER BY total DESC
LIMIT 10
"""
df = pd.read_sql(query, conn)

fig = px.bar(
    df,
    x="state",
    y="total",
    color="total",
    title="Top 10 States"
)

fig.update_layout(template="plotly_dark")
st.plotly_chart(fig, use_container_width=True)


# =========================
# TRANSACTION TYPE ANALYSIS
# =========================
import plotly.express as px

st.subheader("2. 💳 Transaction Type Distribution")

query4 = f"""
SELECT transaction_type, SUM(amount) as total
FROM aggregated_transaction
WHERE year={year} AND state='{state}'
GROUP BY transaction_type
"""
df4 = pd.read_sql(query4, conn)

fig = px.bar(
    df4,
    x="transaction_type",
    y="total",
    color="transaction_type",
    title="Transaction Distribution",
    text_auto=True
)

fig.update_layout(
    xaxis_title="Transaction Type",
    yaxis_title="Amount",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# TOP DISTRICTS
# =========================
st.subheader("3. 🏆 Top 10 Districts")

query5 = f"""
SELECT district, SUM(amount) as total
FROM map_transaction
WHERE year={year}
GROUP BY district
ORDER BY total DESC
LIMIT 10
"""
df5 = pd.read_sql(query5, conn)

fig2 = px.bar(
    df5,
    x="total",
    y="district",
    orientation='h',
    color="total",
    title="Top Performing Districts"
)

fig2.update_layout(template="plotly_dark")

st.plotly_chart(fig2, use_container_width=True)

# =========================
# YEARLY TREND
# =========================
st.subheader("4. 📈 Yearly Transaction Trend")
query6 = f"""
SELECT year, SUM(amount) as total
FROM aggregated_transaction
GROUP BY year
ORDER BY year
"""
df6 = pd.read_sql(query6, conn)

fig3 = px.line(
    df6,
    x="year",
    y="total",
    markers=True,
    title="Transaction Growth Over Time",
    labels={"year": "Year", "total": "Total Transaction Amount (₹)"}
)

# Upgrade the visual styling of the line and markers
fig3.update_traces(
    line_color="#8B5CF6",         # A sleek, modern purple color
    line_width=4,                 # Thicker, bolder line
    marker=dict(size=8, color="#ffffff", line=dict(width=2, color="#8B5CF6")), # Distinct white dots with colored borders
    fill='tozeroy',               # Adds a professional shaded area underneath the line
    fillcolor='rgba(139, 92, 246, 0.1)' # Makes the shaded area mostly transparent
)

# Clean up the background, grid, and hover effects
fig3.update_layout(
    template="plotly_dark",
    plot_bgcolor="rgba(0,0,0,0)", # Makes the chart background perfectly blend with Streamlit
    paper_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(showgrid=False, dtick=1), # Removes distracting vertical lines & forces years to be whole numbers
    yaxis=dict(showgrid=True, gridcolor="#333333"), # Keeps subtle horizontal lines for readability
    hovermode="x unified"         # Creates a premium vertical line tooltip when hovering
)

st.plotly_chart(fig3, use_container_width=True)

# =========================
# INSURANCE ANALYSIS
# =========================
st.subheader("5. 🛡️ Insurance Transactions")

query7 = """
SELECT year, SUM(amount) as total
FROM aggregated_insurance
GROUP BY year
ORDER BY year
"""
df7 = pd.read_sql(query7, conn)

fig4 = px.line(
    df7,
    x="year",
    y="total",
    markers=True,
    title="Insurance Adoption Growth",
    labels={"year": "Year", "total": "Total Insurance Amount (₹)"}
)

# Upgrade the visual styling with an Emerald Green theme
fig4.update_traces(
    line_color="#10B981",         # A premium financial green
    line_width=4,                 # Bold line
    marker=dict(size=8, color="#ffffff", line=dict(width=2, color="#10B981")), 
    fill='tozeroy',               # This creates the "Area" chart effect
    fillcolor='rgba(16, 185, 129, 0.15)' # A smooth, semi-transparent green fade underneath
)

# Clean up the layout and fix the decimal year issue
fig4.update_layout(
    template="plotly_dark",
    plot_bgcolor="rgba(0,0,0,0)", # Seamless background blending
    paper_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(
        showgrid=False, 
        dtick=1  # <--- This is the magic line that forces years to be 2020, 2021, 2022
    ), 
    yaxis=dict(showgrid=True, gridcolor="#333333"),
    hovermode="x unified"         # Premium vertical tracking line on hover
)

st.plotly_chart(fig4, use_container_width=True)

# =========================
# Payment Share
# =========================
st.subheader("6. 📊 Payment Share")

fig5 = px.pie(
    df4,
    names="transaction_type",
    values="total",
    title="Payment Method Share"
)

fig5.update_layout(template="plotly_dark")

st.plotly_chart(fig5, use_container_width=True)

# =========================
# QUARTERLY TREND
# =========================
st.subheader("7. 📅 Quarterly Transaction Trend")

query = f"""
SELECT quarter, SUM(amount) as total
FROM aggregated_transaction
WHERE year={year}
GROUP BY quarter
ORDER BY quarter
"""
df_q = pd.read_sql(query, conn)

fig = px.line(
    df_q,
    x="quarter",
    y="total",
    markers=True,
    title="Quarterly Growth"
)

fig.update_layout(template="plotly_dark")
st.plotly_chart(fig, use_container_width=True)

# =========================
# STATE HEATMAP
# =========================
st.subheader("8. 🌡️ State Correlation Heatmap")

query = f"""
SELECT state, SUM(amount) as total, SUM(count) as transactions
FROM aggregated_transaction
WHERE year={year}
GROUP BY state
"""
df_heat = pd.read_sql(query, conn)

import seaborn as sns
import matplotlib.pyplot as plt

corr = df_heat[['total', 'transactions']].corr()

fig, ax = plt.subplots(figsize=(4, 3)) 

sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)

st.pyplot(fig, use_container_width=False)
# =========================
# SCATTER PLOT
# =========================
st.subheader("9. 📍 Transaction vs Value Analysis")

fig = px.scatter(
    df_heat,
    x="transactions",
    y="total",
    size="total",
    color="state",
    title="Transaction Count vs Transaction Value",
    hover_name="state"
)

fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)



# =========================
# TOP VS OTHERS
# =========================
st.subheader("10. 🏆 Top 5 vs Others")

top5 = df_heat.sort_values(by="total", ascending=False).head(5)
others = df_heat.sort_values(by="total", ascending=False).iloc[5:]

data = pd.DataFrame({
    "Category": ["Top 5 States", "Others"],
    "Value": [top5['total'].sum(), others['total'].sum()]
})

fig = px.pie(
    data,
    names="Category",
    values="Value",
    title="Top 5 Contribution"
)

fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)

# =========================
# BOX PLOT
# =========================
st.subheader("11. 📦 District Transaction Spread")

query = f"""
SELECT district, SUM(amount) as total
FROM map_transaction
WHERE year={year}
GROUP BY district
"""
df_box = pd.read_sql(query, conn)

fig = px.box(
    df_box,
    y="total",
    title="Distribution of District Transactions"
)

fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)

# =========================
# YoY GROWTH
# =========================
st.subheader("12. 📊 Year-on-Year Growth")

df6['growth'] = df6['total'].pct_change() * 100

fig = px.bar(
    df6,
    x="year",
    y="growth",
    title="Yearly Growth (%)",
    text_auto=True
)

fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)
