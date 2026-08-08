import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from scipy.stats import linregress

# Configuración de la página
st.set_page_config(
    page_title="BioMech Lab: Módulo A - Neuromuscular",
    page_icon="💪",
    layout="wide"
)

st.title("💪 BioMech Lab Analyzer — Módulo A: Neuromuscular")
st.markdown("""
**Asignatura:** Bases Fisiológicas y Biomecánicas de la Actividad Física  
**Docente:** Prof. Mirary Mantilla Morrón, FT, MSc, PhD(c)  
**Programa:** Maestría en Actividad Física y Salud — Universidad Simón Bolívar
""")
st.divider()

# Pestañas para cada protocolo de la Clase 1
tab1, tab2 = st.tabs(["📊 Protocolo 1: Fuerza vs. sEMG (Reclutamiento)", "📐 Protocolo 2: Tensión - Longitud (Titina)"])

# ==========================================
# TAB 1: FUERZA VS. sEMG (RMS)
# ==========================================
with tab1:
    st.header("Análisis de Reclutamiento Neuromuscular (% CVM vs. RMS)")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("1. Ingrese los Datos")
        st.caption("Introduzca la amplitud RMS (µV) registrada en cada % de CVM:")
        
        c20 = st.number_input("RMS al 20% CVM (µV)", value=45.0, step=1.0)
        c40 = st.number_input("RMS al 40% CVM (µV)", value=95.0, step=1.0)
        c60 = st.number_input("RMS al 60% CVM (µV)", value=160.0, step=1.0)
        c80 = st.number_input("RMS al 80% CVM (µV)", value=250.0, step=1.0)
        c100 = st.number_input("RMS al 100% CVM (µV)", value=380.0, step=1.0)
        
        fuerza = np.array([20, 40, 60, 80, 100])
        rms = np.array([c20, c40, c60, c80, c100])
        
    with col2:
        st.subheader("2. Curva Fuerza - sEMG")
        
        # Ajuste Lineal
        slope, intercept, r_value, p_value, std_err = linregress(fuerza, rms)
        r2_lineal = r_value**2
        
        # Gráfica Plotly
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(x=fuerza, y=rms, mode='markers+lines', name='Datos Experimentales',
                                  marker=dict(size=10, color='#2b6cb0'), line=dict(width=3)))
        fig1.add_trace(go.Scatter(x=fuerza, y=slope*fuerza + intercept, mode='lines', name=f'Línea de Tendencia (R²={r2_lineal:.3f})',
                                  line=dict(dash='dash', color='#e53e3e')))
        
        fig1.update_layout(
            title="Relación entre Fuerza Isométrica y Amplitud sEMG (RMS)",
            xaxis_title="Fuerza Isométrica (% CVM)",
            yaxis_title="Amplitud sEMG RMS (µV)",
            template="plotly_white"
        )
        st.plotly_chart(fig1, use_container_width=True)
        
        # Diagnóstico automático
        st.subheader("3. Interpretación Fisiológica Automática")
        if r2_lineal > 0.96:
            st.success(f"**Comportamiento Altamente Lineal (R² = {r2_lineal:.3f}):** El músculo muestra una gradación de fuerza basada predominantemente en el reclutamiento espacial progresivo de unidades motoras según el **Principio de Henneman** (de fibras Tipo I a Tipo IIx).")
        else:
            st.info(f"**Comportamiento Curvilíneo/No Lineal (R² = {r2_lineal:.3f}):** El incremento de fuerza a intensidades superiores (>60% CVM) depende fuertemente de la **codificación por frecuencia (Rate Coding)** y la sumación temporal de potenciales de acción por unidad motora.")

# ==========================================
# TAB 2: TENSIÓN - LONGITUD Y TITINA
# ==========================================
with tab2:
    st.header("Análisis de la Relación Tensión-Longitud y Componente Pasivo (Titina)")
    col1_tl, col2_tl = st.columns([1, 2])
    
    with col1_tl:
        st.subheader("1. Datos de Tensión por Longitud")
        
        st.markdown("**Longitud Corta (Acortado):**")
        tt_corta = st.number_input("Tensión Total Corta (N)", value=180.0)
        tp_corta = st.number_input("Tensión Pasiva Corta (N)", value=0.0)
        
        st.markdown("**Longitud Óptima (L0):**")
        tt_optima = st.number_input("Tensión Total Óptima (N)", value=320.0)
        tp_optima = st.number_input("Tensión Pasiva Óptima (N)", value=5.0)
        
        st.markdown("**Longitud Larga (Estirado):**")
        tt_larga = st.number_input("Tensión Total Larga (N)", value=290.0)
        tp_larga = st.number_input("Tensión Pasiva Larga (N)", value=110.0)
        
        # Cálculos de Tensión Activa
        ta_corta = max(0, tt_corta - tp_corta)
        ta_optima = max(0, tt_optima - tp_optima)
        ta_larga = max(0, tt_larga - tp_larga)
        
        longitudes = ["Corta (Acortado)", "Óptima (L0)", "Larga (Estirado)"]
        
    with col2_tl:
        st.subheader("2. Curva de Tensión Activa, Pasiva y Total")
        
        fig2 = go.Figure()
        # Tensión Activa
        fig2.add_trace(go.Scatter(x=longitudes, y=[ta_corta, ta_optima, ta_larga], mode='lines+markers',
                                  name='Tensión Activa (Actina-Miosina)', line=dict(color='#3182ce', width=3), marker=dict(size=8)))
        # Tensión Pasiva
        fig2.add_trace(go.Scatter(x=longitudes, y=[tp_corta, tp_optima, tp_larga], mode='lines+markers',
                                  name='Tensión Pasiva (Titina / CEP)', line=dict(color='#e53e3e', width=3, dash='dot'), marker=dict(size=8)))
        # Tensión Total
        fig2.add_trace(go.Scatter(x=longitudes, y=[tt_corta, tt_optima, tt_larga], mode='lines+markers',
                                  name='Tensión Total (Activa + Pasiva)', line=dict(color='#2f855a', width=3), marker=dict(size=8)))
        
        fig2.update_layout(
            title="Parábola de Tensión-Longitud Muscular",
            xaxis_title="Longitud Muscular / Ángulo Articular",
            yaxis_title="Fuerza / Tensión (N)",
            template="plotly_white"
        )
        st.plotly_chart(fig2, use_container_width=True)
        
        st.subheader("3. Diagnóstico Mecánico y Molécular")
        st.warning(f"""
        * **Punto de Fuerza Activa Pico:** Se registra en la **Longitud Óptima (L0)** con **{ta_optima:.1f} N**, reflejando el solapamiento óptimo de los puentes cruzados de actina y miosina.
        * **Rol Estructural de la Titina:** En la posición **Larga (Estirado)**, la Tensión Pasiva asciende a **{tp_larga:.1f} N** (sin activación eléctrica sEMG). Este comportamiento confirma la resistencia mecánica a la deformación ejercida por los resortes moleculares de la **Titina** y el Componente Elástico en Paralelo (CEP).
        """)
