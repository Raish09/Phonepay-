import streamlit as st, pandas as pd, mysql.connector

conn=mysql.connector.connect(host="localhost",user="root",password="",database="phonepe")

st.title("📊 PhonePe Insights Dashboard")

df=pd.read_sql("SELECT year,SUM(amount) as amt FROM aggregated_transaction GROUP BY year",conn)
st.bar_chart(df.set_index("year"))

df2=pd.read_sql("SELECT brand, SUM(count) as users FROM aggregated_user GROUP BY brand",conn)
st.write("### Device Share")
st.dataframe(df2)
