import streamlit as st
import pandas as pd
import pickle

with open("employee_attrition_model.pkl","rb") as f:
    model = pickle.load(f)
st.set_page_config(page_title="Employee Attrition Predictor")
st.title("Employee Attrition Predictor")

Monthly_Income =st.number_input("Monthly_Income",min_value=0.0)
rating_map = {
    "Poor": 1,
    "Average": 2,
    "Good": 3,
    "Very Good": 4,
    "Excellent": 5
}

Work_Life_Balance = rating_map[
    st.select_slider(
        "Work_Life_Balance",
        options=list(rating_map.keys())
    )
]
Job_Satisfaction = rating_map[st.selectbox("Job_Satisfaction", list(rating_map.keys()))]

Performance_Rating = st.slider("Performance_Rating", 1.0, 5.0, 3.0)
Employee_Engagement_Score = st.slider("Employee_Engagement_Score", 1.0,10.0,5.0)
Savings_Ratio = st.number_input("Savings_Ratio",min_value=0.0)
Work_Stress_Score = st.slider("Work_Stress_Score",1.0,20.0,10.0)
Job_Hopping_Count = st.number_input("Job_Hopping_Count",min_value=0.0)
Absenteeism_Days = st.number_input("Absenteeism_Day",min_value=0.0)
Salary_Hike_Percentage = st.number_input("Salary_Hike_Percentage",min_value=0.0)

if st.button("Predict Attrition"):
    input_data = pd.DataFrame({
       "Monthly_Income" : [Monthly_Income],
       "Job_Satisfaction" : [Job_Satisfaction],
       "Work_Life_Balance" : [Work_Life_Balance],
       "Performance_Rating" : [Performance_Rating],
       "Employee_Engagement_Score" : [Employee_Engagement_Score],
       "Savings_Ratio" : [Savings_Ratio],
       "Work_Stress_Score" : [Work_Stress_Score],
       "Job_Hopping_Count" : [Job_Hopping_Count],
       "Absenteeism_Days" : [Absenteeism_Days],
       "Salary_Hike_Percentage" : [Salary_Hike_Percentage]
    })

    prediction = model.predict(input_data)[0]
    st.subheader("Prediction Result")
    if prediction == 1:
        st.error(
            "Employee Likely To Leave"
        )
    else:
        st.success(
            "Employee Likely To Stay"
        )
        


