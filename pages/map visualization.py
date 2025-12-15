import streamlit as st
import networkx as nx
import folium
from streamlit_folium import folium_static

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

# --- Province & Settings (kota lebih lengkap) ---
province_list = ["West Java", "Central Java", "East Java"]
province_data = {
    "West Java": {
        "cities": {
            "Jakarta": (-6.2088, 106.8456),
            "Bandung": (-6.9175, 107.6191),
            "Bogor": (-6.5950, 106.8166),
            "Depok": (-6.4025, 106.7944),
            "Bekasi": (-6.2340, 106.9896),
            "Cirebon": (-6.7326, 108.5526),
            "Tasikmalaya": (-7.3273, 108.2170),
            "Sukabumi": (-6.9237, 106.9290),
            "Karawang": (-6.3080, 107.3070)
        }
    },
    "Central Java": {
        "cities": {
            "Semarang": (-6.9667, 110.4167),
            "Solo": (-7.5667, 110.8167),
            "Magelang": (-7.4667, 110.2167),
            "Purwokerto": (-7.4340, 109.2469),
            "Salatiga": (-7.3300, 110.5000),
            "Tegal": (-6.8699, 109.1383),
            "Pekalongan": (-6.8894, 109.6619),
            "Kudus": (-6.8087, 110.8277),
            "Jepara": (-6.5894, 110.6719)
        }
    },
    "East Java": {
        "cities": {
            "Surabaya": (-7.2575, 112.7521),
            "Malang": (-7.9666, 112.6326),
            "Kediri": (-7.8166, 112.0015),
            "Madiun": (-7.6309, 111.5158),
            "Banyuwangi": (-8.2196, 114.3693),
            "Blitar": (-8.0919, 112.1511),
            "Probolinggo": (-7.7560, 113.2031),
            "Pasuruan": (-7.6428, 112.8972),
            "Jember": (-8.1711, 113.7033)
        }
    }
}

# --- Sidebar select Province ---
province = st.sidebar.selectbox("Select Province", province_list)

# --- Sidebar select Start & End City (user pilih sendiri) ---
cities = list(province_data[province]["cities"].keys())
col1, col2 = st.sidebar.columns([1,1])
with col1:
    start_city = st.selectbox("Start City", options=cities)
with col2:
    remaining_cities = [c for c in cities if c != start_city]
    end_city = st.selectbox("End City", options=remaining_cities)

# --- Sidebar color picker ---
node_color = st.sidebar.color_picker("Node Color", "#000000")
edge_color = st.sidebar.color_picker("Edge Color", "#970000")

# --- Title ---
st.markdown('<p class="page-title">˗ˏˋ ♡ Map Visualization ♡ ˎˊ˗</p>', unsafe_allow_html=True)
st.markdown('<p class="divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)

# --- Graph NetworkX (full connection) ---
G = nx.Graph()
for city, coord in province_data[province]["cities"].items():
    G.add_node(city, pos=coord)

# Full connection antar kota (agar shortest path selalu ada)
all_cities = list(province_data[province]["cities"].keys())
for i in range(len(all_cities)):
    for j in range(i + 1, len(all_cities)):
        city_a = all_cities[i]
        city_b = all_cities[j]
        coord_a = province_data[province]["cities"][city_a]
        coord_b = province_data[province]["cities"][city_b]
        # berat = jarak Euclidean * 111 km kira-kira
        weight = ((coord_a[0]-coord_b[0])**2 + (coord_a[1]-coord_b[1])**2)**0.5 * 111
        G.add_edge(city_a, city_b, weight=weight)

# --- Shortest Path ---
path = nx.shortest_path(G, source=start_city, target=end_city, weight='weight')
distance = nx.shortest_path_length(G, source=start_city, target=end_city, weight='weight')

st.markdown(f'<p class="subtitle">shortest path from {start_city} to {end_city} ({distance:.1f} km)</p>', unsafe_allow_html=True)

# --- Map Visualization ---
m = folium.Map(location=province_data[province]["cities"][start_city], zoom_start=8)

# 1. Semua kota (nodes)
for city, coord in province_data[province]["cities"].items():
    folium.CircleMarker(
        location=coord,
        radius=8,
        popup=city,
        color=node_color,
        fill=True,
        fill_color=node_color
    ).add_to(m)

# 2. Semua kota terhubung (full connection, garis merah terang)
for i in range(len(all_cities)):
    for j in range(i + 1, len(all_cities)):
        coord_a = province_data[province]["cities"][all_cities[i]]
        coord_b = province_data[province]["cities"][all_cities[j]]
        folium.PolyLine([coord_a, coord_b], color="#970000", weight=1, opacity=0.8).add_to(m)

# 3. Garis KHUSUS start → end (warna tebal dari picker)
path_coords = [province_data[province]["cities"][start_city],
               province_data[province]["cities"][end_city]]
folium.PolyLine(path_coords, color=edge_color, weight=6, opacity=0.9).add_to(m)

# --- Display Map ---
st.markdown('<div class="map-container">', unsafe_allow_html=True)
folium_static(m)
st.markdown('</div>', unsafe_allow_html=True)
