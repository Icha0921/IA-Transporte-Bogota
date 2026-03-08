import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from src.analyzer import analyze_data
from src.optimizer import propose_optimizations

def run_dashboard(raw_data):
    st.set_page_config(page_title="Dashboard Movilidad Bogotá", layout="wide")
    st.title("🚏 Sistema de Optimización de Transporte - Fase 2")
    
    st.sidebar.header("Configuración de Alertas")
    threshold = st.sidebar.slider("Umbral de Reportes (Threshold)", 1, 10, 3)

    # Procesamiento de datos
    results = analyze_data(raw_data)
    df = pd.DataFrame(list(results.items()), columns=['Ubicación', 'Reportes'])
    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📍 Puntos Críticos Detectados")
        st.bar_chart(df.set_index('Ubicación'))

    with col2:
        st.subheader("📋 Propuestas de la IA")
        propuestas = propose_optimizations(results, threshold)
        for p in propuestas:
            if "INCREMENTO" in p:
                st.error(p) # Resalta alertas críticas en rojo
            else:
                st.info(p)

    # Simulación de Mapa (Georreferenciación)
    st.subheader("🗺️ Mapa de Calor de Incidencias (Bogotá)")
    # En producción usaríamos coordenadas reales, aquí simulamos puntos cerca de estaciones
    map_data = pd.DataFrame({
        'lat': [4.74, 4.67, 4.62], # Coordenadas sim de Suba, Cll 100, Centro
        'lon': [-74.04, -74.05, -74.07]
    })
    st.map(map_data)