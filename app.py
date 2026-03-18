import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Resume Optimizer", page_icon="📄")

st.title("🚀 Advanced AI Resume Optimizer")
st.write("Apne resume ko job description ke hisaab se perfectly tailor karo. 100% Free!")

# BYOK Model
api_key = st.text_input("Enter your free Google Gemini API Key:", type="password")

if api_key:
    genai.configure(api_key=api_key)
    
    job_desc = st.text_area(" Job Description box:")
    resume_text = st.text_area(" current Resume box :")
    
    if st.button("Optimize Resume"):
        if job_desc and resume_text:
            with st.spinner(" Advanced AI is optimizing your resume..."):
                try:
                    # SMART MODEL DETECTION - Ye khud active model dhundhega
                    best_model = None
                    for m in genai.list_models():
                        if 'generateContent' in m.supported_generation_methods:
                            best_model = m.name
                            break
                            
                    if best_model:
                        model = genai.GenerativeModel(best_model)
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
                    else:
                        st.error("Koi active model nahi mila. API Key check karein.")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter both Job Description and Resume.")
else:
    st.info("App use karne ke liye apni free API key daalein.")
