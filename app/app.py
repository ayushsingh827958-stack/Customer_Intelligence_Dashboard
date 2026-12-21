import streamlit as st
import duckdb
import pandas as pd
import plotly.express as px
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from IPython.display import display, HTML
import plotly.express as px
import plotly.graph_objects as go

con=duckdb.connect()
rfm=con.execute("""
   select * from read_parquet('gold_customer_rfm.parquet') ;
""").df()


SEGMENT_COLORS={
    "champions":"#10B981",
    "loyal customers":"#3B82F6",
    "Potential Loyalists":"8B5CF6",
    "at risk":"#F59E0B",
    "hibernating":"#64748B",
    "highest spending":"#64748B",
    "others":"#F59E0B"
}
BG="#F7F8FC"
TEXT="#172033"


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
    font=dict(family="Arial", color=TEXT),
    height=480,
    showlegend=False,
    margin=dict(t=80, b=55, l=30, r=80),
    xaxis=dict(showgrid=True, gridcolor="#E5E7EB")
)


total_customers = rfm["customer_id"].nunique()
total_revenue = rfm["monetary"].sum()
total_segments = rfm["customer_segment"].nunique()

top_segment = (
    revenue_summary.sort_values("total_revenue", ascending=False)
    .iloc[0]["customer_segment"]
)

# Dashboard heading and KPI cards
dashboard_html = f"""

<div style="font-family:Arial;background:#F7F8FC;padding:25px;border-radius:15px;color:#172033">

    <h1 style="margin-bottom:5px">Customer Intelligence</h1>
    <p style="color:#64748B;margin-top:0">
        Retail Analytics | RFM Segmentation Overview
    </p>

    <div style="display:flex;gap:15px;margin:25px 0">

        <div style="background:white;padding:22px;border-radius:12px;flex:1">
            <p style="color:#64748B">Total Customers</p>
            <h2>{total_customers:,.0f}</h2>
        </div>

        <div style="background:white;padding:22px;border-radius:12px;flex:1">
            <p style="color:#64748B">Total Revenue</p>
            <h2>{total_revenue:,.2f}</h2>
        </div>

        <div style="background:white;padding:22px;border-radius:12px;flex:1">
            <p style="color:#64748B">Customer Segments</p>
            <h2>{total_segments}</h2>
        </div>

        <div style="background:white;padding:22px;border-radius:12px;flex:1">
            <p style="color:#64748B">Top Revenue Segment</p>
            <h2 style="font-size:19px">{top_segment}</h2>
        </div>
"""
st.markdown(dashboard_html, unsafe_allow_html=True)
st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
