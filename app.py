import streamlit as st
import google.generativeai as genai

# --- 1. PAGE CONFIGURATION (Pro Look) ---
st.set_page_config(page_title="ResumeAI Pro | ATS Optimizer", page_icon="🎯", layout="wide")

# --- 2. SECURE API KEY LOADING (Hidden from users) ---
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except Exception:
    st.error("⚙️ System Maintenance: Workspace is currently being updated. Please check back later.")
    st.stop()

# --- 3. SESSION STATE FOR LOGIN (Lead Capture) ---
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    # Beautiful Centered Login Screen
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<h1 style='text-align: center;'>🎯 ResumeAI Pro</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: gray;'>Bypass ATS algorithms with advanced AI optimization. 100% Free.</p>", unsafe_allow_html=True)
        st.divider()
        
        with st.form("login_form"):
            st.subheader("Sign in to your workspace")
            name = st.text_input("Full Name", placeholder="e.g. John Doe")
            email = st.text_input("Work or Student Email", placeholder="john@example.com")
            submit = st.form_submit_button("Access Optimizer ➔", use_container_width=True)
            
            if submit:
                if name and email:
                    st.session_state.authenticated = True
                    # Sirf first name nikalne ke liye
                    st.session_state.first_name = name.split()[0]
                    st.rerun()
                else:
                    st.error("Please provide both your name and email to continue.")
else:
    # --- 4. MAIN DASHBOARD (After Login) ---
    st.markdown(f"### 👋 Welcome back, {st.session_state.first_name}!")
    st.markdown("Instantly tailor your resume to any job description to maximize your interview shortlists.")
    st.divider()

    # Wide Layout using Columns
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 📄 Target Job Description")
        job_desc = st.text_area("Job Description", height=250, placeholder="Paste the complete responsibilities, requirements, and skills here...", label_visibility="collapsed")
        
    with col2:
        st.markdown("#### 📝 Your Current Resume")
        resume_text = st.text_area("Resume Text", height=250, placeholder="Paste your entire resume text (Experience, Education, Projects) here...", label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Pro Action Button
    if st.button("⚡ Run AI ATS Scan", type="primary", use_container_width=True):
        if job_desc.strip() and resume_text.strip():
            with st.spinner("🤖 Analyzing syntax, extracting keywords, and checking ATS compatibility..."):
                try:
                    # Smart Model Picker
                    best_model = None
                    for m in genai.list_models():
                        if 'generateContent' in m.supported_generation_methods:
                            best_model = m.name
                            break
                    
                    if best_model:
                        model = genai.GenerativeModel(best_model)
                        
                        # Highly strict and structured prompt
                        prompt = f"""
                        Act as an elite Silicon Valley Technical Recruiter and an advanced ATS system.
                        Review this Resume against the Job Description. Give output in strictly formatted Markdown:

                        ### 📊 ATS Match Score
                        [Provide a percentage like 75% and a brief 1-sentence professional verdict]

                        ### 🛑 Critical Missing Keywords
                        [List exactly 5 crucial skills/keywords present in the JD but missing in the Resume. Use bullet points.]

                        ### ✨ High-Impact Bullet Rewrites
                        [Take the 3 weakest bullet points from the resume. Rewrite them using the XYZ formula (Accomplished [X] as measured by [Y], by doing [Z]) to perfectly match the JD.]
                        * *Original:* [Weak point]
                          *Optimized:* [Pro point]

                        Job Description: {job_desc}
                        Resume: {resume_text}
                        """
                        
                        response = model.generate_content(prompt)
                        
                        st.success("✅ Analysis Complete! See your actionable insights below.")
                        
                        # Result Box
                        with st.container(border=True):
                            st.markdown(response.text)
                    else:
                        st.error("AI engine is currently unavailable.")
                except Exception as e:
                    st.error(f"⚠️ An error occurred during analysis: {e}")
        else:
            st.warning("⚠️ Please paste both the Job Description and your Resume text to run the scan.")
