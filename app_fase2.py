import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from streamlit_autorefresh import st_autorefresh
from datetime import datetime
from src.analyzer import analyze_data
from src.optimizer import propose_optimizations

# 1. IDENTIDAD Y CONFIGURACIÓN
st.set_page_config(page_title="Waze TransMilenio IA", layout="wide", page_icon="🚍")

# Estampa de tiempo para validación operativa
ahora = datetime.now().strftime("%d/%m/%Y %I:%M:%S %p")

# BARRA LATERAL: Credenciales del Developer
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100) # Icono de perfil
st.sidebar.title("👨‍💻 Developer")
st.sidebar.markdown("---")
st.sidebar.write("**Developer:** Nelson Isaac Criado") 
st.sidebar.write("**Carrera:** Ingeniería de Sistemas")
st.sidebar.write("**Asignatura:** NRC-8630-Inteligencia Artificial")
st.sidebar.write(f"**Última Sincronización:** {ahora}")
st.sidebar.markdown("---")
st.sidebar.info("Sistema de IA para la optimización de flota basado en reportes de redes sociales.")

# Refresco automático cada 60 segundos para simular tiempo real
st_autorefresh(interval=60000, key="wazerefresh")

# 2. BASE DE DATOS GEOGRÁFICA (20 Estaciones Clave)
COORDENADAS_BOGOTÁ = {
    "Portal Norte": [4.7554, -74.0454], "Calle 100": [4.6852, -74.0561],
    "Calle 170": [4.7570, -74.0460], "Toberín": [4.7473, -74.0494],
    "Héroes": [4.6685, -74.0612], "Portal Sur": [4.5935, -74.1542],
    "Portal Tunal": [4.5714, -74.1352], "General Santander": [4.5912, -74.1247],
    "Venecia": [4.5950, -74.1380], "Madelena": [4.5910, -74.1620],
    "Portal Américas": [4.6408, -74.1612], "Banderas": [4.6346, -74.1378],
    "Portal 80": [4.7101, -74.1118], "Portal Dorado": [4.6775, -74.1278],
    "Granja - Carrera 77": [4.7000, -74.0950], "Avenida Rojas": [4.6650, -74.1080],
    "Portal 20 De Julio": [4.5750, -74.0894], "Universidades": [4.6039, -74.0673],
    "Calle 26": [4.6140, -74.0750], "Avenida Caracas": [4.6028, -74.0759]
}

# 3. TOPOLOGÍA DE TRONCALES (Corredores Viales)
TRONCALES = {
    "Troncal Caracas/Autonorte": ["Portal Tunal", "General Santander", "Avenida Caracas", "Calle 26", "Héroes", "Calle 100", "Toberín", "Calle 170", "Portal Norte"],
    "Troncal Américas": ["Portal Américas", "Banderas", "Avenida Rojas", "Avenida Caracas"],
    "Troncal Calle 80": ["Portal 80", "Granja - Carrera 77", "Héroes"],
    "Troncal Dorado": ["Portal Dorado", "Avenida Rojas", "Calle 26"]
}

# 4. DATA INGESTION (Simulación Masiva de Reportes)
raw_data = [
    "Portal Norte colapsado, no hay buses saliendo.", "Demoras en Portal Américas, mucha gente.",
    "Banderas reporta fallas en alimentadores.", "Portal Sur bloqueado por accidente.",
    "Calle 100 peligrosamente llena.", "Portal Dorado flujo normal.",
    "Portal 80 con retrasos técnicos.", "Portal 20 de Julio sin buses zonales.",
    "Universidades con alta afluencia.", "Madelena reporta disturbios.",
    "Portal Tunal espera de 20 min.", "Héroes saturado por trasbordos.",
    "Calle 170 congestión en el acceso.", "General Santander flujo lento.",
    "Toberín retraso en servicios G.", "Avenida Caracas con manifestaciones.",
    "Granja Carrera 77 saturada.", "Venecia alta demanda.",
    "Avenida Rojas fallas en puertas.", "Portal Norte sigue sin flujo."
]

# 5. PROCESAMIENTO DE DATOS
incidencias = analyze_data(raw_data)
total_reportes = sum(incidencias.values())

# 6. INTERFAZ GRÁFICA
st.title("🚍 Waze de TransMilenio: IA de Monitoreo Urbano")
st.markdown(f"**Estado del Sistema:** Sincronizado a las `{ahora}`")

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📊 Análisis de KPIs")
    df = pd.DataFrame(list(incidencias.items()), columns=['Estación', 'Quejas'])
    df['Impacto %'] = (df['Quejas'] / total_reportes * 100).round(1)
    st.dataframe(df.sort_values(by='Impacto %', ascending=False), hide_index=True, use_container_width=True)
    
    st.subheader("⚠️ Estado de Troncales")
    for t_name, stations in TRONCALES.items():
        s_val = sum([incidencias.get(s, 0) for s in stations])
        if s_val >= 4: st.error(f"🔴 {t_name}: SATURACIÓN CRÍTICA")
        elif s_val >= 2: st.warning(f"🟡 {t_name}: BAJO FLUJO / RETRASOS")
        else: st.success(f"🟢 {t_name}: FLUJO NORMAL")

with col2:
    st.subheader("🗺️ Mapa de Flujo Geoespacial")
    m = folium.Map(location=[4.65, -74.10], zoom_start=11, tiles="cartodbpositron")

    # Dibujar Rutas (Efecto Waze)
    for t_name, stations in TRONCALES.items():
        puntos = [COORDENADAS_BOGOTÁ[s] for s in stations if s in COORDENADAS_BOGOTÁ]
        v_saturacion = sum([incidencias.get(s, 0) for s in stations])
        color_linea = "red" if v_saturacion >= 4 else "orange" if v_saturacion >= 2 else "green"
        folium.PolyLine(puntos, color=color_linea, weight=6, opacity=0.7, tooltip=t_name).add_to(m)

    # Dibujar Estaciones (Nodos)
    for loc, count in incidencias.items():
        if loc in COORDENADAS_BOGOTÁ:
            pct = (count / total_reportes * 100)
            color_marker = 'red' if pct > 8 else 'orange' if pct > 4 else 'blue'
            folium.Marker(
                location=COORDENADAS_BOGOTÁ[loc],
                popup=f"<b>{loc}</b><br>Saturación: {pct}%<br>Reportes: {count}",
                icon=folium.Icon(color=color_marker, icon='bus', prefix='fa')
            ).add_to(m)
    
    st_folium(m, width=750, height=550)

# 7. RECOMENDACIONES FINALES
st.subheader("💡 Recomendaciones Prescriptivas de la IA")
propuestas = propose_optimizations(incidencias)
for p in propuestas:
    st.write(f"👉 {p}")

st.markdown("---")
st.caption("© 2026 Sistema Experimental de Optimización Urbana - Ingeniería de Sistemas Uniminuto.")