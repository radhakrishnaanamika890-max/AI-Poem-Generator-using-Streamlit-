import streamlit as st
import requests
import time

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Poem Generator",
    page_icon="📖",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        -45deg,
        #ff0080,
        #ff4da6,
        #d633ff,
        #9933ff,
        #6600ff
    );
    background-size: 400% 400%;
    animation: luxury 10s ease infinite;
}

@keyframes luxury {
    0% {background-position:0% 50%;}
    50% {background-position:100% 50%;}
    100% {background-position:0% 50%;}
}

.main-box{
    background:rgba(255,255,255,0.12);
    backdrop-filter:blur(15px);
    padding:25px;
    border-radius:20px;
}

h1,h2,h3{
    color:white;
}

.stButton > button{
    background:linear-gradient(
        135deg,
        #ff4da6,
        #9333ea
    );
    color:white;
    border:none;
    border-radius:12px;
    width:100%;
    font-size:18px;
    font-weight:bold;
}

.generated-box{
    background:white;
    color:black;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

st.sidebar.markdown("# 📖 AI Poem Generator")

st.sidebar.info(
    "Generate beautiful poems using Ollama AI"
)

st.sidebar.write("### Features")
st.sidebar.write("✅ Theme Based Poems")
st.sidebar.write("✅ Custom Length")
st.sidebar.write("✅ Download Poem")
st.sidebar.write("✅ Upload Text File")
st.sidebar.write("✅ Ollama AI")

# ---------------- MAIN UI ---------------- #

st.markdown('<div class="main-box">', unsafe_allow_html=True)

st.title("📖 AI Poem Generator")

st.header("✨ Generate Beautiful Poems with AI")

st.markdown("""
Select a theme and poem length, then let AI create a poem for you.
""")

# ---------------- THEME ---------------- #

theme = st.selectbox(
    "🎭 Select Theme",
    [
        "Love",
        "Nature",
        "Friendship",
        "Motivation",
        "Success",
        "Dreams",
        "Family",
        "Life",
        "Spiritual"
    ]
)

# ---------------- LENGTH ---------------- #

poem_length = st.slider(
    "📏 Number of Lines",
    min_value=4,
    max_value=30,
    value=12
)

# ---------------- FILE UPLOADER ---------------- #

uploaded_file = st.file_uploader(
    "📄 Upload a Text File (Optional)",
    type=["txt"]
)

if uploaded_file:
    uploaded_content = uploaded_file.read().decode("utf-8")
    st.text_area(
        "Uploaded File Content",
        uploaded_content,
        height=150
    )

# ---------------- SESSION STATE ---------------- #

if "generated_poem" not in st.session_state:
    st.session_state.generated_poem = ""

# ---------------- GENERATE BUTTON ---------------- #

if st.button("✨ Generate Poem"):

    try:

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        with st.spinner("🤖 Generating your poem..."):

            prompt = f"""
Write a beautiful poem.

Theme: {theme}

Requirements:
- Exactly about {poem_length} lines
- Professional style
- Emotional and creative
- Easy to understand
- Proper line breaks
"""

            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                },
                timeout=300
            )

            response.raise_for_status()

            st.session_state.generated_poem = response.json().get(
                "response",
                "No poem generated."
            )

        st.success("✅ Poem Generated Successfully!")

    except requests.exceptions.ConnectionError:
        st.error("❌ Ollama server is not running.")
        st.info("Run: ollama serve")

    except requests.exceptions.Timeout:
        st.error("❌ Request timed out.")

    except Exception as e:
        st.error(f"❌ Error: {e}")

# ---------------- GENERATED POEM ---------------- #

poem = st.text_area(
    "📖 Generated Poem",
    value=st.session_state.generated_poem,
    height=300
)

# ---------------- METRICS ---------------- #

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📝 Words", len(poem.split()))

with col2:
    st.metric("🔤 Characters", len(poem))

with col3:
    st.metric("📄 Lines", len(poem.splitlines()))

# ---------------- TABS ---------------- #

tab1, tab2 = st.tabs(["📖 Poem", "📊 Statistics"])

with tab1:

    st.markdown(
        f"""
<div class="generated-box">
{poem}
</div>
        """,
        unsafe_allow_html=True
    )

    if poem.strip():
        st.download_button(
            "📥 Download Poem",
            poem,
            file_name="generated_poem.txt",
            mime="text/plain"
        )

with tab2:

    st.write("### Poem Statistics")

    st.write({
        "Theme": theme,
        "Words": len(poem.split()),
        "Characters": len(poem),
        "Lines": len(poem.splitlines())
    })

# ---------------- EXPANDER ---------------- #

with st.expander("📖 Show Generated Poem"):

    st.write(poem)

st.markdown("</div>", unsafe_allow_html=True)