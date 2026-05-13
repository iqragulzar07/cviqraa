
import base64

# Load image
with open('b64_temp.txt', 'r') as f:
    PROFILE_IMAGE_B64 = f.read().strip()

# Load CSS
with open('assets/style.css', 'r', encoding='utf-8') as f:
    CSS_CONTENT = f.read()

# Load JS
with open('assets/script.js', 'r', encoding='utf-8') as f:
    JS_CONTENT = f.read()

# Build contact HTML
contact_items = [
    {"icon": "✉️", "label": "Email", "value": "gulzariqra87@gmail.com", "link": "https://mail.google.com/mail/?view=cm&fs=1&to=gulzariqra87@gmail.com&su=Inquiry%20from%20Portfolio&body=Hi%20Iqra,", "id": "email-card", "type": "mail"},
    {"icon": "📞", "label": "Phone", "value": "+971 50 622 4979", "link": "tel:+971506224979", "id": "phone-card", "type": "phone"},
    {"icon": "📍", "label": "Location", "value": "Abu Dhabi, UAE", "link": "https://www.google.com/maps/place/Abu+Dhabi+-+United+Arab+Emirates", "id": "location-card", "type": "external"},
    {"icon": "🔗", "label": "LinkedIn", "value": "iqra-gulzar", "link": "https://www.linkedin.com/in/iqra-gulzar-049a23209/", "id": "linkedin-card", "type": "external"}
]

contact_cols_html = ""
for item in contact_items:
    if item['type'] in ["mail", "phone"]:
        contact_cols_html += f"<div class='contact-card-wrapper'><div id='{item['id']}' class='glass-card' style='display: flex; align-items: center; gap: 1rem; padding: 1rem; background: rgba(0, 0, 0, 0.3); border-radius: 12px; border: 1px solid rgba(0, 210, 255, 0.1); cursor: default; margin-bottom: 0;'><div style='font-size: 1.5rem; background: rgba(0, 210, 255, 0.1); width: 50px; height: 50px; display: flex; align-items: center; justify-content: center; border-radius: 10px;'>{item['icon']}</div><div><div style='font-size: 0.8rem; color: #94a3b8;'>{item['label']}</div><div style='color: white; font-weight: 500; font-size: 0.9rem;'>{item['value']}</div></div></div></div>"
    else:
        target_attr = "target='_blank'" if item['type'] == "external" else ""
        contact_cols_html += f"<a href='{item['link']}' {target_attr} class='contact-card-wrapper'><div id='{item['id']}' class='glass-card' style='display: flex; align-items: center; gap: 1rem; padding: 1rem; background: rgba(0, 0, 0, 0.3); border-radius: 12px; border: 1px solid rgba(0, 210, 255, 0.1); cursor: pointer; margin-bottom: 0;'><div style='font-size: 1.5rem; background: rgba(0, 210, 255, 0.1); width: 50px; height: 50px; display: flex; align-items: center; justify-content: center; border-radius: 10px;'>{item['icon']}</div><div><div style='font-size: 0.8rem; color: #94a3b8;'>{item['label']}</div><div style='color: white; font-weight: 500; font-size: 0.9rem;'>{item['value']}</div></div></div></a>"

whatsapp_html = '<div style="margin-top: 2rem; display: flex; justify-content: center;"><a href="https://wa.me/971506224979?text=Hi%20Iqra,%20I%20am%20reaching%20out%20from%20your%20portfolio..." target="_blank" style="text-decoration: none;"><div class="whatsapp-pulse" style="display: flex; align-items: center; gap: 0.8rem; background: #25D366; color: white; padding: 12px 30px; border-radius: 50px; font-weight: bold;"><span>💬</span> Chat on WhatsApp</div></a></div>'
footer_html = '<div style="margin-top: 2rem; border-top: 1px solid rgba(255, 255, 255, 0.1); padding-top: 1.5rem; display: flex; justify-content: center; gap: 2rem; color: #94a3b8; font-size: 0.9rem;"><div style="display: flex; align-items: center; gap: 0.5rem;"><span style="color: #f59e0b;">💳</span> Golden Visa Holder</div><div style="display: flex; align-items: center; gap: 0.5rem;"><span style="color: #ef4444;">🚗</span> UAE Driving License Holder</div></div>'

# Main App Template
APP_TEMPLATE = '''import streamlit as st
import streamlit.components.v1 as components
import base64
import os

# --- CONFIGURATION ---
st.set_page_config(
    page_title="Iqra Gulzar | Data Scientist & Support Engineer",
    page_icon="👩‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- ASSETS ---
PROFILE_IMAGE_B64 = """IMAGE_B64_PLACEHOLDER"""

# CSS Injection
# Includes specific targeting for the component iframe to make it the full-screen background
st.markdown("""
<style>
CSS_CONTENT_PLACEHOLDER

/* Force the Streamlit component iframe to be a full-screen fixed background */
iframe[title="streamlit_components.v1.html"] {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    border: none !important;
    z-index: -100 !important;
    pointer-events: none !important;
    background: transparent !important;
}
</style>
""", unsafe_allow_html=True)

# JS/Canvas Background Injection
# We provide a height/width here but the CSS above will override it to be full-screen
components.html("""<script>JS_CONTENT_PLACEHOLDER</script>""", height=0, width=0)

# Add Background Elements (Orbs, Glow)
st.markdown("""
<div class="bg-orb orb-1"></div>
<div class="bg-orb orb-2"></div>
<div class="bg-orb orb-3"></div>
<div class="mouse-glow"></div>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
col1, col2 = st.columns([1.2, 1], gap="large")

with col1:
    st.markdown("<div style='height: 50px'></div>", unsafe_allow_html=True)
    st.markdown("### Hello, I'm", unsafe_allow_html=True)
    st.markdown("<h1>Iqra Gulzar</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-description'>Bridging the gap between intelligent AI solutions and robust IT infrastructure. Currently an MSc Data Science & AI candidate at Middlesex University Dubai and a Golden Visa holder.</p>", unsafe_allow_html=True)
    
    # Scroll Button using HTML Anchor
    st.markdown('<a href="#get-in-touch" style="text-decoration: none;"><button style="background-color: #00d2ff; color: black; border: none; padding: 12px 30px; font-size: 1rem; font-weight: 600; border-radius: 8px; cursor: pointer; transition: all 0.3s ease; box-shadow: 0 4px 15px rgba(0, 210, 255, 0.3);">Get In Touch</button></a>', unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="display: flex; justify-content: center; align-items: center; height: 100%;">
        <div class="profile-blob">
            <img src="data:image/jpeg;base64,{PROFILE_IMAGE_B64}">
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- SECTIONS ---

# 1. Professional Summary
st.markdown("<h2 class='section-title'>Professional Summary</h2>", unsafe_allow_html=True)
st.markdown("<div class='glass-card' style='max-width: 800px; margin: 0 auto;'><p style='text-align: center; font-size: 1.1rem; line-height: 1.8; color: #e2e8f0;'>Motivated IT professional and Support Engineer with expertise in ELV system design, pre-sales engineering, cybersecurity, and digital infrastructure. Experienced in preparing technical documentation, coordinating with stakeholders, and troubleshooting Windows and Linux environments.<br><br>Currently pursuing an MSc in Data Science and Artificial Intelligence with a strong interest in data-driven solutions and emerging technologies. Recognized for adaptability, communication skills, and collaborative teamwork.</p></div>", unsafe_allow_html=True)

# 2. Professional Experience
st.markdown("<h2 class='section-title'>Professional Experience</h2>", unsafe_allow_html=True)

st.markdown("<div class='glass-card timeline-item'><div class='timeline-dot'></div><div class='timeline-content'><span class='timeline-date'>2023 - 2025</span><h3 class='timeline-role'>Support Engineer</h3><p class='timeline-company'>Syssense, Abu Dhabi, UAE</p><ul class='duty-list'><li>Designed and estimated ELV Extra Low Voltage systems including CCTV, Structured Cabling Systems, Access Control Systems, Background Music Systems, intercom systems, and automated gate barrier solutions.</li><li>Prepared layout drawings, Bills of Quantities, technical submittals, and cost estimations for tenders and pre-sales activities.</li><li>Coordinated with vendors, consultants, and clients to ensure compliance with project specifications and timely approvals.</li><li>Managed Annual Maintenance Contract documentation and service reporting.</li><li>Designed the company profile and developed the corporate website to enhance branding and digital presence.</li><li>Installed, configured, and troubleshot Windows systems and IT infrastructure to ensure operational efficiency.</li></ul></div></div><div class='glass-card timeline-item'><div class='timeline-dot'></div><div class='timeline-content'><span class='timeline-date'>May 2022 - October 2022</span><h3 class='timeline-role'>Cybersecurity Intern</h3><p class='timeline-company'>Jamia Co-operative Bank, Delhi, India</p><ul class='duty-list'><li>Identified potential system vulnerabilities and supported implementation of security controls.</li><li>Assisted in maintaining secure network operations and system integrity.</li><li>Contributed to strengthening digital infrastructure within a financial environment.</li></ul></div></div>", unsafe_allow_html=True)

# 3. Technical & Professional Skills
st.markdown("<h2 class='section-title'>Technical & Professional Skills</h2>", unsafe_allow_html=True)

# Row 1: AI, Data, Cloud
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>AI & Machine Learning</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>Supervised & Unsupervised Learning</span><span class='skill-tag'>Neural Networks & CNNs</span><span class='skill-tag'>Computer Vision (OpenCV, FER)</span><span class='skill-tag'>Image Processing</span><span class='skill-tag'>PyTorch</span><span class='skill-tag'>TensorFlow</span><span class='skill-tag'>Scikit-learn</span><span class='skill-tag'>NLP</span><span class='skill-tag'>RAG Systems</span><span class='skill-tag'>Predictive Modelling</span><span class='skill-tag'>Hyperparameter Tuning</span><span class='skill-tag'>Model Evaluation</span></div></div>", unsafe_allow_html=True)
with col2:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>Data Engineering & Analysis</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>Python (Pandas, NumPy)</span><span class='skill-tag'>SQL (PostgreSQL, BigQuery)</span><span class='skill-tag'>ETL Pipelines</span><span class='skill-tag'>Power BI</span><span class='skill-tag'>Tableau</span><span class='skill-tag'>Altair</span><span class='skill-tag'>Statistical Analysis</span><span class='skill-tag'>Data Visualization</span><span class='skill-tag'>Data Cleaning & Preprocessing</span><span class='skill-tag'>RStudio</span></div></div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>Cloud & Big Data</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>AWS (EC2, S3)</span><span class='skill-tag'>GCP (Dataproc)</span><span class='skill-tag'>Apache Spark</span><span class='skill-tag'>PySpark</span><span class='skill-tag'>Hadoop (HDFS)</span><span class='skill-tag'>Distributed Computing</span><span class='skill-tag'>Multi-Cloud Infrastructure</span><span class='skill-tag'>MLOps</span></div></div>", unsafe_allow_html=True)

# Row 2: Networking, Management, Programming
col4, col5, col6 = st.columns(3)
with col4:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>Networking & Systems</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>Ubuntu / Linux Admin</span><span class='skill-tag'>Windows Admin</span><span class='skill-tag'>SSH Tunneling</span><span class='skill-tag'>Cybersecurity</span><span class='skill-tag'>VPC & Network Config</span><span class='skill-tag'>Shell Scripting (Bash)</span><span class='skill-tag'>Server Management</span><span class='skill-tag'>Virtual Machines</span></div></div>", unsafe_allow_html=True)
with col5:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>Management & Compliance</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>Data Governance & Ethics</span><span class='skill-tag'>Information Systems Management</span><span class='skill-tag'>Cybersecurity Risk Assessment</span><span class='skill-tag'>Data Privacy & Compliance</span><span class='skill-tag'>Agile / Scrum Methodologies</span><span class='skill-tag'>System Analysis & Design</span><span class='skill-tag'>SDLC</span></div></div>", unsafe_allow_html=True)
with col6:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>Programming</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>Python</span><span class='skill-tag'>Java</span><span class='skill-tag'>R</span><span class='skill-tag'>SQL</span><span class='skill-tag'>Vercel (Deployment)</span></div></div>", unsafe_allow_html=True)

# Row 3: Engineering (Centered)
_, col7, _ = st.columns([1, 1.5, 1])
with col7:
    st.markdown("<div class='glass-card skill-card'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1rem;'>Engineering & Pre-sales</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem;'><span class='skill-tag'>ELV System Design</span><span class='skill-tag'>CCTV & Access Control</span><span class='skill-tag'>BOQ Preparation</span><span class='skill-tag'>Technical Submittals</span><span class='skill-tag'>Cost Estimations</span></div></div>", unsafe_allow_html=True)

# 4. Education & Certifications
st.markdown("<h2 class='section-title'>Education & Certifications</h2>", unsafe_allow_html=True)
ed_col1, ed_col2 = st.columns(2)

with ed_col1:
    st.markdown("<div class='glass-card education-card'><div style='display: flex; align-items: flex-start; gap: 1rem;'><div style='font-size: 2rem;'>🎓</div><div><h3 style='color: #00d2ff; margin: 0;'>MSc in Data Science and Artificial Intelligence</h3><p style='margin: 0.2rem 0;'>Middlesex University Dubai</p><p style='color: #94a3b8; font-size: 0.9rem;'>2025 - Present</p></div></div></div>", unsafe_allow_html=True)

with ed_col2:
    st.markdown("<div class='glass-card education-card'><div style='display: flex; align-items: flex-start; gap: 1rem;'><div style='font-size: 2rem;'>🏛️</div><div><h3 style='color: #00d2ff; margin: 0;'>Bachelor's in Information Systems & Management</h3><p style='margin: 0.2rem 0;'>MAHE Dubai</p><p style='color: #94a3b8; font-size: 0.9rem;'>2020 - 2023</p><div style='position: absolute; bottom: 1rem; right: 1.5rem; color: #00d2ff; font-weight: bold;'>GPA: 8.68/10</div></div></div></div>", unsafe_allow_html=True)

st.markdown("<div class='glass-card' style='margin-top: 1.5rem;'><h4 style='text-align: center; color: #00d2ff; margin-bottom: 1.5rem;'>🥇 Certifications</h4><div style='display: flex; flex-wrap: wrap; justify-content: center; gap: 0.8rem;'><span class='skill-tag cert-tag'>IT Essentials</span><span class='skill-tag cert-tag'>Cybersecurity Essentials</span><span class='skill-tag cert-tag'>Computer Networks</span><span class='skill-tag cert-tag'>IoT Connecting Things</span><span class='skill-tag cert-tag'>Routing and Switching</span><span class='skill-tag cert-tag'>Enterprise Networking Security</span><span class='skill-tag cert-tag'>Linux Administration System</span><span class='skill-tag cert-tag'>Database Management Essentials</span></div></div>", unsafe_allow_html=True)

# 5. Get In Touch
st.markdown("<div id='get-in-touch'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Get In Touch</h2>", unsafe_allow_html=True)

st.markdown("""
<div class='glass-card' style='background: rgba(10, 15, 25, 0.8); border: 1px solid rgba(0, 210, 255, 0.2);'>
    <div style='display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;'>
CONTACT_COLS_PLACEHOLDER
    </div>
WHATSAPP_PLACEHOLDER
FOOTER_PLACEHOLDER
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height: 100px'></div>", unsafe_allow_html=True)
'''

# Apply Replacements
APP_CONTENT = APP_TEMPLATE.replace("IMAGE_B64_PLACEHOLDER", PROFILE_IMAGE_B64)
APP_CONTENT = APP_CONTENT.replace("CSS_CONTENT_PLACEHOLDER", CSS_CONTENT)
APP_CONTENT = APP_CONTENT.replace("JS_CONTENT_PLACEHOLDER", JS_CONTENT)
APP_CONTENT = APP_CONTENT.replace("CONTACT_COLS_PLACEHOLDER", contact_cols_html)
APP_CONTENT = APP_CONTENT.replace("WHATSAPP_PLACEHOLDER", whatsapp_html)
APP_CONTENT = APP_CONTENT.replace("FOOTER_PLACEHOLDER", footer_html)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(APP_CONTENT)

print("Successfully reconstructed app.py")
