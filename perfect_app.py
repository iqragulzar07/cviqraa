
import sys

# Load the image
try:
    with open('b64_temp.txt', 'r') as f:
        PROFILE_IMAGE_B64 = f.read().strip()
except Exception as e:
    print(f"Error loading image: {e}")
    sys.exit(1)

# --- PERFECT TEMPLATE ---
# We use double curly braces {{ }} for everything that isn't a Python variable to escape them in the f-string
TEMPLATE = f'''import streamlit as st
import streamlit.components.v1 as components
import base64

# =============================================================================
# PORTFOLIO CONFIGURATION & DATA
# =============================================================================

# --- DATA: Personal Information ---
NAME = "Iqra Gulzar"
TAGLINE = "Golden Visa Holder | MSc Data Science & AI Candidate"
LOCATION = "Abu Dhabi, UAE"
EMAIL = "gulzariqra87@gmail.com"
PHONE = "+971 50 622 4979"
LINKEDIN_URL = "https://www.linkedin.com/in/iqra-gulzar-049a23209/"
WHATSAPP_URL = "https://wa.me/971506224979"

# --- DATA: Technical Skills ---
TECHNICAL_SKILLS = {{
    "Data Science & AI": ["Machine Learning", "Neural Networks", "NLP", "Computer Vision", "Predictive Analytics"],
    "Engineering & Cloud": ["Python", "SQL", "Azure", "Docker", "REST APIs"],
    "IT Infrastructure": ["Network Support", "Cybersecurity", "ITIL", "Infrastructure Management"]
}}

# --- DATA: Experience ---
EXPERIENCE = [
    {{
        "title": "IT Support Engineer",
        "company": "Golden Visa Program / Middle East Region",
        "period": "2023 - Present",
        "desc": "Providing robust IT infrastructure support and data management solutions."
    }},
    {{
        "title": "Data Analyst (Intern)",
        "company": "AI Solutions Corp",
        "period": "2022 - 2023",
        "desc": "Analyzed large datasets to drive business insights using Python and SQL."
    }}
]

# --- ASSETS: Embedded Image ---
PROFILE_IMAGE_B64 = "{PROFILE_IMAGE_B64}"

# =============================================================================
# STREAMLIT PAGE SETUP
# =============================================================================
st.set_page_config(
    page_title=f"{{NAME}} | Portfolio",
    page_icon="👩‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =============================================================================
# CUSTOM STYLING (CSS)
# =============================================================================
CSS_CODE = """
<style>
    /* Premium Design Tokens */
    :root {{{{
        --primary: #00d2ff;
        --secondary: #3a7bd5;
        --dark-bg: #0b0e14;
        --glass-bg: rgba(255, 255, 255, 0.05);
        --glass-border: rgba(255, 255, 255, 0.1);
        --text-main: #e0e0e0;
    }}}}

    /* Global Overrides */
    .main {{{{ background-color: var(--dark-bg); }}}}
    h1, h2, h3 {{{{ color: white !important; font-family: 'Outfit', sans-serif; }}}}
    p, span {{{{ color: var(--text-main); }}}}

    /* Layout Containers */
    .stApp {{{{ overflow: hidden; }}}}
    
    /* Background Canvas */
    #bg-canvas {{{{
        position: fixed;
        top: 0;
        left: 0;
        z-index: -1;
        width: 100vw;
        height: 100vh;
        background: radial-gradient(circle at center, #1a2a6c 0%, #0b0e14 100%);
    }}}}

    /* Glassmorphism Components */
    .glass-card {{{{
        background: var(--glass-bg);
        backdrop-filter: blur(10px);
        border: 1px solid var(--glass-border);
        border-radius: 20px;
        padding: 2rem;
        transition: transform 0.3s ease, border-color 0.3s ease;
        margin-bottom: 20px;
    }}}}
    .glass-card:hover {{{{
        transform: translateY(-5px);
        border-color: var(--primary);
    }}}}

    /* Hero Section Specifics */
    .profile-img {{{{
        width: 300px;
        height: 300px;
        border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%;
        border: 4px solid var(--primary);
        box-shadow: 0 0 30px rgba(0, 210, 255, 0.3);
        object-fit: cover;
        animation: blobMove 8s infinite alternate ease-in-out;
    }}}}
    @keyframes blobMove {{{{
        0% {{{{ border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%; }}}}
        100% {{{{ border-radius: 50% 50% 33% 67% / 55% 27% 73% 45%; }}}}
    }}}}

    /* Contact Row Styling */
    .contact-row {{{{
        display: flex;
        justify-content: space-between;
        gap: 20px;
        flex-wrap: wrap;
        margin-top: 2rem;
    }}}}
    .contact-item {{{{
        flex: 1;
        min-width: 200px;
        text-align: center;
        background: rgba(255,255,255,0.03);
        padding: 15px;
        border-radius: 12px;
        transition: all 0.3s;
        text-decoration: none !important;
    }}}}
    .contact-item:hover {{{{ background: rgba(0, 210, 255, 0.1); transform: scale(1.02); }}}}

    /* Skill Tags */
    .skill-tag {{{{
        display: inline-block;
        padding: 6px 14px;
        background: rgba(0, 210, 255, 0.15);
        border: 1px solid var(--primary);
        color: var(--primary);
        border-radius: 50px;
        margin: 4px;
        font-size: 0.85rem;
        font-weight: 500;
    }}}}
</style>
"""

# =============================================================================
# INTERACTIVE BACKGROUND (JS)
# =============================================================================
JS_CODE = """
<canvas id="bg-canvas"></canvas>
<script>
    const canvas = document.getElementById('bg-canvas');
    const ctx = canvas.getContext('2d');
    let particles = [];
    
    function resize() {{{{
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }}}}
    window.addEventListener('resize', resize);
    resize();

    class Particle {{{{
        constructor() {{{{
            this.x = Math.random() * canvas.width;
            this.y = Math.random() * canvas.height;
            this.vx = (Math.random() - 0.5) * 0.5;
            this.vy = (Math.random() - 0.5) * 0.5;
            this.size = Math.random() * 2;
        }}}}
        update() {{{{
            this.x += this.vx;
            this.y += this.vy;
            if (this.x < 0 || this.x > canvas.width) this.vx *= -1;
            if (this.y < 0 || this.y > canvas.height) this.vy *= -1;
        }}}}
        draw() {{{{
            ctx.fillStyle = 'rgba(0, 210, 255, 0.5)';
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
            ctx.fill();
        }}}}
    }}}}

    for (let i = 0; i < 100; i++) particles.push(new Particle());

    function animate() {{{{
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        particles.forEach(p => {{{{
            p.update();
            p.draw();
            particles.forEach(p2 => {{{{
                const dx = p.x - p2.x;
                const dy = p.y - p2.y;
                const dist = Math.sqrt(dx*dx + dy*dy);
                if (dist < 100) {{{{
                    ctx.strokeStyle = `rgba(0, 210, 255, ${{0.1 - dist/1000}})`;
                    ctx.lineWidth = 0.5;
                    ctx.beginPath();
                    ctx.moveTo(p.x, p.y);
                    ctx.lineTo(p2.x, p2.y);
                    ctx.stroke();
                }}}}
            }}}});
        }}}});
        requestAnimationFrame(animate);
    }}}}
    animate();
</script>
"""

# =============================================================================
# MAIN APPLICATION LAYOUT
# =============================================================================

# Inject Styling & Background
st.markdown(CSS_CODE, unsafe_allow_html=True)
components.html(JS_CODE, height=0, width=0)

# 1. HERO SECTION
col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown("<div style='height: 100px'></div>", unsafe_allow_html=True)
    st.markdown(f"<h1>Hello, I'm <br><span style='color: #00d2ff; font-size: 80px;'>{{NAME}}</span></h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='font-size: 24px; color: #aaa; margin-bottom: 30px;'>{{TAGLINE}}</p>", unsafe_allow_html=True)
    st.markdown(f"<p style='font-size: 18px; line-height: 1.6;'>Bridging the gap between intelligent AI solutions and robust IT infrastructure. Currently based in <b>{{LOCATION}}</b> and dedicated to high-performance data engineering.</p>", unsafe_allow_html=True)
    
    if st.button("🚀 Get In Touch", type="primary"):
        st.write("Redirecting...")

with col2:
    st.markdown(f'<img src="data:image/jpeg;base64,{{PROFILE_IMAGE_B64}}" class="profile-img">', unsafe_allow_html=True)

# 2. TECHNICAL SKILLS
st.markdown("<h2 style='text-align: center; margin: 60px 0;'>Technical & Professional Skills</h2>", unsafe_allow_html=True)
sc1, sc2, sc3 = st.columns(3)

cols = [sc1, sc2, sc3]
for i, (category, skills) in enumerate(TECHNICAL_SKILLS.items()):
    with cols[i % 3]:
        skills_html = "".join([f'<span class="skill-tag">{{s}}</span>' for s in skills])
        st.markdown(f"""
        <div class="glass-card">
            <h3 style="margin-top: 0; color: #00d2ff;">{{category}}</h3>
            <div style="margin-top: 15px;">{{skills_html}}</div>
        </div>
        """, unsafe_allow_html=True)

# 3. GET IN TOUCH (CONTACT SECTION)
st.markdown("<h2 style='text-align: center; margin: 60px 0;'>Get In Touch</h2>", unsafe_allow_html=True)

contact_html = f"""
<div class="contact-row">
    <div class="contact-item" style="cursor: default;">
        <div style="font-size: 24px;">✉️</div>
        <div style="font-weight: bold; margin: 5px 0;">Email</div>
        <div style="font-size: 14px; color: #aaa;">{{EMAIL}}</div>
    </div>
    <div class="contact-item" style="cursor: default;">
        <div style="font-size: 24px;">📞</div>
        <div style="font-weight: bold; margin: 5px 0;">Phone</div>
        <div style="font-size: 14px; color: #aaa;">{{PHONE}}</div>
    </div>
    <div class="contact-item">
        <div style="font-size: 24px;">📍</div>
        <div style="font-weight: bold; margin: 5px 0;">Location</div>
        <div style="font-size: 14px; color: #aaa;">{{LOCATION}}</div>
    </div>
    <a href="{{LINKEDIN_URL}}" target="_blank" class="contact-item">
        <div style="font-size: 24px;">🔗</div>
        <div style="font-weight: bold; margin: 5px 0;">LinkedIn</div>
        <div style="font-size: 14px; color: #aaa;">iqra-gulzar</div>
    </a>
    <a href="{{WHATSAPP_URL}}" target="_blank" class="contact-item">
        <div style="font-size: 24px;">💬</div>
        <div style="font-weight: bold; margin: 5px 0;">WhatsApp</div>
        <div style="font-size: 14px; color: #aaa;">Chat Now</div>
    </a>
</div>
"""
st.markdown(contact_html, unsafe_allow_html=True)

# Footer
st.markdown("<div style='height: 100px'></div>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; color: #555;'>© 2024 {{NAME}} | Handcrafted with Python & ❤️</p>", unsafe_allow_html=True)
'''

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(TEMPLATE)
