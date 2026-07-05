import streamlit as st

st.title("NabiQasim Sales Tool")

chain_val = st.number_input("Chain Total Amount (Rupees):", value=292813.0)
ahmad_val = st.number_input("Ahmad Total Amount (Rupees):", value=21737.0)
last_month = st.number_input("Last Month Total Sales:", value=400000.0)

if st.button("Generate Report"):
    current_month_sale = (chain_val / 11) + ahmad_val
    diff = current_month_sale - last_month
    trend = (current_month_sale / 4) * 27
    
    report = f"""
*Current Month Sales:* {int(current_month_sale)}
*Last Month Sales:* {int(last_month)}
*Difference:* {int(diff)}
*Trend (Expected):* {int(trend)}
    """
    st.text_area("Copy for WhatsApp:", report, height=150)
  
