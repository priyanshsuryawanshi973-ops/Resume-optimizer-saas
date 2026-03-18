import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Resume Optimizer", page_icon="📄")

st.title("🚀 Advanced AI Resume Optimizer")
st.write("Apne resume ko job description ke hisaab se perfectly tailor karo. 100% Free!")

# BYOK Model - Unlimited for you!
api_key = st.text_input("Enter your free Google Gemini API Key (Get it from Google AI Studio):", type="password")

if api_key:
    genai.configure(api_key=api_key)
    
    job_desc = st.text_area("Yahan Job Description paste karo:")
    resume_text = st.text_area("Yahan apna current Resume text paste karo:")
    
    if st.button("Optimize Resume"):
        if job_desc and resume_text:
            with st.spinner("AI is optimizing your resume..."):
                try:
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    prompt = f"""
                    You are an expert ATS (Applicant Tracking System) optimizer and senior tech recruiter.
                    Review the following Resume against the Job Description.
                    1. Identify missing keywords.
                    2. Rewrite the resume bullet points to better match the job description while keeping it truthful.
                    3. Give an ATS Match percentage.
                    
                    Job Description: {job_desc}
                    Resume: {resume_text}
                    """
                    response = model.generate_content(prompt)
                    st.subheader("💡 Optimization Results")
                    st.write(response.text)
                except Exception as e:
                    st.error(f"Error: Make sure your API key is valid. Detail: {e}")
        else:
            st.warning("Please enter both Job Description and Resume.")
else:
    st.info("App use karne ke liye apni free API key daalein.")
