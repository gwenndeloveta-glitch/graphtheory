import streamlit as st

# --- CUSTOM CSS ---
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Poppins:wght@300;400&display=swap');

/* Background gradient soft circle */
.stApp {
    background: radial-gradient(circle at 60% center, #ffd6ec 5%, #ffffff 75%);
    min-height: 100vh;
    padding-top: 40px;
}

/* Page title */
.title {
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    color: #b76ca8;
    text-align: center;
    font-weight: 600;
    letter-spacing: 1px;
    animation: glow 3s ease-in-out infinite;
    margin-bottom: 10px;
}

/* Glow animation */
@keyframes glow {
    0% { text-shadow: 0 0 5px #f4b7e6; }
    50% { text-shadow: 0 0 20px #ffb7ef; }
    100% { text-shadow: 0 0 5px #f4b7e6; }
}

/* Divider aesthetic */
.divider {
    text-align: center;
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: #d494c4;
    margin: 10px auto 30px;
}

/* Member card */
.member-card {
    text-align: left; /* rata kiri */
    padding: 77px;
}

.member-card img {
    border-radius: 50%;
    border: 3px solid #f4b7e6;
    width: 200px;
    height: 200px;
    object-fit: cover;
    margin-bottom: 12px;
}

.member-name {
    font-family: 'Playfair Display', serif;
    font-size: 18px;
    font-weight: 600;
    color: #b76ca8;
    margin-bottom: 8px;
    text-align: left;
}

.member-major {
    font-family: 'Poppins', sans-serif;
    font-size: 14px;
    color: #a46998;
    margin-bottom: 6px;
    text-align: left;
}

.member-role {
    font-family: 'Poppins', sans-serif;
    font-size: 14px;
    color: #d494c4;
    margin-bottom: 12px;
    text-align: left;
}

/* Adjust column spacing */
.stColumns>div {
    display: flex;
    justify-content: center;
}

/* Sidebar aesthetic pink soft */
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


# --- PAGE CONTENT ---
st.markdown('<p class="title">˗ˏˋ ♡ Team Profile ♡ ˎˊ˗</p>', unsafe_allow_html=True)
st.markdown('<p class="divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)

team_members = [
    {"name": "Gwenn Chanaya Monard Deloveta", "major": "Actuarial Science", "role": "Project Leader & UI Designer",
     "foto": "https://raw.githubusercontent.com/gwenndeloveta-glitch/team-profile-images2/refs/heads/main/gwenn.jpg"},
    {"name": "Muhammad Fatan Rizal Azizi", "major": "Actuarial Science", "role": "Backend Graph Algorithms",
     "foto": "https://raw.githubusercontent.com/gwenndeloveta-glitch/team-profile-images2/refs/heads/main/fatan%20(1).jpg"},
    {"name": "Muhammad Fathdio Putra Sulistiyono", "major": "Actuarial Science", "role": "Mapping & Dataset",
     "foto": "https://raw.githubusercontent.com/gwenndeloveta-glitch/team-profile-images2/refs/heads/main/fathdio%20(1).jpg"},
]

# Display members in 3 columns
cols = st.columns(3)
for i, member in enumerate(team_members):
    with cols[i % 3]:
        st.markdown(f'''
        <div class="member-card">
            <img src="{member["foto"]}" alt="{member["name"]}">
            <p class="member-name">{member["name"]}</p>
            <p class="member-major">{member["major"]}</p>
            <p class="member-role">{member["role"]}</p>
        </div>
        ''', unsafe_allow_html=True)


# --- Sidebar content ---
st.sidebar.markdown('<p class="sidebar-title">navigation</p>', unsafe_allow_html=True)
st.sidebar.markdown('<p class="sidebar-divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)
