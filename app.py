import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import pyperclip

from main import *

st.set_page_config(
    page_title="Smart Password Security Analyzer",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* ================================
   GOOGLE FONT
================================ */

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"]{
    font-family: 'Poppins', sans-serif;
}

/* ================================
   APP BACKGROUND
================================ */

.stApp{

    background:
    linear-gradient(135deg,#050816 0%,#0b1120 45%,#020617 100%);

    color:white;

}

/* ================================
   SIDEBAR
================================ */

[data-testid="stSidebar"]{

    background:#09111f;

    border-right:1px solid rgba(255,255,255,.08);

}

/* ================================
   TITLE
================================ */

.title{

    font-size:46px;

    font-weight:700;

    text-align:center;

    margin-top:10px;

    background:linear-gradient(90deg,#00F5FF,#7B61FF,#00E676);

    -webkit-background-clip:text;

    -webkit-text-fill-color:transparent;

}

.subtitle{

    text-align:center;

    color:#B8C4D9;

    font-size:18px;

    margin-bottom:35px;

}

/* ================================
   GLASS CARD
================================ */

.glass{

    background:rgba(255,255,255,.05);

    backdrop-filter:blur(18px);

    border-radius:20px;

    border:1px solid rgba(255,255,255,.08);

    padding:20px;

    box-shadow:0px 8px 30px rgba(0,255,255,.15);

}

/* ================================
   METRIC CARD
================================ */

.metric-card{

    background:rgba(255,255,255,.05);

    border-radius:18px;

    padding:20px;

    text-align:center;

    border:1px solid rgba(255,255,255,.08);

    transition:.3s;

}

.metric-card:hover{

    transform:translateY(-6px);

    box-shadow:0 0 25px rgba(0,245,255,.35);

}

.metric-title{

    color:#C5D3E8;

    font-size:16px;

}

.metric-value{

    font-size:34px;

    font-weight:bold;

    color:#00F5FF;

}

/* ================================
   BUTTONS
================================ */

.stButton>button{

    width:100%;

    height:52px;

    border-radius:14px;

    border:none;

    font-size:16px;

    font-weight:600;

    color:white;

    background:linear-gradient(90deg,#00F5FF,#7B61FF);

    transition:.3s;

}

.stButton>button:hover{

    transform:scale(1.03);

    box-shadow:0px 0px 18px #00F5FF;

}

/* ================================
   INPUT BOX
================================ */

.stTextInput input{

    border-radius:12px;

}

/* ================================
   CHECKBOX
================================ */

.stCheckbox{

    font-size:17px;

}

/* ================================
   SLIDER
================================ */

.stSlider{

    padding-top:10px;

}

/* ================================
   PROGRESS BAR
================================ */

.stProgress > div > div{

    background:linear-gradient(90deg,#00F5FF,#7B61FF);

}

/* ================================
   DATAFRAME
================================ */

[data-testid="stDataFrame"]{

    border-radius:16px;

    overflow:hidden;

}

/* ================================
   SUCCESS
================================ */

div[data-testid="stAlert"]{

    border-radius:15px;

}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title">
🔐 Password Analyzer
</div>

<div class="subtitle">
Enterprise Cyber Security Dashboard • Password Generator • Password Intelligence • Data Analytics
</div>
""", unsafe_allow_html=True)

st.sidebar.image(
    "https://img.icons8.com/fluency/96/password.png",
    width=70
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(

    "",

    [

        "🏠 Dashboard",

        "🔐 Generate Password",

        "🛡 Analyze Password",

        "📊 Password History"

    ]

)

st.sidebar.markdown("---")

st.sidebar.info(
"""
Version 1.0

Built with

• Python

• Streamlit

• Pandas

• Plotly
"""
)


if page == "🏠 Dashboard":

    metrics = dashboard_metrics()
    history = load_history()

    st.markdown("## 📊 Security Dashboard")


    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📁 Total Reports</div>
            <div class="metric-value">{metrics['total']}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">⭐ Avg Score</div>
            <div class="metric-value">{metrics['average_score']}/10</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">🧠 Avg Entropy</div>
            <div class="metric-value">{metrics['average_entropy']}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">🛡 Strong Passwords</div>
            <div class="metric-value">{metrics['strong']}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)


    left, right = st.columns([2,1])

    with left:

        st.markdown("### 📋 Recent Reports")

        if history.empty:

            st.info("No reports available.")

        else:

            st.dataframe(
                history.tail(10),
                use_container_width=True,
                hide_index=True
            )

    with right:

        st.markdown("### 📌 Quick Statistics")

        if history.empty:

            st.warning("No statistics available.")

        else:

            st.metric(
                "Weak Passwords",
                metrics["weak"]
            )

            st.metric(
                "Strong Passwords",
                metrics["strong"]
            )

            st.metric(
                "Highest Score",
                history["Score"].max()
            )

            st.metric(
                "Lowest Score",
                history["Score"].min()
            )

    st.divider()


    if not history.empty:

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(

                history,

                names="Strength",

                hole=0.6,

                title="Password Strength Distribution"

            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            fig = px.bar(

                history,

                x="Date",

                y="Score",

                color="Strength",

                text="Score",

                title="Password Scores"

            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        fig = px.line(

            history,

            x="Date",

            y="Entropy",

            markers=True,

            title="Entropy Trend"

        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info("Generate or analyze a password to populate the dashboard.")




elif page == "🔐 Generate Password":

    st.markdown("## 🔐 Secure Password Generator")

    left, right = st.columns([2,1])

    with left:

        length = st.slider(
            "Password Length",
            8,
            64,
            16
        )

        uppercase = st.checkbox("Uppercase (A-Z)", True)

        lowercase = st.checkbox("Lowercase (a-z)", True)

        numbers = st.checkbox("Numbers (0-9)", True)

        symbols = st.checkbox("Symbols (!@#$)", True)

        generate = st.button(
            "🚀 Generate Secure Password"
        )

    with right:

        st.markdown("""
        <div class="glass">

        <h3>Security Tips</h3>

        ✔ Minimum 12 Characters<br>

        ✔ Use Symbols<br>

        ✔ Mix Uppercase & Lowercase<br>

        ✔ Never Reuse Passwords<br>

        ✔ Store Password Securely

        </div>
        """, unsafe_allow_html=True)

    if generate:

        password = generate_password(

            length,

            uppercase,

            lowercase,

            numbers,

            symbols

        )

        st.session_state.password = password

    if "password" in st.session_state:

        password = st.session_state.password

        result = analyze_password(password)

        strength, stars, color = password_strength(result["score"])

        entropy = calculate_entropy(password)

        crack = crack_time(entropy)

        st.divider()

        st.subheader("Generated Password")

        show = st.toggle("👁 Show Password")

        if show:

            st.code(password)

        else:

            st.code("*"*len(password))

        col1,col2 = st.columns(2)

        with col1:

            if st.button("📋 Copy Password"):

                pyperclip.copy(password)

                st.success("Copied Successfully!")

        with col2:

            if st.button("💾 Save Report"):

                save_report(result)

                st.success("Report Saved")

        fig = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=result["score"],

                title={"text":"Password Score"},

                gauge={

                    "axis":{"range":[0,10]},

                    "bar":{"color":"cyan"},

                    "steps":[

                        {"range":[0,3],"color":"#ff4d4d"},

                        {"range":[3,6],"color":"orange"},

                        {"range":[6,8],"color":"#4CAF50"},

                        {"range":[8,10],"color":"cyan"}

                    ]

                }

            )

        )

        fig.update_layout(

            paper_bgcolor="rgba(0,0,0,0)",

            font_color="white",

            height=350

        )

        st.plotly_chart(

            fig,

            use_container_width=True
        )


        c1,c2,c3 = st.columns(3)

        with c1:

            st.metric(

                "⭐ Score",

                f'{result["score"]}/10'

            )

        with c2:

            st.metric(

                "🧠 Entropy",

                entropy

            )

        with c3:

            st.metric(

                "⚡ Crack Time",

                crack

            )

        st.divider()

        st.subheader("Security Checklist")

        checks={

        "Uppercase":result["upper"],

        "Lowercase":result["lower"],

        "Numbers":result["digit"],

        "Symbols":result["symbol"],

        "No Repeated":not result["repeated"],

        "No Sequential":not result["sequential"],

        "Not Common":not result["common"]

        }

        c1,c2=st.columns(2)

        items=list(checks.items())

        half=(len(items)+1)//2

        for label,status in items[:half]:

            with c1:

                st.success(f"✔ {label}") if status else st.error(f"✘ {label}")

        for label,status in items[half:]:

            with c2:

                st.success(f"✔ {label}") if status else st.error(f"✘ {label}")


        report=f"""
        SMART PASSWORD SECURITY REPORT

        Password : {password}

        Score : {result['score']}/10

        Strength : {strength}

        Entropy : {entropy}

        Crack Time : {crack}
        """

        st.download_button(

            "📄 Download TXT Report",

            report,

            "Password_Report.txt"

        )



elif page == "🛡 Analyze Password":

    st.markdown("## 🛡 Analyze Your Password")

    st.info("Enter your own password to analyze its security.")

    password = st.text_input(
        "Enter Password",
        type="password",
        placeholder="Type your password..."
    )

    if password:

        result = analyze_password(password)

        strength, stars, color = password_strength(result["score"])

        entropy = calculate_entropy(password)

        crack = crack_time(entropy)

        st.divider()

        st.subheader("Security Score")

        st.progress(result["score"] / 10)

        st.markdown(
            f"""
            <h2 style="color:{color}; text-align:center;">
            {stars}<br>
            {strength}
            </h2>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Score",
                f'{result["score"]}/10'
            )

        with col2:
            st.metric(
                "Entropy",
                f"{entropy} Bits"
            )

        with col3:
            st.metric(
                "Crack Time",
                crack
            )

        st.divider()

        st.subheader("Password Details")

        c1, c2 = st.columns(2)

        with c1:
            if result["upper"]:
                st.success("✔ Uppercase")
            else:
                st.error("✘ Uppercase")

            if result["lower"]:
                st.success("✔ Lowercase")
            else:
                st.error("✘ Lowercase")

            if result["digit"]:
                st.success("✔ Numbers")
            else:
                st.error("✘ Numbers")

            if result["symbol"]:
                st.success("✔ Symbols")
            else:
                st.error("✘ Symbols")

        with c2:
            if not result["repeated"]:
                st.success("✔ No Repeated Characters")
            else:
                st.error("✘ Repeated Characters")

            if not result["sequential"]:
                st.success("✔ No Sequential Pattern")
            else:
                st.error("✘ Sequential Pattern")

            if not result["common"]:
                st.success("✔ Not Common Password")
            else:
                st.error("✘ Common Password")

            if not result["contains_common"]:
                st.success("✔ Doesn't Contain Common Word")
            else:
                st.error("✘ Contains Common Word")

        st.divider()

        if st.button("💾 Save Analysis"):

            save_report(result)

            st.success("Analysis saved successfully!")




elif page == "📊 Password History":

    st.markdown("## 📊 Password History")

    history = load_history()

    if history.empty:

        st.warning("No reports available.")

    else:

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Reports",
                len(history)
            )

        with col2:
            st.metric(
                "Average Score",
                round(history["Score"].mean(),2)
            )

        with col3:
            st.metric(
                "Average Entropy",
                round(history["Entropy"].mean(),2)
            )

        with col4:
            strong = len(history[history["Score"]>=7])

            st.metric(
                "Strong Passwords",
                strong
            )

        st.divider()

        search = st.text_input(
            "🔍 Search Password"
        )

        if search:

            history = history[
                history["Password"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(

            history,

            use_container_width=True,

            hide_index=True

        )

        csv = history.to_csv(index=False).encode("utf-8")

        st.download_button(

            "📥 Download CSV",

            csv,

            "password_history.csv",

            "text/csv"

        )

        st.divider()

        left,right = st.columns(2)

        with left:

            st.subheader("Strength Distribution")

            fig = px.pie(

                history,

                names="Strength",

                hole=.5,

                title="Password Strength"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        with right:

            st.subheader("Password Scores")

            fig = px.bar(

                history,

                x="Date",

                y="Score",

                color="Strength",

                text="Score"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )

        st.divider()

        fig = px.line(

            history,

            x="Date",

            y="Entropy",

            markers=True,

            title="Entropy Trend"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

