import streamlit as st
from adapters.stellar.client import StellarClient
from intelligence.graph_engine import GraphEngine
from pyvis.network import Network
import streamlit.components.v1 as components

# Configuración de página "Ufff"
st.set_page_config(page_title="CryptoTrace Stellar", page_icon="🕵️‍♂️", layout="wide")

# CSS personalizado para modo oscuro y estilo hacker
st.markdown("""
<style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    h1 { color: #00FFAA; font-family: 'Courier New', monospace; }
    .stButton>button { background-color: #00FFAA; color: #000; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.title("🕵️‍♂️ CryptoTrace Insight — Stellar Edition")
st.markdown("**Inteligencia y Grafos en la red Stellar**")

# Sidebar
with st.sidebar:
    st.header("Configuración")
    network = st.selectbox("Red", ["Testnet", "Mainnet"])
    account_id = st.text_input("Cuenta Pública Stellar (G...)", "GBRPYHIL2CI3FNQ4BXLFMNDLFJUNPU2HY3ZMFSHONUCEOASW7QC7OX2H")
    limit = st.slider("Límite de operaciones", 5, 50, 10)
    btn_analizar = st.button("🔍 Analizar Cuenta")

if btn_analizar:
    if not account_id.startswith("G"):
        st.error("La cuenta debe empezar con 'G'")
    else:
        with st.spinner("Consultando Horizon y construyendo grafo..."):
            url = "https://horizon.stellar.org" if network == "Mainnet" else "https://horizon-testnet.stellar.org"
            client = StellarClient(horizon_url=url)
            ops = client.get_account_operations(account_id, limit=limit)
            
            if not ops:
                st.warning("No se encontraron operaciones recientes.")
            else:
                st.success(f"¡{len(ops)} operaciones encontradas!")
                
                # Construir Grafo
                engine = GraphEngine()
                G = engine.build_graph(ops)
                
                # Visualización con PyVis
                net = Network(height="600px", width="100%", bgcolor="#0E1117", font_color="white", directed=True)
                net.from_nx(G)
                
                # Guardar y mostrar en Streamlit
                path = '/tmp'
                net.save_graph(f'{path}/graph.html')
                HtmlFile = open(f'{path}/graph.html', 'r', encoding='utf-8')
                components.html(HtmlFile.read(), height=600)
                
                # Mostrar tabla de datos
                st.subheader("📋 Datos Normalizados")
                st.dataframe([op.to_dict() for op in ops])
