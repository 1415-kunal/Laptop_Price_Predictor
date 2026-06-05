import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load Pipeline
model = pickle.load(open("laptop_price_model.pkl","rb"))

st.title("💻 Laptop Price Predictor")
st.markdown("""
<style>

@keyframes float {
    0% {transform: translateY(0px);}
    50% {transform: translateY(-10px);}
    100% {transform: translateY(0px);}
}

.hero {
    font-size:70px;
    text-align:center;
    font-weight:800;
    background: linear-gradient(
        90deg,
        #00f5ff,
        #7c3aed,
        #ff00ff
    );
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    animation: float 3s ease-in-out infinite;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 class="hero">
🚀 AI Laptop Price Predictor
</h1>
""", unsafe_allow_html=True)

# ======================
# INPUT SECTION
# ======================

col1, col2, col3 = st.columns(3)

with col1:

    company = st.selectbox(
        "🏢 Company",
        ['Acer','Apple','Asus','Chuwi','Dell','Fujitsu',
         'Google','HP','Huawei','LG','Lenovo','MSI',
         'Mediacom','Microsoft','Razer','Samsung',
         'Toshiba','Vero','Xiaomi']
    )

    typename = st.selectbox(
        "💻 Laptop Type",
        ['2 in 1 Convertible',
         'Gaming',
         'Netbook',
         'Notebook',
         'Ultrabook',
         'Workstation']
    )

    opsys = st.selectbox(
        "🖥️ Operating System",
        ['Android',
         'Chrome OS',
         'Linux',
         'Mac OS X',
         'No OS',
         'Windows 10',
         'Windows 10 S',
         'Windows 7',
         'macOS']
    )

    ram = st.selectbox(
        "⚡ RAM (GB)",
        [2,4,8,16,32,64]
    )

    inches = st.slider(
        "📏 Screen Size (Inches)",
        10.1,
        18.4,
        15.6
    )

with col2:

    cpu_brand = st.selectbox(
        "🧠 CPU Brand",
        ['AMD','Intel','Samsung']
    )

    cpu_family = st.selectbox(
        "🚀 CPU Family",
        ['A10-Series','A12-Series','A4-Series',
         'A6-Series','A8-Series','A9-Series',
         'Atom','Celeron','Core M','Core i3',
         'Core i5','Core i7','E-Series',
         'Other','Pentium','Ryzen','Xeon']
    )

    cpu_speed = st.slider(
        "⚙️ CPU Speed (GHz)",
        0.9,
        3.6,
        2.5
    )

    gpu_brand = st.selectbox(
        "🎮 GPU Brand",
        ['AMD','ARM','Intel','Nvidia']
    )

    ppi = st.slider(
        "🖼️ PPI",
        90,
        352,
        141
    )

with col3:

    weight = st.slider(
        "⚖️ Weight (kg)",
        0.69,
        4.70,
        2.00
    )

    ssd = st.slider(
        "💾 SSD Storage (GB)",
        0,
        1024,
        256
    )

    hdd = st.slider(
        "🗄️ HDD Storage (GB)",
        0,
        2000,
        0
    )

    flash = st.slider(
        "⚡ Flash Storage (GB)",
        0,
        512,
        0
    )

    hybrid = st.slider(
        "🔄 Hybrid Storage (GB)",
        0,
        508,
        0
    )

    touch = st.toggle("🖐️ Touch Screen")

    ips = st.toggle("🎨 IPS Panel")

    touch = int(touch)
    ips = int(ips)
predict = st.button(
    "⚡ Predict Laptop Price",
    use_container_width=True
)

if predict:

    input_df = pd.DataFrame({
        'Company':[company],
        'TypeName':[typename],
        'Inches':[inches],
        'OpSys':[opsys],
        'weight_kg':[weight],
        'Ram_gb':[ram],
        'cpu_speed':[cpu_speed],
        'cpu_Brand':[cpu_brand],
        'cpu_Family':[cpu_family],
        'ssd_size':[ssd],
        'hdd_size':[hdd],
        'flash_size':[flash],
        'hybrid_size':[hybrid],
        'TouchScreen':[touch],
        'Ips_panel':[ips],
        'ppi':[ppi],
        'Gpu_brand':[gpu_brand]
    })

    pred_log = model.predict(input_df)[0]

    price = np.exp(pred_log)

    st.markdown(f"""
    <div style="
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(20px);
    padding:30px;
    border-radius:25px;
    text-align:center;
    border:1px solid rgba(255,255,255,0.15);
    ">

    <h1 style="font-size:60px;color:#22c55e;">
    ₹ {price:,.0f}
    </h1>

    <h3 style="color:white;">
    Predicted Laptop Price
    </h3>

    </div>
    """, unsafe_allow_html=True)

    st.balloons()