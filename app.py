
import streamlit as st
import streamlit_option_menu

# Page configuration
st.set_page_config(
    page_title="Orin Bhandari | AI & ML Developer",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Cybersecurity theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');

.stApp {
    background: #080B12;
    color: #F4F7FF;
    font-family: 'Inter', sans-serif;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
}

.hero {
    background: linear-gradient(135deg, #111827, #080B12 65%);
    border: 1px solid #25344F;
    border-radius: 22px;
    padding: 55px 40px;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    right: -80px;
    top: -80px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(40,110,255,.18), transparent 70%);
}

.status {
    color: #FF4058;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: 700;
}

.hero h1 {
    font-size: clamp(35px, 6vw, 65px);
    margin: 18px 0 10px;
    color: white;
}

.hero h2 {
    font-size: clamp(17px, 3vw, 25px);
    color: #438BFF;
}

.hero p {
    color: #AAB6CA;
    line-height: 1.9;
    max-width: 700px;
}

.accent {
    color: #FF4058;
}

.section-title {
    color: #438BFF;
    letter-spacing: 2px;
    font-size: 24px;
    margin-top: 45px;
}

.skill {
    background: #111A2B;
    border: 1px solid #25344F;
    border-radius: 10px;
    padding: 17px;
    margin: 6px 0;
    color: #DCE6F8;
    transition: 0.3s;
}

.skill:hover {
    border-color: #FF4058;
    transform: translateY(-3px);
}

.project {
    background: linear-gradient(145deg, #151D2D, #0C111D);
    border: 1px solid #26344D;
    border-radius: 15px;
    padding: 23px;
    min-height: 180px;
    transition: 0.3s;
}

.project:hover {
    border-color: #438BFF;
    transform: translateY(-4px);
}

.project h3 {
    color: #FF4058;
    font-size: 17px;
}

.project p {
    color: #AAB6CA;
    line-height: 1.7;
}

.line {
    border: 0;
    border-top: 1px solid #25344F;
    margin: 30px 0;
}

div.stButton > button {
    background: linear-gradient(90deg, #D92845, #438BFF);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 700;
    padding: 12px 24px;
}

div.stButton > button:hover {
    border: 1px solid white;
    color: white;
}

.terminal {
    background: #05080D;
    border: 1px solid #26344D;
    border-radius: 12px;
    padding: 22px;
    color: #438BFF;
    font-family: monospace;
    line-height: 2;
}

.footer {
    text-align: center;
    color: #78869E;
    font-size: 12px;
    padding: 35px;
}
</style>
""", unsafe_allow_html=True)

# Navigation
selected = streamlit_option_menu.option_menu(
    menu_title=None,
    options=["Home", "About", "Skills", "Projects", "Experience", "Contact"],
    icons=["house", "person", "cpu", "code-slash", "briefcase", "envelope"],
    orientation="horizontal",
    styles={
        "container": {
            "padding": "5px",
            "background-color": "#111827",
            "border-radius": "12px"
        },
        "icon": {"color": "#438BFF"},
        "nav-link": {
            "color": "#C5D0E3",
            "font-size": "13px",
            "text-align": "center",
            "margin": "3px"
        },
        "nav-link-selected": {
            "background-color": "#321722",
            "color": "#FF4058"
        }
    }
)

# HOME
if selected == "Home":
    st.markdown("""
    <div class="hero">
        <div class="status">● SYSTEM ONLINE / PORTFOLIO ACTIVE</div>
        <h1>ORIN <span class="accent">BHANDARI</span></h1>
        <h2>AI & MACHINE LEARNING DEVELOPER</h2>
        <p>
        Building intelligent applications through Artificial Intelligence,
        Machine Learning and Python. Passionate about turning ideas into
        practical technology solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">SYSTEM OVERVIEW</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("EDUCATION", "B.Tech", "AI & ML")
    c2.metric("TECH STACK", "Python", "Machine Learning")
    c3.metric("PROFILE", "Developer", "Student")

    st.markdown('<hr class="line">', unsafe_allow_html=True)

    st.markdown("""
    <div class="terminal">
    <span style="color:#FF4058">root@orin:~$</span> whoami<br>
    AI & Machine Learning Developer<br>
    <span style="color:#FF4058">root@orin:~$</span> cat mission.txt<br>
    Building intelligent systems and practical AI applications.<br>
    <span style="color:#FF4058">root@orin:~$</span> status<br>
    Available for learning, collaboration and opportunities.<br>
    <span style="color:#438BFF">[ PROCESS COMPLETED ]</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">CORE SPECIALIZATIONS</div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)
    a.markdown('<div class="skill">01 / Artificial Intelligence</div>',
               unsafe_allow_html=True)
    b.markdown('<div class="skill">02 / Machine Learning</div>',
               unsafe_allow_html=True)
    c.markdown('<div class="skill">03 / Data Analytics</div>',
               unsafe_allow_html=True)

# ABOUT
elif selected == "About":
    st.markdown('<div class="section-title">ABOUT ME // PROFILE</div>',
                unsafe_allow_html=True)
    st.title("Who Am I?")
    st.write("""
    I am a Computer Science and Engineering student specializing in
    Artificial Intelligence and Machine Learning.

    I enjoy developing practical applications using Python, Machine
    Learning algorithms and modern AI technologies.

    My interests include intelligent automation, predictive modelling,
    data analysis and building software solutions.
    """)

    st.subheader("Education")
    st.markdown("""
    **B.Tech — Computer Science & Engineering (AI & ML)**

    Sri Venkateswara College of Engineering & Technology

    2023 – 2027 (Expected)
    """)

    st.subheader("Languages")
    st.write("English | Hindi | Nepali | Maithili | Bhojpuri | German")

# SKILLS
elif selected == "Skills":
    st.markdown('<div class="section-title">TECHNICAL ARSENAL</div>',
                unsafe_allow_html=True)

    skill_groups = {
        "Programming": ["Python", "SQL", "HTML", "CSS"],
        "Machine Learning": [
            "Scikit-learn", "Logistic Regression", "SVM",
            "Random Forest", "Model Evaluation", "Feature Engineering"
        ],
        "Data Analytics": ["Pandas", "NumPy", "Excel", "EDA"],
        "Tools & Platforms": [
            "Git", "GitHub", "VS Code", "Streamlit", "MLflow"
        ],
        "AI Technologies": [
            "Gemini API", "ChatGPT API", "Prompt Engineering"
        ]
    }

    for group, skills in skill_groups.items():
        st.subheader(group)
        cols = st.columns(3)
        for i, skill in enumerate(skills):
            with cols[i % 3]:
                st.markdown(
                    f'<div class="skill">{skill}</div>',
                    unsafe_allow_html=True
                )

# PROJECTS
elif selected == "Projects":
    st.markdown('<div class="section-title">PROJECT ARCHIVE</div>',
                unsafe_allow_html=True)
    st.write("Selected development projects and technical work.")

    projects = [
        (
            "AI-Based Smart Inventory System",
            "Random Forest demand prediction, inventory monitoring, "
            "restocking suggestions and Streamlit dashboard.",
            "Python | Scikit-learn | Streamlit | Plotly",
            "https://github.com/sandesh0898/AI-Based-Smart-Inventory-System"
        ),
        (
            "Breast Cancer Prediction",
            "Machine learning classification using Support Vector "
            "Machine and model evaluation.",
            "Python | SVM | Pandas | Scikit-learn",
            "https://github.com/sandesh0898/Breast-Cancer-Prediction-SVM"
        ),
        (
            "ORION AI Voice Assistant",
            "Voice-based assistant integrating AI APIs for "
            "conversational interaction.",
            "Python | Gemini API | ChatGPT API",
            "https://github.com/sandesh0898"
        )
    ]

    for name, description, tech, link in projects:
        st.markdown(f"""
        <div class="project">
            <h3>{name}</h3>
            <p>{description}</p>
            <p><span style="color:#438BFF">{tech}</span></p>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("VIEW PROJECT ON GITHUB", link)
        st.write("")

# EXPERIENCE
elif selected == "Experience":
    st.markdown('<div class="section-title">EXPERIENCE & ACHIEVEMENTS</div>',
                unsafe_allow_html=True)

    st.subheader("AI-Powered Voice-Over Internship")
    st.write("Pravisht Digital | July 2026 | 2 Months")
    st.write("""
    Worked on an AI-powered voice-over project and gained practical
    experience with AI application workflows.
    """)

    st.subheader("Technical Activities")
    st.markdown("""
    - Dynamic Hackathon 2025 — Participant / Finalist project.
    - National Paper Presentation — Techno Rendezvous.
    - IBM SkillsBuild — AI & ML.
    - L&T — Design Thinking.
    - Wiser Amravati — Quantum Computing Workshop.
    - Python course completion.
    """)

# CONTACT
elif selected == "Contact":
    st.markdown('<div class="section-title">ESTABLISH CONNECTION</div>',
                unsafe_allow_html=True)

    st.title("Let's Connect")
    st.write("Interested in AI, Machine Learning, software projects and collaboration.")

    st.link_button(
        "GITHUB PROFILE",
        "https://github.com/sandesh0898"
    )

    st.link_button(
        "PORTFOLIO / LINKEDIN",
        "https://www.linkedin.com/"
    )

    st.info("Add your professional email and exact LinkedIn profile URL here.")

# Footer
st.markdown("""
<div class="footer">
ORIN BHANDARI // AI & MACHINE LEARNING DEVELOPER<br>
DESIGNED WITH PYTHON + STREAMLIT<br>
© 2026 ALL RIGHTS RESERVED
</div>
""", unsafe_allow_html=True)
