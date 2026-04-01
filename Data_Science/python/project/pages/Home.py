import streamlit as st
import pandas as pd
df = pd.read_csv("C:\Users\veera\Downloads\Superstore sales dataset.csv",encoding='latin1')
print(df.head())

total_sales=df['Sales'].sum()
total_profit=df['Profit'].sum()
total_orders=df['Order ID'].nunique()

total_quantity=df['Quantity'].sum()
averge_order_values=total_sales/total_orders
profit_margin=total_profit/total_sales

total_customers=df['Customer ID'].nunique()
sales_per_customer=total_sales/total_customers
profit_per_customer=total_profit/total_customers

st.title("SuperStore Sales Dashboard")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders}")  
col4, col5, col6 = st.columns(3)
col4.metric("Total Quantity", f"{total_quantity}")
col5.metric("Average Order Value", f"${averge_order_values:,.2f}")
col6.metric("Profit Margin", f"{profit_margin:.2%}")
col7, col8,col9 = st.columns(3)
col7.metric("Total Customers", f"{total_customers}")
col8.metric("Sales per Customer", f"${sales_per_customer:,.2f}")
col9.metric("Profit per Customer", f"${profit_per_customer:,.2f}")



st.metric("Totalsales",1000,-100