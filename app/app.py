import streamlit as st
import duckdb
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parent
DATA_PATH=BASE_DIR/"gold_customer_rfm.parquet"
con=duckdb.connect()
rfm=con.execute("select * from read_parquet(?)",
                [str(DATA_PATH)]
).df()


SEGMENT_COLORS={
    "champions":"#10B981",
    "loyal customers":"#3B82F6",
    "Potential Loyalists":"8B5CF6",
    "at risk":"#F59E0B",
    "hibernating":"#64748B",
    "highest spending":"#64748B",
    "others":"#F59E0B"
}
BG="#E19EA6"
TEXT="#332117"


segment_summary = (
    rfm.groupby("customer_segment")
    .agg(total_customers=("customer_id", "nunique"))
    .reset_index()
)

total_customers = segment_summary["total_customers"].sum()

fig1 = go.Figure(go.Pie(
    labels=segment_summary["customer_segment"],
    values=segment_summary["total_customers"],
    hole=0.68,
    marker=dict(
        colors=[
            SEGMENT_COLORS.get(s, "#94A3B8")
            for s in segment_summary["customer_segment"]
        ],
        line=dict(color="white", width=3)
    ),
    textinfo="percent",
    hovertemplate=(
        "<b>%{label}</b><br>"
        "Customers: %{value:,.0f}<br>"
        "Share: %{percent}<extra></extra>"
    )
))

fig1.add_annotation(
    text=f"<b>{total_customers:,.0f}</b><br><sup>Customers</sup>",
    x=0.5, y=0.5,
    showarrow=False,
    font=dict(size=20, color=TEXT)
)

fig1.update_layout(
    title=dict(
        text="Customer Segment Distribution",
        x=0.02,
        font=dict(size=22, color=TEXT)
    ),
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(family="Arial", color=TEXT),
    height=480,
    margin=dict(t=80, b=35, l=30, r=30),
    legend=dict(orientation="h", y=-0.12)
)

revenue_summary = (
    rfm.groupby("customer_segment")
    .agg(
        total_revenue=("monetary", "sum"),
        total_customers=("customer_id", "nunique")
    )
    .reset_index()
)

revenue_summary["revenue_share"] = (
    revenue_summary["total_revenue"]
    / revenue_summary["total_revenue"].sum()
    * 100
)

revenue_summary = revenue_summary.sort_values(
    "total_revenue", ascending=True
)

fig2 = px.bar(
    revenue_summary,
    x="total_revenue",
    y="customer_segment",
    orientation="h",
    color="customer_segment",
    color_discrete_map=SEGMENT_COLORS,
    text="revenue_share",
    hover_data={
        "total_customers": ":,",
        "total_revenue": ":,.2f",
        "revenue_share": ":.2f"
    }
)

fig2.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside",
    cliponaxis=False
)

fig2.update_layout(
    title=dict(
        text="Revenue Contribution by Customer Segment",
        x=0.02,
        font=dict(size=22, color=TEXT)
    ),
    xaxis_title="Total Revenue",
    yaxis_title="",
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(family="Black", color=TEXT),
    height=480,
    showlegend=False,
    margin=dict(t=80, b=55, l=30, r=80),
    xaxis=dict(showgrid=True, gridcolor="#0000")
)


total_customers = rfm["customer_id"].nunique()
total_revenue = rfm["monetary"].sum()
total_segments = rfm["customer_segment"].nunique()

top_segment = (
    revenue_summary.sort_values("total_revenue", ascending=False)
    .iloc[0]["customer_segment"]
)

# dashboard metrics
st.title("Customer Intelligence")
st.caption("Retail Analytics | RFM Segmentation Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", f"{total_customers:,.0f}")

with col2:
    st.metric("Total Revenue", f"{total_revenue:,.2f}")

with col3:
    st.metric("Customer Segments", f"{total_segments}")

with col4:
    st.metric("Top Revenue Segment", top_segment)

st.divider()
# st.write(len(dashboard_html))
# st.markdown(dashboard_html, unsafe_allow_html=True)
st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
# python -m streamlit run app/app.py
