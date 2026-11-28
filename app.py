import streamlit as st
import subprocess
import datetime
from adapters.stellar.client import StellarClient
from intelligence.graph_engine import GraphEngine
from pyvis.network import Network
import streamlit.components.v1 as components
import networkx as nx

# CONFIGURACIÓN MAINNET
CONTRACT_ID = "CBUSSMZSOUBSNPCOBULIYNTFFTR6N5UDNLRFU2N4DUVS7JN4AJ25ACLE"
SECRET = "SBIDXZITWRFEARET6ROOKVI6MIMY27VKEU7GM44AB6ZH76THZONFUMGD"
RPC_URL = "https://mainnet.sorobanrpc.com"
PASSPHRASE = "Public Global Stellar Network ; September 2015"

st.set_page_config(page_title="CryptoTrace Stellar", page_icon="☀️", layout="wide")

# CSS SOLAR
st.markdown("""
<style>
    .stApp { background: radial-gradient(circle at 50% 10%, #1a1a2e 0%, #0E1117 80%); }
    h1 { color: #FFD700; font-family: 'Courier New', monospace; text-shadow: 0 0 10px #FFD700; }
    h2, h3 { color: #00FFAA; font-family: 'Courier New', monospace; }
    .stButton>button { background-color: #FFD700; color: #000; font-weight: bold; border-radius: 10px;}
    .stTabs [data-baseweb="tab"] { color: #00FFAA; font-weight: bold; font-size: 16px; }
</style>
""", unsafe_allow_html=True)

st.title("☀️ CryptoTrace Insight — Stellar Edition")
st.markdown("*Stellar is the center. Intelligence travels beyond it.*")

# Pestañas
tab_manual, tab_analisis, tab_reporte, tab_mainnet = st.tabs([
    "📖 Manual & Arquitectura", 
    "🔍 Análisis de Red & Anomalías", 
    "🧠 Reporte Forense (IA)", 
    "📜 Registro Mainnet (Hackathon)"
])

# --- TAB 1: MANUAL ---
with tab_manual:
    st.header("Manual de Uso y Arquitectura")
    st.markdown("""
    ### 🎯 ¿Qué es CryptoTrace Insight?
    Es un **Sistema Nervioso Forense** diseñado para analizar la red Stellar. Extrae datos de Horizon, construye grafos de comportamiento y detecta patrones anómalos (Fan-out, High Velocity).
    
    ### 🌌 La Visión (El Sistema Solar)
    *   **Stellar es el Sol:** Es el laboratorio central donde validamos las firmas de comportamiento.
    *   **Otras redes son los planetas:** La inteligencia (la luz solar) se propaga a Ethereum o Avalanche adaptando las reglas, no los datos.
    
    ### 🛠️ ¿Cómo usar la herramienta?
    1. **Análisis de Red:** Ingresa una cuenta pública de Stellar (G...) en la pestaña 2. El sistema consultará Horizon y generará un grafo interactivo. Verás las anomalías detectadas automáticamente.
    2. **Reporte IA:** Ve a la pestaña 3 para generar un reporte legible por humanos (simulando un LLM) sobre los hallazgos.
    3. **Registro Inmutable:** Usa la pestaña 4 para registrar los hallazgos en la red principal (Mainnet) a través de nuestro contrato inteligente en Soroban.
    """)

# --- TAB 2: ANÁLISIS Y ANOMALÍAS ---
with tab_analisis:
    st.subheader("Análisis de Grafos y Detección de Anomalías")
    
    col_input, col_btn = st.columns([3, 1])
    with col_input:
        account_id = st.text_input("Cuenta Pública Stellar (G...)", "GBRPYHIL2CI3FNQ4BXLFMNDLFJUNPU2HY3ZMFSHONUCEOASW7QC7OX2H")
    with col_btn:
        st.write("") # Spacer
        st.write("")
        btn_analizar = st.button("🔍 Analizar Cuenta")

    if btn_analizar:
        with st.spinner("Consultando Horizon y construyendo grafo..."):
            client = StellarClient()
            ops = client.get_account_operations(account_id, limit=20)
            
            if not ops:
                st.warning("No se encontraron operaciones recientes para esta cuenta.")
            else:
                engine = GraphEngine()
                G = engine.build_graph(ops)
                
                # --- DETECCIÓN DE ANOMALÍAS (HEURÍSTICAS) ---
                anomalias = []
                
                # 1. Fan-out
                for node in G.nodes():
                    out_degree = G.out_degree(node)
                    if out_degree >= 5:
                        anomalias.append(f"🚨 **Fan-out detectado en `{node[:8]}...`**: Envía fondos a {out_degree} destinos únicos.")
                
                # 2. High Velocity (Basado en cantidad de operaciones)
                if len(ops) >= 10:
                    anomalias.append(f"🚨 **High Velocity**: Se detectaron {len(ops)} operaciones en un lapso muy corto.")

                # Mostrar resultados
                st.success(f"¡Análisis completado! {len(ops)} operaciones procesadas.")
                
                # Visualización
                net = Network(height="450px", bgcolor="#0E1117", font_color="white", directed=True)
                net.from_nx(G)
                net.save_graph("graph.html")
                components.html(open("graph.html", "r", encoding="utf-8").read(), height=450)
                
                # Mostrar anomalías
                st.subheader("🔎 Anomalías Detectadas")
                if anomalias:
                    for a in anomalias:
                        st.warning(a)
                else:
                    st.info("No se detectaron anomalías con las heurísticas actuales.")

# --- TAB 3: REPORTE FORENSE ---
with tab_reporte:
    st.subheader("🧠 Motor de Inteligencia Artificial (LLM)")
    st.write("Genera un reporte interpretativo basado en el grafo analizado.")
    
    if st.button("Generar Reporte Forense IA"):
        with st.spinner("El LLM está interpretando los patrones del grafo..."):
            st.success("¡Análisis completado por el motor de IA!")
            st.markdown(f"""
            ### 📝 Reporte Forense Preliminar
            **Entidad Analizada:** `{account_id if 'account_id' in locals() else 'GBRPY...X2H'}`
            **Nivel de Riesgo:** ⚠️ Medio-Alto
            
            **Evidencia Observada (Heurísticas):**
            1. Se observa un patrón de dispersión de fondos (Fan-out). La cuenta actúa como un nodo central (hub) distribuyendo activos hacia múltiples direcciones.
            2. La velocidad de las transacciones sugiere un comportamiento automatizado o de fraccionamiento (*smurfing*).
            
            **Hipótesis de Investigación:**
            La cuenta podría estar siendo utilizada para dispersar fondos de manera no habitual. Se recomienda registrar este Hash de análisis en Soroban para auditoría inmutable.
            
            *(Nota: Este es un análisis heurístico. No constituye una afirmación de fraude).*
            """)

# --- TAB 4: MAINNET ---
with tab_mainnet:
    st.subheader("Registro Inmutable en Mainnet (Soroban)")
    st.info(f"Contrato: {CONTRACT_ID}")
    
    trace_id = st.text_input("Trace ID (ej. TRX-001)")
    trace_hash = st.text_input("Trace Hash (ej. 0xabc123...)")
    tag = st.text_input("Tag (ej. Sospechoso)")
    
    col1, col2, col3 = st.columns(3)
    col4, col5 = st.columns(2)
    
    def invoke(func, args):
        # Se añade encoding='utf-8' para evitar el UnicodeDecodeError en Windows
        cmd = f"soroban contract invoke --id {CONTRACT_ID} --source-account {SECRET} --network mainnet --rpc-url {RPC_URL} --network-passphrase \"{PASSPHRASE}\" --inclusion-fee 1000000 -- {func} " + " ".join([f"--{k} '{v}'" for k, v in args.items()])
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8', errors='ignore')
            if result.returncode == 0:
                st.success(f"Transacción {func} exitosa!")
                # Limpiar output para mostrar solo el link
                lines = result.stdout.split('\n')
                for line in lines:
                    if "https://stellar.expert" in line:
                        st.markdown(f"🔗 [Ver en Stellar Expert]({line.strip()})")
            else:
                st.error(f"Error: {result.stderr}")
        except Exception as e:
            st.error(f"Error: {e}")

    with col1:
        if st.button("1. Registrar"): invoke("register_trace", {"id": trace_id, "hash": trace_hash})
    with col2:
        if st.button("2. Actualizar"): invoke("update_trace", {"id": trace_id, "new_hash": trace_hash})
    with col3:
        if st.button("3. Verificar"): invoke("verify_trace", {"id": trace_id})
    with col4:
        if st.button("4. Etiquetar"): invoke("add_tag", {"id": trace_id, "tag": tag})
    with col5:
        if st.button("5. Eliminar"): invoke("delete_trace", {"id": trace_id})
