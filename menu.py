import streamlit as st

# --- CUSTOM CSS ---
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Poppins:wght@300;400&display=swap');

/* Full screen container flex */
.stApp {
    height: 100vh;
    display: flex;
    justify-content: center; /* horizontal center */
    align-items: center;     /* vertical center */
    background: radial-gradient(circle at 60% center, #ffd6ec 5%, #ffffff 75%);
    flex-direction: column;
}

/* Title aesthetic */
.title {
    font-family: 'Playfair Display', serif;
    font-size: 52px;
    color: #b76ca8;
    text-align: center;
    font-weight: 800;
    letter-spacing: 1px;
    animation: glow 3s ease-in-out infinite;
}

/* Glow animation */
@keyframes glow {
    0% { text-shadow: 0 0 5px #f4b7e6; }
    50% { text-shadow: 0 0 20px #ffb7ef; }
    100% { text-shadow: 0 0 5px #f4b7e6; }
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 22px;
    color: #a46998;
    opacity: 0.9;
    margin-top: 10px;
}

/* Divider aesthetic */
.divider {
    text-align: center;
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: #d494c4;
    margin-top: 10px;
}

/* Sidebar aesthetic */
section[data-testid="stSidebar"] {
    background: #ffeaf6;
    border-right: 2px solid #e3bfd9;
}

.sidebar-title {
    text-align: center;
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: #b76ca8;
}

.sidebar-divider {
    text-align: center;
    font-size: 18px;
    color: #d08abf;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)


# --- CONTENT CENTERED WITH FLEX ---
st.markdown('<p class="title">˗ˏˋ ♡ Graph Visualization Web ♡ ˎˊ˗</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Visualize graphs, degrees, adjacency matrix, and shortest routes.</p>', unsafe_allow_html=True)
st.markdown('<p class="divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)


# --- SIDEBAR LABELS ---
st.sidebar.markdown('<p class="sidebar-title">navigation</p>', unsafe_allow_html=True)
st.sidebar.markdown('<p class="sidebar-divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)
