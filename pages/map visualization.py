import streamlit as st
import networkx as nx
import folium
from streamlit_folium import folium_static
import random

# --- CONFIG ---
st.set_page_config(page_title="Province Map", page_icon="🗺️", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Poppins:wght@300;400&display=swap');

/* Background */
.stApp {
    background: radial-gradient(circle at 60% center, #ffd6ec 5%, #ffffff 75%);
    min-height: 100vh;
}

/* Page title */
.page-title {
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    color: #b76ca8;
    text-align: center;
    font-weight: 600;
    letter-spacing: 1px;
    animation: glow 3s ease-in-out infinite;
    margin-bottom: -10px;
}

/* Glow animation */
@keyframes glow {
    0% { text-shadow: 0 0 5px #f4b7e6; }
    50% { text-shadow: 0 0 18px #ffb7ef; }
    100% { text-shadow: 0 0 5px #f4b7e6; }
}

/* Cute Divider */
.divider {
    text-align: center;
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: #d494c4;
    margin-bottom: 25px;
}

/* Subtitle (for shortest path) */
.subtitle {
    text-align: center;
    font-size: 22px;
    color: #a46998;
    opacity: 0.9;
    margin-top: 10px;
}

/* Sidebar */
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

/* Selectbox white */
div[data-baseweb="select"] > div {
    background-color: white !important;
    color: #333 !important;
}

/* Center folium map */
.map-container {
    display: flex;
    justify-content: center;
}
</style>
""", unsafe_allow_html=True)

# --- Sidebar navigation ---
st.sidebar.markdown('<p class="sidebar-title">navigation</p>', unsafe_allow_html=True)
st.sidebar.markdown('<p class="sidebar-divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)

# --- Province & Settings ---
province_list = ["West Java", "Central Java", "East Java"]
province_data = {
    "West Java": {
        "cities": {"Jakarta": (-6.2088, 106.8456), "Bandung": (-6.9175, 107.6191),
                   "Bogor": (-6.5950, 106.8166), "Depok": (-6.4025, 106.7944)},
        "edges": [("Jakarta","Bandung",150),("Jakarta","Bogor",60),
                  ("Jakarta","Depok",40),("Bogor","Depok",25),("Bandung","Depok",160)]
    },
    "Central Java": {
        "cities": {"Semarang": (-6.9667, 110.4167), "Solo": (-7.5667, 110.8167),
                   "Magelang": (-7.4667, 110.2167), "Purwokerto": (-7.4340, 109.2469)},
        "edges": [("Semarang","Solo",75),("Semarang","Magelang",45),
                  ("Solo","Purwokerto",100),("Magelang","Purwokerto",120)]
    },
    "East Java": {
        "cities": {"Surabaya": (-7.2575, 112.7521), "Malang": (-7.9666, 112.6326),
                   "Kediri": (-7.8166, 112.0015), "Madiun": (-7.6309, 111.5158)},
        "edges": [("Surabaya","Malang",90),("Surabaya","Kediri",130),
                  ("Malang","Madiun",120),("Kediri","Madiun",80)]
    }
}

# --- Sidebar select ---
st.sidebar.markdown('<p class="sidebar-divider"></p>', unsafe_allow_html=True)

province = st.sidebar.selectbox("Select Province", province_list)

# --- Default start/end city different ---
cities = list(province_data[province]["cities"].keys())
start_city_default = random.choice(cities)
end_city_default = random.choice([c for c in cities if c != start_city_default])

col1, col2 = st.sidebar.columns([1,1])
with col1:
    start_city = st.selectbox("Start City", cities, index=cities.index(start_city_default))
with col2:
    end_city = st.selectbox("End City", [c for c in cities if c != start_city], index=0)

node_color = st.sidebar.color_picker("Node Color", "#FFBAD9")
edge_color = st.sidebar.color_picker("Edge Color", "#C465A7")

# --- Title ---
st.markdown('<p class="page-title">˗ˏˋ ♡ Map Visualization ♡ ˎˊ˗</p>', unsafe_allow_html=True)
st.markdown('<p class="divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)

# --- Graph ---
G = nx.Graph()
for city, coord in province_data[province]["cities"].items():
    G.add_node(city, pos=coord)
for u,v,w in province_data[province]["edges"]:
    G.add_edge(u,v,weight=w)

path = nx.shortest_path(G, source=start_city, target=end_city, weight='weight')
distance = nx.shortest_path_length(G, source=start_city, target=end_city, weight='weight')

# --- Shortest Path (styled like menu subtitle) ---
st.markdown(f'''
<p class="subtitle">shortest path from {start_city} to {end_city} ({distance} km)</p>
''', unsafe_allow_html=True)

# --- Map ---
m = folium.Map(location=province_data[province]["cities"][start_city], zoom_start=8)
for city, coord in province_data[province]["cities"].items():
    folium.CircleMarker(location=coord, radius=8, popup=city,
                        color=node_color, fill=True, fill_color=node_color).add_to(m)
path_coords = [province_data[province]["cities"][city] for city in path]
folium.PolyLine(path_coords, color=edge_color, weight=5, opacity=0.7).add_to(m)

st.markdown('<div class="map-container">', unsafe_allow_html=True)
folium_static(m)
st.markdown('</div>', unsafe_allow_html=True)
