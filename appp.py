import streamlit as st

# Page Setup
st.set_page_config(
    page_title="Emam Portfolio",
    page_icon="🚀",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #0f172a;
    color: white;
}

.card {
    background: rgba(30,41,59,0.7);
    padding: 20px;
    border-radius: 20px;
    margin-bottom: 20px;
    box-shadow: 0px 0px 15px rgba(255,255,255,0.1);
}

h1,h2,h3,p{
    color:white;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🚀 Emam Portfolio")
st.subheader("Python Developer | Web Developer | Tech Enthusiast")

# Profile Section
st.markdown("""
<div class="card">
<h2>👤 About Me</h2>
<p>
Hello! I'm Emam. I enjoy building Python projects and modern websites.
My goal is to become a professional software developer.
</p>
</div>
""", unsafe_allow_html=True)

# Profile Image
st.image(
"https://images.unsplash.com/photo-1500648767791-00dcc994a43?w=400",
width=200
)

# Skills
st.header("📊 Skills")

st.write("Python")
st.progress(90)

st.write("HTML")
st.progress(85)

st.write("CSS")
st.progress(80)

st.write("JavaScript")
st.progress(70)

# Projects
st.header("💼 Projects")

col1, col2 = st.columns(2)

with col1:
    st.success("🧮 Calculator App\n\nBuilt using Python Tkinter")

with col2:
    st.success("🌐 Portfolio Website\n\nBuilt using Streamlit")

# Certificates
st.header("🏆 Certificates")

st.info("Python Programming Certificate")
st.info("Web Development Certificate")
st.info("Machine Learning Certificate")

# Resume Download
st.header("📄 Resume")

st.download_button(
    "⬇ Download Resume",
    data="My Resume",
    file_name="Resume.txt"
)

# Contact Form
st.header("📋 Contact Me")

name = st.text_input("Your Name")
email = st.text_input("Your Email")
message = st.text_area("Your Message")

if st.button("Send Message"):
    st.success("✅ Message Sent Successfully!")

# Social Links
st.header("🔗 Social Media")

st.markdown("""
- 💻 GitHub: https://github.com/yourusername
- 🔗 LinkedIn: https://linkedin.com/in/yourusername
- 📸 Instagram: https://instagram.com/yourusername
- 📧 Email: your_email@example.com
""")

# Footer
st.markdown("---")
st.write("Made with ❤️ using Python and Streamlit")