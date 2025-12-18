import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_canfig(
    page_title="Data Science Portfolio"
    icon="$$"
    layout="wide"
)

st.title("Data Science Intern Portfolio")
st.subheader("Machine Learning | Data Analysis | Web App Deployment")


st.markdown("---")

st.header("Technical Skills")
col1,col2,col3 =st.columns(3)

with col1:
    st.markdown("**Programming**\n- Python")

with col2:
    st.markdown("**Programming**\n- SQL")

with col3:
    st.markdown("**Programming**\n- JAVA")  

st.header("📌 Project: Income Prediction App")
st.write("""
This project predicts whether a user belongs to High or Low Income group.
""")

Age=st.number_input("Age",min_value=20,max_value=55,value=25)
Salary=("Monthly Salary", min_value=5000, max_value=200000, value=30000) 
Experience("Experience",min_value=10,max_value=55,value=25)

if st.button("Predict Income Group"):
  

if Salary>=50000:
  st.success("High income Group")
else:
  st.warning("Low Income Group")

st.subheader("📊 Salary Visualization")

salary_data = pd.DataFrame({
    "Month": ["Current", "After 1 Year", "After 2 Years"],
    "Salary": [Salary, Salary + 10000, Salary + 20000]
})

st.line_chart(salary_data.set_index("Month"))

st.markdown("---")



st.markdown("""
📧 **Email:** your_email@gmail.com  
🔗 **GitHub:** https://github.com/yourusername  
🚀 **Deployed using Streamlit**
""")
