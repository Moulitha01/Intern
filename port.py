import streamlit as st
from PIL import Image
import requests
from io import BytesIO

# Page config
st.set_page_config(
    page_title="Your Name - Portfolio",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown("""
<style>
    .main { background-color: #f0f2f6; }
    .stApp { max-width: 1200px; margin: 0 auto; }
    .profile-img { border-radius: 50%; width: 200px; height: 200px; object-fit: cover; }
    .skill-bar { background: #e0e0e0; border-radius: 10px; }
    .skill-progress { background: linear-gradient(90deg, #6366f1, #8b5cf6); height: 20px; border-radius: 10px; }
    .project-card { background: white; padding: 20px; border-radius: 15px; box-shadow: 0 4px 20px rgba(0,0,0,0.1); transition: 0.3s; }
    .project-card:hover { transform: translateY(-10px); }
    footer { text-align: center; padding: 20px; color: #666; }
</style>
""", unsafe_allow_html=True)

# Sidebar - Navigation & Dark Mode
with st.sidebar:
    st.image("assets/images/profile.jpg")  # Replace with your photo path
    st.title("Your Name")
    st.caption("Web Developer | Data Scientist | Python Enthusiast")
    
    st.markdown("### Navigation")
    page = st.radio("Go to", ["Home", "About", "Projects", "Contact"])
    
    st.markdown("### Theme")
    if st.button("Toggle Dark Mode"):
        st.experimental_rerun()  # Simple toggle (use session state for better)

# --- HOME ---
if page == "Home":
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image("assets/images/profile.jpg", caption="Hi, I'm Your Name!", use_column_width=True, clamp=True)
    with col2:
        st.title("Hi, I'm Your Name 👋")
        st.write("""
        Passionate full-stack developer and data enthusiast from [Your City]. 
        I build beautiful, functional web apps and love turning data into insights.
        """)
        st.markdown("""
        - 📧 your.email@example.com
        - 📍 Your City, Country
        - 💼 [LinkedIn](https://linkedin.com/in/yourprofile)
        - 💻 [GitHub](https://github.com/yourusername)
        """)

# --- ABOUT ---
elif page == "About":
    st.header("About Me")
    st.write("""
    I'm a self-taught developer with expertise in Python, Streamlit, React, and machine learning.
    When I'm not coding, I enjoy hiking, reading sci-fi, and contributing to open source.
    """)
    
    st.subheader("Experience")
    st.write("- 2024-Present: Freelance Developer")
    st.write("- 2022-2024: Data Analyst at Company XYZ")
    
    st.subheader("Skills")
    skills = {
        "Python": 95,
        "Streamlit": 90,
        "Machine Learning": 85,
        "React": 80,
        "SQL": 75,
        "Docker": 70,
    }
    for skill, level in skills.items():
        st.write(f"**{skill}**")
        st.progress(level / 100)
        st.caption(f"{level}%")

# --- PROJECTS ---
elif page == "Projects":
    st.header("My Projects")
    
    projects = [
        {
            "title": "E-Commerce Dashboard",
            "description": "Interactive sales dashboard built with Streamlit and Plotly.",
            "image": "assets/images/project1.png",
            "source": "https://github.com/yourusername/project1",
            "demo": "https://your-project1.streamlit.app",
        },
        {
            "title": "Chatbot with LangChain",
            "description": "AI chatbot using LLM and retrieval augmentation.",
            "image": "assets/images/project2.png",
            "source": "https://github.com/yourusername/project2",
            "demo": None,
        },
        # Add more projects...
    ]
    
    cols = st.columns(3)
    for idx, project in enumerate(projects):
        with cols[idx % 3]:
            with st.container():
                st.markdown('<div class="project-card">', unsafe_allow_html=True)
                try:
                    img = Image.open(project["image"])
                    st.image(img, use_column_width=True)
                except:
                    st.image("https://via.placeholder.com/300x200?text=Project+Image")
                st.subheader(project["title"])
                st.write(project["description"])
                col_src, col_demo = st.columns(2)
                with col_src:
                    st.markdown(f"[Source Code]({project['source']})")
                if project["demo"]:
                    with col_demo:
                        st.markdown(f"[Live Demo]({project['demo']})")
                st.markdown('</div>', unsafe_allow_html=True)

# --- CONTACT ---
elif page == "Contact":
    st.header("Get In Touch")
    st.write("Feel free to reach out for collaborations or just a friendly hello!")
    
    with st.form("contact_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        message = st.text_area("Message")
        submitted = st.form_submit_button("Send")
        
        if submitted:
            # Configure your SMTP here (e.g., Gmail: smtp.gmail.com, port 587)
            # For production, use environment variables and a real email service.
            st.success("Message sent successfully! (In this template, add SMTP code to actually send.)")
            st.info("Tip: Use smtplib to send emails. Example code available in many GitHub repos.")

# Footer
st.markdown("---")
st.markdown("<footer>Made with ❤️ using Streamlit | © 2025 Your Name</footer>", unsafe_allow_html=True)