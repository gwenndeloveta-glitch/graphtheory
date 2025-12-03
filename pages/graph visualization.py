import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import string
import random

# ---- CONFIG ----
st.set_page_config(page_title="Graph Analysis", page_icon="", layout="wide")

# ---- GLOBAL STYLE FOR MATCHING THEME ----
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Poppins:wght@300;400&display=swap');

/* Background */
.stApp {
    background: radial-gradient(circle at 60% center, #ffd6ec 5%, #ffffff 75%);
}

/* Aesthetic Title */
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

/* Glow Animation */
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

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #ffeaf6;
    border-right: 2px solid #e3bfd9;
}

/* Sidebar Matching Style */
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

/* Section Titles */
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: #bc6fb3;
    margin-top: 25px;
}

/* Table Background Fix */
table { background: white !important; }
</style>
""", unsafe_allow_html=True)

# ---- SIDEBAR HEADER ----
st.sidebar.markdown('<p class="sidebar-title">navigation</p>', unsafe_allow_html=True)
st.sidebar.markdown('<p class="sidebar-divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)

# ---- SETTINGS EXPANDER ----
with st.sidebar.expander("⚙️ Graph Settings", expanded=True):
    num_nodes = st.number_input("Nodes (max 26)", min_value=2, max_value=26, value=5)
    num_edges = st.number_input("Edges", min_value=1, value=5)
    node_color = st.color_picker("Node Color", "#FFBAD9")
    edge_color = st.color_picker("Edge Color", "#C465A7")

# ---- CUSTOM TITLE ----
st.markdown('<p class="page-title">˗ˏˋ ♡ Graph Visualization ♡ ˎˊ˗</p>', unsafe_allow_html=True)
st.markdown('<p class="divider">˗ˏˋ ♡ ˎˊ˗</p>', unsafe_allow_html=True)

# ---- GRAPH LOGIC ----
nodes = list(string.ascii_uppercase[:num_nodes])
possible_edges = [(u, v) for i, u in enumerate(nodes) for v in nodes[i+1:]]
edges = random.sample(possible_edges, min(num_edges, len(possible_edges)))

G = nx.Graph()
G.add_nodes_from(nodes)
G.add_edges_from(edges)

# ---- VISUALIZATION ----
st.markdown('<p class="section-title">Graph</p>', unsafe_allow_html=True)
pos = nx.spring_layout(G, seed=42)
fig = plt.figure(figsize=(5, 4))
nx.draw(G, pos, with_labels=True, node_color=node_color, edge_color=edge_color,
        node_size=700, font_size=11, font_weight='bold')
st.pyplot(fig)

# ---- DEGREE TABLE ----
st.markdown('<p class="section-title">Degree of Each Node</p>', unsafe_allow_html=True)
degree_df = pd.DataFrame(list(dict(G.degree()).items()), columns=["Node", "Degree"])
st.dataframe(degree_df, use_container_width=True)

# ---- MATRIX ----
st.markdown('<p class="section-title">Adjacency Matrix</p>', unsafe_allow_html=True)
df_adj = pd.DataFrame(0, index=nodes, columns=nodes)
for u, v in edges:
    df_adj.loc[u, v] = 1
    df_adj.loc[v, u] = 1

st.dataframe(df_adj, use_container_width=True)
