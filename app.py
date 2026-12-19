import streamlit as st

from utils.jobs import load_jobs
from utils.ui import header, language_picker

header("💼", "Job Shughal", "Pakistan ka AI-powered job companion — dhoondein, tayyari karein, scam se bachein")
language_picker()

jobs = load_jobs()
c1, c2, c3 = st.columns(3)
c1.metric("Jobs listed", len(jobs))
c2.metric("Shehar", jobs["city"].nunique())
c3.metric("Categories", jobs["category"].nunique())

st.markdown("### Kyun Job Shughal?")
st.write(
    "Pakistan mein hazaron graduates ko achi CV, interview ki tayyari aur sahi guidance nahi milti, "
    "aur fake job ads se log loot jaate hain. Job Shughal ye sab masail AI se hal karta hai — "
    "Urdu, Roman Urdu aur English mein."
)

features = [
    ("🔎 Smart Job Search", "Roman Urdu mein likhein: *'Karachi mein data entry ki job'* — AI khud filters laga deta hai. Skills se match % bhi."),
    ("📄 AI CV Builder", "Apni info Urdu/Roman Urdu mein likhein, professional English CV aur cover letter tayyar."),
    ("🎯 ATS Score Checker", "CV ko job description se match karein, score aur missing keywords dekhein."),
    ("🎤 Mock Interview Coach", "AI interviewer sawal puchta hai, har jawab par feedback aur score deta hai."),
    ("🛡️ Fake Job Detector", "Job post ya WhatsApp message paste karein, scam ke red flags foran dekhein."),
    ("📈 Skill Gap Roadmap", "Target job ke liye kya seekhna hai, 30/60/90 din ka free learning plan."),
    ("🏢 Employer Tools", "Behtar job description likhein aur candidates ki CVs ko AI se rank karwayein."),
]
cols = st.columns(2)
for i, (title, desc) in enumerate(features):
    with cols[i % 2].container(border=True):
        st.markdown(f"**{title}**")
        st.write(desc)

st.info("👈 Left sidebar se koi bhi feature chunein.")
st.caption("Note: jobs ka data demo/sample hai. AI ke jawab rehnumai ke liye hain, final faisla khud karein.")
