# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mysql.connector
from mysql.connector import Error
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Amazon Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Database connection function
def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='san123',
            database='amazon_dashboard'
        )
        return connection
    except Error as e:
        st.error(f"Database connection error: {e}")
        return None

# Load data from database
@st.cache_data(ttl=3600)
def load_sales_data():
    connection = get_db_connection()
    if connection:
        query = "SELECT * FROM sales"
        df = pd.read_sql(query, connection)
        connection.close()
        return df
    return pd.DataFrame()

# Main app
def main():
    st.title("📊 Amazon Sales Dashboard")
    
    # Load data
    df = load_sales_data()
    
    if df.empty:
        st.warning("No data available. Please run the data generation and database setup scripts first.")
        return
    
    # Convert date column
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    
    # Sidebar filters
    st.sidebar.header("Filters")
    
    # Date range filter
    min_date = df['sale_date'].min().date()
    max_date = df['sale_date'].max().date()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    if len(date_range) == 2:
        start_date, end_date = date_range
        df = df[(df['sale_date'].dt.date >= start_date) & 
                (df['sale_date'].dt.date <= end_date)]
    
    # Category filter
    categories = st.sidebar.multiselect(
        "Select Categories",
        options=df['category'].unique(),
        default=df['category'].unique()
    )
    
    if categories:
        df = df[df['category'].isin(categories)]
    
    # Main metrics
    st.header("Key Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_sales = df['total_sale'].sum()
        st.metric("Total Sales", f"${total_sales:,.2f}")
    
    with col2:
        avg_order_value = df['total_sale'].mean()
        st.metric("Avg Order Value", f"${avg_order_value:,.2f}")
    
    with col3:
        total_orders = len(df)
        st.metric("Total Orders", f"{total_orders:,}")
    
    with col4:
        avg_rating = df['rating'].mean()
        st.metric("Avg Rating", f"{avg_rating:.1f}/5")
    
    # Charts
    st.header("Sales Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Sales by category
        category_sales = df.groupby('category')['total_sale'].sum().sort_values(ascending=False)
        fig1 = px.bar(
            x=category_sales.index,
            y=category_sales.values,
            title="Total Sales by Category",
            labels={'x': 'Category', 'y': 'Total Sales ($)'}
        )
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        # Monthly sales trend
        monthly_sales = df.groupby(df['sale_date'].dt.to_period('M'))['total_sale'].sum()
        monthly_sales.index = monthly_sales.index.astype(str)
        fig2 = px.line(
            x=monthly_sales.index,
            y=monthly_sales.values,
            title="Monthly Sales Trend",
            labels={'x': 'Month', 'y': 'Total Sales ($)'}
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # Top products
    st.subheader("Top 10 Products by Revenue")
    top_products = df.groupby('product')['total_sale'].sum().nlargest(10)
    fig3 = px.bar(
        x=top_products.values,
        y=top_products.index,
        orientation='h',
        title="Top 10 Products",
        labels={'x': 'Total Revenue ($)', 'y': 'Product'}
    )
    st.plotly_chart(fig3, use_container_width=True)
    
    # Customer analysis
    st.header("Customer Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Rating distribution
        fig4 = px.histogram(
            df, 
            x='rating',
            title="Rating Distribution",
            nbins=5
        )
        st.plotly_chart(fig4, use_container_width=True)
    
    with col2:
        # Sales by day of week
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        sales_by_day = df.groupby('day_of_week')['total_sale'].sum().reindex(day_order)
        fig5 = px.bar(
            x=sales_by_day.index,
            y=sales_by_day.values,
            title="Sales by Day of Week",
            labels={'x': 'Day', 'y': 'Total Sales ($)'}
        )
        st.plotly_chart(fig5, use_container_width=True)
    
    # Raw data view
    if st.checkbox("Show Raw Data"):
        st.subheader("Raw Data")
        st.dataframe(df, use_container_width=True)

if __name__ == "__main__":
    main()
