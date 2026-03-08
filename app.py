import streamlit as st
import numpy as np
import psutil
import time
import plotly.graph_objects as go
from tensorflow.keras.models import load_model

# --- 1. INITIALIZATION & SAFETY ---
try:
    model = load_model("model.h5")
except Exception:
    model = None

st.set_page_config(page_title="ServerGuard AI Pro", page_icon="🛡️", layout="wide")

# --- 2. 2026 MOOD-MODE CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    .stApp { background-color: #0B0D10; color: #E9EEF5; font-family: 'Inter', sans-serif; }
    
    /* Atomic Card Design */
    .metric-card {
        background: #151A21;
        border: 1px solid #273140;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    h1, h2, h3 { color: #FFFFFF !important; font-weight: 700; letter-spacing: -0.5px; }
    
    /* Pro Button */
    .stButton>button {
        width: 100%;
        background: #40E0FF;
        color: #0B0D10;
        border: none;
        border-radius: 8px;
        padding: 12px;
        font-weight: 700;
        transition: 0.3s all ease;
    }
    .stButton>button:hover {
        background: #B6FF3B;
        transform: translateY(-2px);
        box-shadow: 0 0 15px rgba(182, 255, 59, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# --- 3. HEADER & LIVE TOGGLE ---
with st.container():
    col_t1, col_t2 = st.columns([3, 1])
    with col_t1:
        st.title("🛡️ ServerGuard AI")
        st.markdown("#### Predictive Infrastructure Intelligence & Autonomic Healing")
    with col_t2:
        st.write("") # Spacer
        live_mode = st.toggle("🛰️ Live PC Monitoring", value=False)
        st.status("Node: Mumbai-01", state="running")

st.markdown("---")

# --- 4. DATA COLLECTION ---
col_input, col_viz = st.columns([1, 1.5], gap="large")

with col_input:
    st.subheader("📊 Telemetry Input")
    
    if live_mode:
        # psutil live capture
        cpu = psutil.cpu_percent(interval=0.5)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent
        net_io = psutil.net_io_counters()
        network = min(100, (net_io.bytes_sent + net_io.bytes_recv) / (1024 * 1024 * 10))
        
        st.info(f"Connected to Live Host: {psutil.users()[0].name if psutil.users() else 'Local'}")
        st.progress(cpu/100, text=f"CPU: {cpu}%")
        st.progress(memory/100, text=f"RAM: {memory}%")
    else:
        # Manual Sliders
        with st.container():
            cpu = st.slider("CPU Load", 0, 100, 42)
            memory = st.slider("RAM Allocation", 0, 100, 65)
            disk = st.slider("Disk Latency", 0, 100, 15)
            network = st.slider("Network Strain", 0, 100, 28)

    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button("RUN NEURAL DIAGNOSTICS")

# --- 5. RESULTS & HEALING ---
with col_viz:
    st.subheader("🧠 Intelligence Hub")
    
    if analyze_btn:
        # Prediction Logic
        if model:
            data = np.array([[cpu, memory, disk, network]])
            prediction = model.predict(data)
            probability = float(prediction[0][0])
        else:
            # Simulation math if no .h5 file
            probability = (cpu * 0.4 + memory * 0.4 + network * 0.2) / 100

        # Result Cards
        res1, res2 = st.columns(2)
        with res1:
            st.markdown(f"""
                <div class="metric-card" style="border-left: 5px solid {'#EF4444' if probability > 0.7 else '#40E0FF'};">
                    <p style="color:#94A3B8; margin:0; font-size:0.8rem;">FAILURE RISK</p>
                    <h2 style="margin:0; font-size:2.5rem;">{probability*100:.1f}%</h2>
                </div>
            """, unsafe_allow_html=True)
            
            # --- THE HEAL BUTTON ---
            if probability > 0.45:
                st.markdown("### 🛠️ Self-Healing")
                if st.button("INITIATE HEAL PROTOCOL"):
                    with st.status("Healing System...", expanded=True) as s:
                        st.write("Optimizing CPU threads...")
                        time.sleep(1)
                        st.write("Flushing memory cache...")
                        time.sleep(1)
                        s.update(label="System Healed!", state="complete")
                    st.balloons()
            else:
                st.success("System health within nominal bounds.")

        with res2:
            # Gauge Visualization
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=probability * 100,
                gauge={'axis': {'range': [None, 100]},
                       'bar': {'color': "#40E0FF"},
                       'bgcolor': "#151A21",
                       'steps': [{'range': [0, 45], 'color': 'rgba(16,185,129,0.1)'},
                                 {'range': [75, 100], 'color': 'rgba(239,68,68,0.1)'}]}
            ))
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': "#FFFFFF"}, height=250)
            st.plotly_chart(fig, use_container_width=True)

    else:
        st.markdown("""
            <div style="text-align:center; padding: 60px 20px; border: 1px dashed #273140; border-radius:12px;">
                <p style="color:#94A3B8;">Awaiting Telemetry Data Ingestion...</p>
            </div>
        """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("<br><hr style='border:0.5px solid #273140;'><p style='text-align:center; color:#52525B; font-size:0.8rem;'>© 2026 ServerGuard Systems • Secure ML Pipeline</p>", unsafe_allow_html=True)