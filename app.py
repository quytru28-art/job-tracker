import streamlit as st
from database import init_db, add_job, get_all_jobs, delete_job, update_status
import pandas as pd
from ml_model import predict_callback

st.set_page_config(page_title="Job Tracker", page_icon=" 💼 ",layout="wide")

init_db()

st.title("💼 Job Application Tracker")

st.subheader("➕ Add New Application")
with st.form("add_job_form"):
    company = st.text_input("Company Name")
    position = st.text_input("Position")
    status = st.selectbox("Status", ["Applied", "Interview","Offer","Rejected"])
    note = st.text_area("Note(optional)")
    submitted = st.form_submit_button("Add job")
    
    if submitted:
        if company and position:
            add_job(company, position, status, note)
            st.success(f"{position} at {company} added successfully")
        else:
            st.error("Company and Position are required")
            
st.subheader("📋 All Applications")
jobs = get_all_jobs()
if jobs:
    df = pd.DataFrame(jobs, columns=["ID", "Company", "Position", "Status", "Date Applied", "Notes"])
    st.dataframe(df.set_index("ID"), use_container_width=True)
else:
    st.info("No Application yet. Added first one in above")
    
st.subheader(":bar_chart: Summary")


if jobs:
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Applications", len(df))
    col2.metric("Applied", len(df[df["Status"] == "Applied"]))
    col3.metric("Interviews", len(df[df["Status"] == "Interview"]))
    col4.metric("Offers", len(df[df["Status"] == "Offer"]))
    
    st.subheader(":chart_with_upwards_trend: Application by status")
    status_counts = df["Status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Counts"]
    st.bar_chart(status_counts.sort_values("Counts").set_index("Status")["Counts"])
    
    
st.subheader("✏️ Update or Delete a Job")

if jobs:
    job_ids = df["ID"].tolist()
    selected_id = st.selectbox("Select Job ID", job_ids)

    selected_job = df[df["ID"] == selected_id].iloc[0]
    st.markdown(f"**Company:** {selected_job['Company']} | **Position:** {selected_job['Position']} | **Status:** {selected_job['Status']}")

    new_status = st.selectbox("New Status", ["Applied", "Interview", "Offer", "Rejected"])

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Update Status", use_container_width=True):
            update_status(selected_id, new_status)
            st.success("Status updated!")
            st.rerun()
    with col2:
        if st.button("🗑️ Delete Job", use_container_width=True):
            delete_job(selected_id)
            st.success("Job deleted!")
            st.rerun()
        
st.subheader(":robot: Predict Callback Chance")

with st.form("precit_form"):
    pred_company = st.text_input("Company Name")
    pred_position = st.text_input("Position")
    predict_submitted = st.form_submit_button("predict")
    
    if predict_submitted:
        if pred_company and pred_position:
            probabbility, error = predict_callback(pred_company, pred_position)
            if error:
                st.warning(error)
            elif probabbility >= 50:
                st.success(f"✅ {probabbility}% chance of getting callback!")
            else:
                st.error(f"❌ {probabbility}% chance of gettting callback!")
                
        else:
            st.error("please enter both company and position")