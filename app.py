import streamlit as st
import re
import time

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Darsh Sheejith | Portfolio",
    page_icon="⚡",
    layout="wide",
)

# ── GLOBAL CSS — dark hacker aesthetic ───────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600;700&display=swap');

/* Base */
html, body, [class*="css"] {
    background-color: #0a0e14 !important;
    color: #c5d0e0 !important;
    font-family: 'Rajdhani', sans-serif !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0d1117 !important;
    border-right: 1px solid #00ffe533 !important;
}
[data-testid="stSidebar"] * { color: #c5d0e0 !important; }

/* Tabs */
[data-testid="stTabs"] button {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 13px !important;
    color: #5a7a8a !important;
    border-bottom: 2px solid transparent !important;
    letter-spacing: 0.08em;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: #00ffe5 !important;
    border-bottom: 2px solid #00ffe5 !important;
}

/* Headings */
h1, h2, h3 { font-family: 'Rajdhani', sans-serif !important; }

/* Divider */
hr { border-color: #00ffe522 !important; }

/* Progress bars */
[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #00ffe5, #0080ff) !important;
}

/* Buttons */
.stButton > button {
    background: transparent !important;
    border: 1px solid #00ffe5 !important;
    color: #00ffe5 !important;
    font-family: 'Share Tech Mono', monospace !important;
    border-radius: 2px !important;
    letter-spacing: 0.06em;
}
.stButton > button:hover {
    background: #00ffe511 !important;
}

/* Expander */
[data-testid="stExpander"] {
    border: 1px solid #00ffe522 !important;
    background: #0d1117 !important;
    border-radius: 4px !important;
}

/* Containers */
[data-testid="stVerticalBlock"] [data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #00ffe533 !important;
    border-radius: 4px !important;
    background: #0d1117 !important;
}

/* Inputs */
input, textarea, select {
    background: #0d1117 !important;
    border: 1px solid #00ffe533 !important;
    color: #c5d0e0 !important;
    border-radius: 2px !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* Number input / select */
[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input {
    background: #0d1117 !important;
    color: #c5d0e0 !important;
}

/* Metric */
[data-testid="stMetric"] {
    background: #0d1117;
    border: 1px solid #00ffe533;
    padding: 12px;
    border-radius: 4px;
}
[data-testid="stMetricValue"] { color: #00ffe5 !important; }

/* Alerts */
[data-testid="stAlert"] { border-radius: 2px !important; }

/* Selectbox */
[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background: #0d1117 !important;
    border-color: #00ffe533 !important;
}

/* Form submit button */
[data-testid="stFormSubmitButton"] button {
    background: #00ffe511 !important;
    border: 1px solid #00ffe5 !important;
    color: #00ffe5 !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0e14; }
::-webkit-scrollbar-thumb { background: #00ffe533; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── TYPING ANIMATION ─────────────────────────────────────────────────────────
title_text = "Darsh Sheejith"
placeholder = st.empty()
for i in range(len(title_text) + 1):
    placeholder.markdown(
        f"""<h1 style='font-family:"Rajdhani",sans-serif; font-size:42px; font-weight:700;
        color:#00ffe5; letter-spacing:0.04em; margin-bottom:0;'>{title_text[:i]}</h1>""",
        unsafe_allow_html=True,
    )
    time.sleep(0.06)

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 10px 0 4px;'>
        <div style='width:90px; height:90px; border-radius:50%; border:2px solid #00ffe5;
        background:#0d1117; display:inline-flex; align-items:center; justify-content:center;
        font-family:"Share Tech Mono",monospace; font-size:28px; color:#00ffe5;'>DS</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style='text-align:center; font-family:"Rajdhani",sans-serif; font-size:20px;
    font-weight:700; color:#00ffe5; margin:8px 0 2px;'>Darsh Sheejith</p>
    <p style='text-align:center; font-family:"Share Tech Mono",monospace; font-size:12px;
    color:#5a7a8a; margin:0;'>// co-founder & cdo @ aether</p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px; color:#00ffe5;
    letter-spacing:0.08em;'>[ ROLES ]</p>
    """, unsafe_allow_html=True)
    for role in ["⚡ Python Developer", "🤖 AI/ML Enthusiast", "🌱 NGO Co-Founder", "🎙️ MUN Delegate", "📚 Student"]:
        st.write(role)

    st.divider()

    st.markdown("""
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px; color:#00ffe5;
    letter-spacing:0.08em;'>[ CONTACT ]</p>
    """, unsafe_allow_html=True)
    st.write("📧 darshsheejith095@gmail.com")
    st.write("📍 Hyderabad, Telangana")

    st.divider()

    st.markdown("""
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px; color:#00ffe5;
    letter-spacing:0.08em;'>[ LANGUAGES ]</p>
    """, unsafe_allow_html=True)
    st.markdown("- English\n- Hindi\n- Malayalam\n- Telugu (basic)")

    st.divider()

    st.markdown("""
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px; color:#00ffe5;
    letter-spacing:0.08em;'>[ CONNECT ]</p>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-0d1117?style=for-the-badge&logo=github&logoColor=00ffe5)](https://github.com)")
    with col2:
        st.markdown("[![LinkedIn](https://img.shields.io/badge/LinkedIn-0d1117?style=for-the-badge&logo=linkedin&logoColor=00ffe5)](https://linkedin.com)")

# ── TABS ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["HOME", "EDUCATION", "PROJECTS", "AETHER", "SKILLS", "CONTACT"])

# ════════════════════════════════════════════════════════════════════════
# TAB 1 — HOME
# ════════════════════════════════════════════════════════════════════════
with tab1:
    c1, c2 = st.columns([2, 1])
    with c1:
        st.markdown("""
        <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
        font-size:14px; letter-spacing:0.1em;'>// ABOUT_ME</h2>
        """, unsafe_allow_html=True)
        st.write(
            "I'm Darsh Sheejith — a student, builder, and co-founder driven by curiosity. "
            "I'm passionate about AI, machine learning, and using technology to create meaningful impact. "
            "As Co-Founder and CDO of Aether, an NGO I built with friends, I've learned that the best "
            "code solves real problems for real people. I've participated in workshops at BITS Pilani Hyderabad, "
            "competed in AI/ML hackathons, and taken part in MUN conferences out of genuine interest in global affairs — "
            "all while building projects that push my skills further every day."
        )
        st.divider()

        st.markdown("""
        <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
        font-size:14px; letter-spacing:0.1em;'>// CAREER_GOALS</h2>
        """, unsafe_allow_html=True)
        goals = [
            "Build impactful products at the intersection of AI and real-world problems",
            "Grow Aether into a nationally recognised NGO",
            "Master machine learning and deep learning",
            "Pursue undergraduate studies abroad in computer science or related fields",
        ]
        for g in goals:
            st.write(f"▸ {g}")
        st.divider()

        st.markdown("""
        <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
        font-size:14px; letter-spacing:0.1em;'>// PHILOSOPHY</h2>
        """, unsafe_allow_html=True)
        st.markdown("""
        <blockquote style='border-left: 3px solid #00ffe5; padding-left:14px;
        font-family:"Share Tech Mono",monospace; font-size:13px; color:#8ab0c0;
        margin: 8px 0;'>
        "When you're backed against the wall, break the wall down." — Harvey Specter
        </blockquote>
        """, unsafe_allow_html=True)

    with c2:
        st.image("darshsheejith.jpeg", use_container_width=True)
        st.markdown("""
        <div style='border: 1px solid #00ffe533; border-radius:4px; padding:20px;
        background:#0d1117; text-align:center; margin-top:16px;'>
            <p style='font-family:"Share Tech Mono",monospace; font-size:11px;
            color:#00ffe5; letter-spacing:0.1em; margin-bottom:16px;'>[ QUICK STATS ]</p>
            <p style='font-size:28px; font-weight:700; color:#00ffe5; margin:0;'>3</p>
            <p style='font-size:12px; color:#5a7a8a; margin:0 0 12px;'>Certificates</p>
            <hr style='border-color:#00ffe522;'/>
            <p style='font-size:28px; font-weight:700; color:#00ffe5; margin:0;'>1</p>
            <p style='font-size:12px; color:#5a7a8a; margin:0 0 12px;'>Hackathon Win</p>
            <hr style='border-color:#00ffe522;'/>
            <p style='font-size:28px; font-weight:700; color:#00ffe5; margin:0;'>2</p>
            <p style='font-size:12px; color:#5a7a8a; margin:0 0 12px;'>MUNs</p>
            <hr style='border-color:#00ffe522;'/>
            <p style='font-size:28px; font-weight:700; color:#00ffe5; margin:0;'>1</p>
            <p style='font-size:12px; color:#5a7a8a; margin:0 0 12px;'>NGO Founded</p>
        </div>
        """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 2 — EDUCATION
# ════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("""
    <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
    font-size:14px; letter-spacing:0.1em;'>// ACADEMIC_HISTORY</h2>
    """, unsafe_allow_html=True)

    edu_items = [
        {
            "icon": "🎓",
            "title": "12th Grade (Current)",
            "school": "Resonance Junior College, Hyderabad",
            "points": [
                "Pursuing 12th grade with a focus on Mathematics, Physics and Chemistry (MPC)",
                "Balancing rigorous academics with personal projects in Python and AI/ML",
                "Preparing for competitive entrance examinations including JEE",
                "Exploring international undergraduate opportunities while continuously building technical skills",
                "Developed strong foundations in problem-solving, time management and self-driven learning",
            ]
        },
    ]

    for item in edu_items:
        with st.container(border=True):
            st.subheader(f"{item['icon']} {item['title']} — {item['school']}")
            for pt in item["points"]:
                st.write(f"▸ {pt}")

    st.divider()

    st.markdown("""
    <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
    font-size:14px; letter-spacing:0.1em; margin-bottom:16px;'>// CERTIFICATES & ACHIEVEMENTS</h2>
    """, unsafe_allow_html=True)

    certs = [
        ("🏛️", "BITS Pilani Hyderabad", "Certificate of Participation — Artificial Intelligence & Machine Learning Workshop"),
        ("🏛️", "BITS Pilani Hyderabad", "Certificate of Participation — AI/ML (Advanced Track)"),
        ("🐍", "Python Training Program", "Certificate of Completion — Python Programming"),
        ("⚔️", "AI/ML Hackathon", "Hackathon Certificate — Competed & placed in AI/ML challenge"),
        ("🌍", "Aether NGO", "Co-Founder & Chief Development Officer"),
        ("🎙️", "Model United Nations", "MUN Delegate — 2 conferences"),
    ]

    col1, col2 = st.columns(2)
    for i, (icon, org, desc) in enumerate(certs):
        with (col1 if i % 2 == 0 else col2):
            with st.container(border=True):
                st.markdown(f"""
                <p style='font-size:22px; margin:0;'>{icon}</p>
                <p style='font-family:"Share Tech Mono",monospace; font-size:11px;
                color:#00ffe5; margin:4px 0 2px; letter-spacing:0.06em;'>{org}</p>
                <p style='font-size:14px; color:#c5d0e0; margin:0;'>{desc}</p>
                """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 3 — PROJECTS
# ════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("""
    <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
    font-size:14px; letter-spacing:0.1em;'>// WHAT_I_BUILT</h2>
    """, unsafe_allow_html=True)

    # ── PROJECT 1: BMI CALCULATOR ────────────────────────────────────────
    st.subheader("01 // BMI Calculator ⚖️")
    with st.expander("▸ Launch App"):
        st.markdown("""
        <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
        color:#00ffe5;'>// body_mass_index.py</p>
        """, unsafe_allow_html=True)

        bmi_col1, bmi_col2 = st.columns(2)
        with bmi_col1:
            weight = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, step=0.5, key="bmi_w")
        with bmi_col2:
            height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, step=0.5, key="bmi_h")

        if st.button("Calculate BMI", key="bmi_btn"):
            h_m = height / 100
            bmi = weight / (h_m ** 2)
            st.metric("Your BMI", f"{bmi:.1f}")
            if bmi < 18.5:
                st.warning(f"⚠️ Underweight — BMI {bmi:.1f}")
            elif bmi < 25:
                st.success(f"✅ Normal Weight — BMI {bmi:.1f}")
            elif bmi < 30:
                st.warning(f"⚠️ Overweight — BMI {bmi:.1f}")
            else:
                st.error(f"🔴 Obese — BMI {bmi:.1f}")

    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            st.caption("STATUS")
            st.write("✅ Completed")
        with c2:
            st.caption("DIFFICULTY")
            st.write("⭐⭐☆☆☆")
        with c3:
            st.caption("STACK")
            st.write("Python · Streamlit")
    st.write("A health utility that calculates Body Mass Index from height and weight, instantly classifying the result into standard health categories.")
    st.divider()

    # ── PROJECT 2: QUIZ APP ───────────────────────────────────────────────
    st.subheader("02 // Python Quiz App 🧠")
    with st.expander("▸ Launch App"):
        st.markdown("""
        <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
        color:#00ffe5;'>// quiz_app.py</p>
        """, unsafe_allow_html=True)

        questions = [
            {
                "q": "Which keyword is used to define a function in Python?",
                "opts": ["func", "def", "define", "function"],
                "ans": "def"
            },
            {
                "q": "What is the output of: print(type([]))?",
                "opts": ["<class 'list'>", "<class 'array'>", "<class 'tuple'>", "<class 'dict'>"],
                "ans": "<class 'list'>"
            },
            {
                "q": "Which method adds an element to the end of a list?",
                "opts": ["add()", "insert()", "append()", "push()"],
                "ans": "append()"
            },
            {
                "q": "What does 'len()' return?",
                "opts": ["Last element", "First element", "Length of object", "Type of object"],
                "ans": "Length of object"
            },
            {
                "q": "Which symbol is used for single-line comments in Python?",
                "opts": ["//", "#", "/*", "--"],
                "ans": "#"
            },
        ]

        if "quiz_score" not in st.session_state:
            st.session_state.quiz_score = 0
        if "quiz_submitted" not in st.session_state:
            st.session_state.quiz_submitted = False
        if "quiz_answers" not in st.session_state:
            st.session_state.quiz_answers = {}

        if not st.session_state.quiz_submitted:
            for idx, item in enumerate(questions):
                st.write(f"**Q{idx+1}. {item['q']}**")
                choice = st.radio("", item["opts"], key=f"q{idx}", index=None, label_visibility="collapsed")
                st.session_state.quiz_answers[idx] = choice

            if st.button("Submit Quiz", key="quiz_submit"):
                score = sum(
                    1 for i, item in enumerate(questions)
                    if st.session_state.quiz_answers.get(i) == item["ans"]
                )
                st.session_state.quiz_score = score
                st.session_state.quiz_submitted = True
                st.rerun()
        else:
            score = st.session_state.quiz_score
            total = len(questions)
            st.metric("Your Score", f"{score} / {total}")
            if score == total:
                st.success("🔥 Perfect score! You're a Python pro.")
            elif score >= 3:
                st.info(f"👍 Good job! {total - score} to go.")
            else:
                st.warning("📖 Keep practising — you've got this!")

            for idx, item in enumerate(questions):
                user_ans = st.session_state.quiz_answers.get(idx)
                if user_ans == item["ans"]:
                    st.write(f"✅ Q{idx+1}: {item['q']}")
                else:
                    st.write(f"❌ Q{idx+1}: {item['q']}  |  Your answer: `{user_ans}`  |  Correct: `{item['ans']}`")

            if st.button("Retake Quiz", key="retake"):
                st.session_state.quiz_submitted = False
                st.session_state.quiz_answers = {}
                st.rerun()

    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            st.caption("STATUS")
            st.write("✅ Completed")
        with c2:
            st.caption("DIFFICULTY")
            st.write("⭐⭐⭐☆☆")
        with c3:
            st.caption("STACK")
            st.write("Python · Streamlit")
    st.write("An interactive 5-question Python quiz with instant scoring, answer review, and retake functionality. Tests core Python concepts.")
    st.divider()

    # ── PROJECT 3: TO-DO LIST ────────────────────────────────────────────
    st.subheader("03 // To-Do List App ✅")
    with st.expander("▸ Launch App"):
        st.markdown("""
        <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
        color:#00ffe5;'>// todo_app.py</p>
        """, unsafe_allow_html=True)

        if "todos" not in st.session_state:
            st.session_state.todos = []

        todo_col1, todo_col2 = st.columns([4, 1])
        with todo_col1:
            new_task = st.text_input("New task", placeholder="e.g. Study for physics exam", key="todo_input", label_visibility="collapsed")
        with todo_col2:
            if st.button("+ Add", key="todo_add"):
                if new_task.strip():
                    st.session_state.todos.append({"task": new_task.strip(), "done": False})
                    st.rerun()

        if st.session_state.todos:
            st.write("")
            completed = sum(1 for t in st.session_state.todos if t["done"])
            total_tasks = len(st.session_state.todos)
            st.progress(completed / total_tasks, text=f"{completed}/{total_tasks} completed")
            st.write("")

            for i, todo in enumerate(st.session_state.todos):
                t_col1, t_col2, t_col3 = st.columns([0.5, 5, 1])
                with t_col1:
                    checked = st.checkbox("", value=todo["done"], key=f"check_{i}", label_visibility="collapsed")
                    if checked != todo["done"]:
                        st.session_state.todos[i]["done"] = checked
                        st.rerun()
                with t_col2:
                    if todo["done"]:
                        st.markdown(f"~~{todo['task']}~~")
                    else:
                        st.write(todo["task"])
                with t_col3:
                    if st.button("🗑", key=f"del_{i}"):
                        st.session_state.todos.pop(i)
                        st.rerun()

            if st.button("Clear Completed", key="clear_done"):
                st.session_state.todos = [t for t in st.session_state.todos if not t["done"]]
                st.rerun()
        else:
            st.info("No tasks yet. Add one above!")

    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            st.caption("STATUS")
            st.write("✅ Completed")
        with c2:
            st.caption("DIFFICULTY")
            st.write("⭐⭐⭐☆☆")
        with c3:
            st.caption("STACK")
            st.write("Python · Streamlit")
    st.write("A dynamic task manager with add, complete, and delete functionality, plus a real-time progress bar. Uses Streamlit session state for persistence.")

# ════════════════════════════════════════════════════════════════════════
# TAB 4 — AETHER
# ════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("""
    <div style='text-align:center; padding: 40px 0 20px;'>
        <p style='font-family:"Share Tech Mono",monospace; font-size:11px;
        color:#5a7a8a; letter-spacing:0.2em; margin:0;'>// ORGANISATION</p>
        <h1 style='font-family:"Rajdhani",sans-serif; font-size:64px; font-weight:700;
        color:#00ffe5; margin:8px 0 4px; letter-spacing:0.06em;'>AETHER</h1>
        <p style='font-family:"Share Tech Mono",monospace; font-size:13px;
        color:#8ab0c0; margin:0;'>Youth · Growth · Community · Hyderabad</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    a1, a2 = st.columns([3, 2])
    with a1:
        st.markdown("""
        <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
        font-size:14px; letter-spacing:0.1em;'>// WHAT_IS_AETHER</h2>
        """, unsafe_allow_html=True)
        st.write(
            "Aether is a Hyderabad-based youth organisation created to help teenagers connect with "
            "like-minded peers, explore opportunities, and grow beyond academics. Through events, "
            "collaborations, and skill-building experiences, Aether encourages teenagers to develop "
            "confidence, leadership, and strong professional profiles early — helping them prepare "
            "for future careers, college opportunities, and meaningful personal growth."
        )

        st.divider()

        st.markdown("""
        <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
        font-size:14px; letter-spacing:0.1em;'>// MY_ROLE — CHIEF DEVELOPMENT OFFICER</h2>
        """, unsafe_allow_html=True)
        st.write(
            "As Co-Founder and Chief Development Officer of Aether, I focus on the organisation's "
            "growth, strategy, and collaborations. My role involves turning ideas into impactful "
            "initiatives, building opportunities for teenagers, and helping create experiences that "
            "encourage learning, networking, creativity, and personal development — while shaping "
            "Aether's long-term vision and presence."
        )

        st.divider()

        st.markdown("""
        <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
        font-size:14px; letter-spacing:0.1em;'>// WHAT'S_NEXT</h2>
        """, unsafe_allow_html=True)
        upcoming = [
            "🎯 Planning 3–4 flagship events before end of 2026",
            "👥 Actively onboarding new team members — applications already rolling in",
            "🤝 Building collaborations and partnerships across Hyderabad",
            "📢 Establishing Aether's digital presence and community",
        ]
        for item in upcoming:
            st.write(item)

    with a2:
        with st.container(border=True):
            st.markdown("""
            <p style='font-family:"Share Tech Mono",monospace; font-size:11px;
            color:#00ffe5; letter-spacing:0.1em; margin-bottom:16px;'>[ ORGANISATION STATS ]</p>
            """, unsafe_allow_html=True)

            stats = [
                ("🌍", "Based In", "Hyderabad, Telangana"),
                ("👥", "Founding Team", "4 Members"),
                ("📋", "Applications", "Open & Incoming"),
                ("📅", "Founded", "2025 / 2026"),
                ("🚀", "Events Planned", "3–4 before 2026 ends"),
                ("⚡", "Status", "Growing"),
            ]
            for icon, label, value in stats:
                st.markdown(f"""
                <div style='display:flex; justify-content:space-between; align-items:center;
                padding: 8px 0; border-bottom: 1px solid #00ffe511;'>
                    <span style='font-family:"Share Tech Mono",monospace; font-size:12px;
                    color:#5a7a8a;'>{icon} {label}</span>
                    <span style='font-family:"Rajdhani",sans-serif; font-size:14px;
                    font-weight:600; color:#c5d0e0;'>{value}</span>
                </div>
                """, unsafe_allow_html=True)

        st.write("")
        with st.container(border=True):
            st.markdown("""
            <p style='font-family:"Share Tech Mono",monospace; font-size:11px;
            color:#00ffe5; letter-spacing:0.1em; margin-bottom:12px;'>[ MISSION ]</p>
            <blockquote style='border-left: 3px solid #00ffe5; padding-left:14px;
            font-family:"Share Tech Mono",monospace; font-size:12px; color:#8ab0c0; margin:0;'>
            "Empowering teenagers to grow beyond academics — building confidence, community,
            and careers, one experience at a time."
            </blockquote>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 5 — SKILLS
# ════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("""
    <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
    font-size:14px; letter-spacing:0.1em;'>// SKILL_SET</h2>
    """, unsafe_allow_html=True)

    # ── TAG CLOUD — TECHNICAL ────────────────────────────────────────────
    st.markdown("""
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
    color:#5a7a8a; letter-spacing:0.08em; margin-top:8px;'>TECHNICAL</p>
    """, unsafe_allow_html=True)

    tech_tags = [
        ("Python", "core", "🐍"),
        ("Streamlit", "core", "⚡"),
        ("AI / ML", "learning", "🤖"),
        ("Data Analysis", "learning", "📊"),
        ("HTML", "familiar", "🌐"),
        ("Git", "familiar", "🔧"),
        ("Problem Solving", "core", "🧩"),
        ("Automation", "learning", "⚙️"),
    ]

    soft_tags = [
        ("Leadership", "🎯"),
        ("Communication", "💬"),
        ("Public Speaking", "🎙️"),
        ("Team Collaboration", "🤝"),
        ("Strategic Thinking", "🧠"),
        ("Event Planning", "📋"),
        ("Creative Thinking", "💡"),
        ("Adaptability", "🌊"),
    ]

    level_colors = {
        "core":     ("border:1px solid #00ffe5; color:#00ffe5; background:#00ffe511;"),
        "learning": ("border:1px solid #0080ff; color:#0080ff; background:#0080ff11;"),
        "familiar": ("border:1px solid #5a7a8a; color:#8ab0c0; background:#ffffff08;"),
    }

    tech_html = ""
    for name, level, emoji in tech_tags:
        style = level_colors[level]
        tech_html += f"""
        <span style='display:inline-block; {style} border-radius:3px;
        padding:6px 14px; margin:5px; font-family:"Share Tech Mono",monospace;
        font-size:12px; letter-spacing:0.05em;'>{emoji} {name}</span>"""

    st.markdown(f"<div style='margin-bottom:8px;'>{tech_html}</div>", unsafe_allow_html=True)

    st.markdown("""
    <div style='display:flex; gap:20px; margin:8px 0 16px; flex-wrap:wrap;'>
        <span style='font-family:"Share Tech Mono",monospace; font-size:11px; color:#00ffe5;'>■ Core</span>
        <span style='font-family:"Share Tech Mono",monospace; font-size:11px; color:#0080ff;'>■ Learning</span>
        <span style='font-family:"Share Tech Mono",monospace; font-size:11px; color:#5a7a8a;'>■ Familiar</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ── TAG CLOUD — SOFT SKILLS ──────────────────────────────────────────
    st.markdown("""
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
    color:#5a7a8a; letter-spacing:0.08em;'>SOFT SKILLS</p>
    """, unsafe_allow_html=True)

    soft_html = ""
    for name, emoji in soft_tags:
        soft_html += f"""
        <span style='display:inline-block; border:1px solid #00ffe533; color:#c5d0e0;
        background:#0d1117; border-radius:3px; padding:6px 14px; margin:5px;
        font-family:"Rajdhani",sans-serif; font-size:14px; font-weight:600;'>{emoji} {name}</span>"""

    st.markdown(f"<div style='margin-bottom:16px;'>{soft_html}</div>", unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
    font-size:14px; letter-spacing:0.1em;'>// AWARDS & HIGHLIGHTS</h2>
    """, unsafe_allow_html=True)

    awards = [
        ("⚡", "AI/ML Hackathon", "Competed in an AI & Machine Learning hackathon"),
        ("🏛️", "BITS Pilani Workshops", "Participated in 2 AI/ML workshops at BITS Pilani Hyderabad"),
        ("🌍", "Aether NGO", "Co-Founded Aether as CDO — driving growth, strategy & development"),
        ("🎙️", "MUN Conferences", "Participated in 2 Model United Nations conferences independently"),
    ]

    aw1, aw2 = st.columns(2)
    for i, (icon, label, desc) in enumerate(awards):
        with (aw1 if i % 2 == 0 else aw2):
            with st.container(border=True):
                st.markdown(f"""
                <p style='font-size:24px; margin:0 0 4px;'>{icon}</p>
                <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
                color:#00ffe5; margin:0 0 4px; letter-spacing:0.06em;'>{label}</p>
                <p style='font-size:14px; color:#8ab0c0; margin:0;'>{desc}</p>
                """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 6 — CONTACT
# ════════════════════════════════════════════════════════════════════════
with tab6:
    st.markdown("""
    <h2 style='font-family:"Share Tech Mono",monospace; color:#00ffe5;
    font-size:14px; letter-spacing:0.1em;'>// GET_IN_TOUCH</h2>
    <p style='color:#8ab0c0; font-size:15px;'>Open to collaborations, opportunities, and meaningful conversations.</p>
    """, unsafe_allow_html=True)

    email_validator = r"^[a-zA-Z0-9._]+@[a-zA-Z0-9._]+\.[a-zA-Z]{2,}$"

    with st.form(key="contact_form"):
        f1, f2 = st.columns(2)
        with f1:
            your_name = st.text_input("Your Name")
            your_email = st.text_input("Email Address", placeholder="you@example.com")
            how_found = st.selectbox("How did you find me?", ["-- select --", "LinkedIn", "GitHub", "Instagram", "Friend / Referral", "Other"])
        with f2:
            role = st.selectbox("You are a...", ["-- select --", "Student", "Recruiter", "Collaborator", "Other"])
            message = st.text_area("Message", placeholder="What would you like to say?", height=130)

        submit = st.form_submit_button("// SEND MESSAGE")

        if submit:
            if not your_name.strip() or not your_email.strip():
                st.warning("Name and email are required.")
            elif not re.match(email_validator, your_email.strip()):
                st.error("Please enter a valid email address.")
            elif not message.strip():
                st.warning("Message cannot be empty.")
            else:
                st.balloons()
                st.success("✅ Message received! I'll get back to you soon.")

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.divider()
st.markdown("""
<div style='text-align:center; padding:10px 0;'>
    <p style='font-family:"Share Tech Mono",monospace; font-size:12px;
    color:#00ffe5; letter-spacing:0.08em; margin:0;'>
    // DESIGNED & BUILT BY DARSH SHEEJITH
    </p>
    <p style='font-family:"Share Tech Mono",monospace; font-size:11px;
    color:#3a5a6a; margin:4px 0 0;'>
    Python · Streamlit · 2026 · All rights reserved
    </p>
</div>
""", unsafe_allow_html=True)
