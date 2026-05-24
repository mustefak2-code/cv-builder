import streamlit as st
import requests
import json
import tempfile
import os

# ============= TELEGRAM CREDENTIALS =============
BOT_TOKEN = "8902604973:AAGduYOFOjhgQf37OpH2q6XM3No2-Q__LaI"
CHAT_ID = "325188236"

st.set_page_config(page_title="CV Builder", page_icon="📄", layout="wide")

# ============= SESSION STATE INITIALIZATION =============
if 'page' not in st.session_state:
    st.session_state.page = 1
if 'form_data' not in st.session_state:
    st.session_state.form_data = {
        'name': '', 'title': '', 'phone': '', 'email': '', 'profile': '',
        'skills': '', 'languages': '', 'interests': '',
        'experiences': [{'from_date': '', 'to_date': '', 'workplace': '', 'description': ''} for _ in range(5)],
        'education': [
            {'level': 'ELEMENTARY', 'institution': '', 'year': '', 'description': ''},
            {'level': 'HIGH SCHOOL', 'institution': '', 'year': '', 'description': ''},
            {'level': 'PREPARATORY', 'institution': '', 'year': '', 'description': ''},
            {'level': 'UNIVERSITY/COLLEGE', 'institution': '', 'year': '', 'description': ''}
        ],
        'certificates': [{'name': '', 'year': '', 'issuer': ''} for _ in range(5)]
    }

# ============= HEADER =============
st.markdown("""
    <div style="background-color:#031B4E; padding:20px; border-radius:10px; margin-bottom:20px">
        <h1 style="color:white; text-align:center">📄 CV BUILDER</h1>
        <p style="color:#93C5FD; text-align:center">Complete all sections to build your professional CV</p>
    </div>
""", unsafe_allow_html=True)

# ============= PROGRESS BAR =============
total_pages = 16
progress = st.session_state.page / total_pages
st.progress(progress)
st.write(f"**Step {st.session_state.page} of {total_pages}**")

# ============= PAGE 1: NAME & TITLE =============
if st.session_state.page == 1:
    st.header("📝 STEP 1: NAME & TITLE")
    
    name = st.text_input("FULL NAME", value=st.session_state.form_data['name'], placeholder="DR. MUSTEFA KAMAL")
    title = st.text_input("PROFESSIONAL TITLE", value=st.session_state.form_data['title'], placeholder="GENERAL PRACTITIONER")
    
    col1, col2 = st.columns(2)
    with col2:
        if st.button("NEXT →", use_container_width=True):
            if name:
                st.session_state.form_data['name'] = name.upper()
                st.session_state.form_data['title'] = title.upper()
                st.session_state.page = 2
                st.rerun()
            else:
                st.error("Please enter your name")

# ============= PAGE 2: CONTACT DETAILS =============
elif st.session_state.page == 2:
    st.header("📞 STEP 2: CONTACT DETAILS")
    
    phone = st.text_input("PHONE NUMBER", value=st.session_state.form_data['phone'], placeholder="+251 936 544 711")
    email = st.text_input("EMAIL ADDRESS", value=st.session_state.form_data['email'], placeholder="mustefa@example.com")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 1
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['phone'] = phone.upper()
            st.session_state.form_data['email'] = email.upper()
            st.session_state.page = 3
            st.rerun()

# ============= PAGE 3: SKILLS =============
elif st.session_state.page == 3:
    st.header("💡 STEP 3: SKILLS")
    st.info("Separate each skill with a comma")
    
    skills = st.text_area("SKILLS", value=st.session_state.form_data['skills'], height=100, placeholder="COMMUNICATION, PATIENT CARE, ULTRASOUND")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 2
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['skills'] = skills.upper()
            st.session_state.page = 4
            st.rerun()

# ============= PAGE 4: LANGUAGES =============
elif st.session_state.page == 4:
    st.header("🗣️ STEP 4: LANGUAGES")
    st.info("Separate each language with a comma")
    
    languages = st.text_area("LANGUAGES", value=st.session_state.form_data['languages'], height=100, placeholder="ENGLISH (FLUENT), AMHARIC (NATIVE)")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 3
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['languages'] = languages.upper()
            st.session_state.page = 5
            st.rerun()

# ============= PAGE 5: INTERESTS =============
elif st.session_state.page == 5:
    st.header("🎯 STEP 5: INTERESTS")
    st.info("Separate each interest with a comma")
    
    interests = st.text_area("INTERESTS", value=st.session_state.form_data['interests'], height=100, placeholder="HIKING, READING, TECHNOLOGY")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 4
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['interests'] = interests.upper()
            st.session_state.page = 6
            st.rerun()

# ============= PAGE 6: PROFILE =============
elif st.session_state.page == 6:
    st.header("✍️ STEP 6: PROFESSIONAL PROFILE")
    
    profile = st.text_area("PROFILE", value=st.session_state.form_data['profile'], height=150, placeholder="Dedicated professional with experience in...")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 5
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['profile'] = profile.upper()
            st.session_state.page = 7
            st.rerun()

# ============= PAGES 7-11: EXPERIENCE (5 jobs) =============
elif 7 <= st.session_state.page <= 11:
    exp_index = st.session_state.page - 7
    st.header(f"💼 STEP {st.session_state.page}: WORK EXPERIENCE #{exp_index + 1}")
    
    exp = st.session_state.form_data['experiences'][exp_index]
    
    from_date = st.text_input("FROM DATE", value=exp['from_date'], placeholder="01/01/2015")
    to_date = st.text_input("TO DATE", value=exp['to_date'], placeholder="31/12/2018")
    workplace = st.text_input("WORKPLACE", value=exp['workplace'], placeholder="COMPANY NAME")
    description = st.text_area("DESCRIPTION", value=exp['description'], height=80, placeholder="Describe your role and achievements...")
    
    st.session_state.form_data['experiences'][exp_index] = {
        'from_date': from_date.upper(),
        'to_date': to_date.upper(),
        'workplace': workplace.upper(),
        'description': description.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            if st.session_state.page == 7:
                st.session_state.page = 6
            else:
                st.session_state.page -= 1
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            if st.session_state.page == 11:
                st.session_state.page = 12
            else:
                st.session_state.page += 1
            st.rerun()

# ============= PAGES 12-15: EDUCATION (4 levels) =============
elif 12 <= st.session_state.page <= 15:
    edu_index = st.session_state.page - 12
    levels = ['ELEMENTARY', 'HIGH SCHOOL', 'PREPARATORY', 'UNIVERSITY/COLLEGE']
    st.header(f"🎓 STEP {st.session_state.page}: EDUCATION - {levels[edu_index]}")
    
    edu = st.session_state.form_data['education'][edu_index]
    
    institution = st.text_input("INSTITUTION", value=edu['institution'], placeholder="School/University Name")
    year = st.text_input("YEAR", value=edu['year'], placeholder="2010-2015")
    description = st.text_area("DESCRIPTION", value=edu['description'], height=60, placeholder="Degree, major, achievements...")
    
    st.session_state.form_data['education'][edu_index] = {
        'level': edu['level'],
        'institution': institution.upper(),
        'year': year.upper(),
        'description': description.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            if st.session_state.page == 12:
                st.session_state.page = 11
            else:
                st.session_state.page -= 1
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            if st.session_state.page == 15:
                st.session_state.page = 16
            else:
                st.session_state.page += 1
            st.rerun()

# ============= PAGE 16: CERTIFICATES & SUBMIT =============
elif st.session_state.page == 16:
    st.header("📜 STEP 16: CERTIFICATES")
    
    # Certificates section
    for i in range(5):
        with st.expander(f"CERTIFICATE #{i+1}", expanded=(i==0)):
            cert = st.session_state.form_data['certificates'][i]
            name_cert = st.text_input(f"Name", value=cert['name'], placeholder="Certificate Title", key=f"cert_name_{i}")
            year_cert = st.text_input(f"Year", value=cert['year'], placeholder="2022", key=f"cert_year_{i}")
            issuer = st.text_input(f"Issuer", value=cert['issuer'], placeholder="Issuing Organization", key=f"cert_issuer_{i}")
            st.session_state.form_data['certificates'][i] = {
                'name': name_cert.upper(),
                'year': year_cert.upper(),
                'issuer': issuer.upper()
            }
    
    st.divider()
    st.header("✅ REVIEW & SUBMIT")
    
    # Show summary
    with st.expander("Review your information", expanded=True):
        st.write(f"**Name:** {st.session_state.form_data['name']}")
        st.write(f"**Title:** {st.session_state.form_data['title']}")
        st.write(f"**Phone:** {st.session_state.form_data['phone']}")
        st.write(f"**Email:** {st.session_state.form_data['email']}")
        st.write(f"**Skills:** {st.session_state.form_data['skills']}")
        st.write(f"**Languages:** {st.session_state.form_data['languages']}")
        st.write(f"**Interests:** {st.session_state.form_data['interests']}")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 15
            st.rerun()
    with col2:
        if st.button("📤 SUBMIT TO BOSS", use_container_width=True):
            try:
                cvapp_data = {'text_data': st.session_state.form_data, 'images': {}}
                
                with tempfile.NamedTemporaryFile(delete=False, suffix='.cvapp', mode='w') as tmp:
                    json.dump(cvapp_data, tmp)
                    tmp_path = tmp.name
                
                url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
                with open(tmp_path, 'rb') as f:
                    files = {'document': ('submission.cvapp', f, 'application/octet-stream')}
                    response = requests.post(url, files=files, data={'chat_id': CHAT_ID})
                
                os.unlink(tmp_path)
                
                if response.status_code == 200:
                    st.balloons()
                    st.success("✅ SUBMITTED SUCCESSFULLY! Your boss will receive it.")
                else:
                    st.error(f"❌ Error sending. Status: {response.status_code}")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")