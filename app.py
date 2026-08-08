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
        st.subheader("1. Ingrese los Datos de Laboratorio")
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
        
        # Diagnóstico e Interpretación Fisiológica Doble
        st.subheader("3. Interpretación Diagnóstica")
        
        if r2_lineal > 0.96:
            st.success(f"**Patrón Detectado: Respuesta Lineal Predominante (R² = {r2_lineal:.3f})**")
            
            st.markdown("""
            * **🔬 Explicación Fisiológica y Neuromuscular:**  
              Existe una correlación directa entre el incremento de la carga isométrica y el volumen de actividad eléctrica registrado. El Sistema Nervioso Central (SNC) está aplicando de manera estricta el **Principio de Tamaño de Henneman**, reclutando progresivamente unidades motoras de menor a mayor umbral excitatorio (desde Fibras Tipo I lentas hasta Tipo IIx rápidas) a medida que aumenta la demanda de tensión.

            * **💡 ¿Cómo se evidencia este cambio en el organismo del sujeto? (Concepto Sencillo):**  
              Imagina que el músculo es un equipo de trabajadores. Al principio (20-40% de fuerza), el cerebro solo llama a los trabajadores pequeños para tareas suaves. A medida que pides más fuerza (60-100%), el cerebro se ve obligado a despertar y sumar a los trabajadores "más grandes y fuertes" (fibras rápidas). Por eso, el electromiógrafo capta un 'ruido eléctrico' cada vez más alto y denso: más fibras están encendidas al mismo tiempo.
            """)
        else:
            st.info(f"**Patrón Detectado: Respuesta Curvilínea / Exponencial (R² = {r2_lineal:.3f})**")
            
            st.markdown("""
            * **🔬 Explicación Fisiológica y Neuromuscular:**  
              A intensidades elevadas (>60-80% CVM), la mayoría de las unidades motoras ya han sido reclutadas. Para lograr el pico máximo de fuerza (100%), el SNC pasa de encender nuevas motoneuronas a incrementar drásticamente la frecuencia de disparo de los potenciales de acción (**Rate Coding**), logrando la sumación temporal de sacudidas musculares hasta el tétanos completo.

            * **💡 ¿Cómo se evidencia este cambio en el organismo del sujeto? (Concepto Sencillo):**  
              Llega un punto en que el cerebro ya encendió a todos los "trabajadores" disponibles en el músculo. Como ya no hay más personas a quienes llamar, la única forma de hacer más fuerza es ordenarles a los que ya están trabajando que muevan los brazos **mucho más rápido** (más impulsos por segundo). En el organismo, el sujeto siente esto como un esfuerzo extremo donde el músculo 'tiembla' o vibra buscando la máxima tensión.
            """)

# ==========================================
# TAB 2: TENSIÓN - LONGITUD Y TITINA
# ==========================================
with tab2:
    st.header("Análisis de la Relación Tensión-Longitud y Componente Pasivo (Titina)")
    col1_tl, col2_tl = st.columns([1, 2])
    
    with col1_tl:
        st.subheader("1. Ingrese Datos por Longitud Articular")
        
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
        st.subheader("2. Curva Parabólica de Tensión-Longitud")
        
        fig2 = go.Figure()
        # Tensión Activa
        fig2.add_trace(go.Scatter(x=longitudes, y=[ta_corta, ta_optima, ta_larga], mode='lines+markers',
                                  name='Tensión Activa (Puentes Cruzados)', line=dict(color='#3182ce', width=3), marker=dict(size=8)))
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
        
        st.subheader("3. Interpretación Diagnóstica e Integración Molecular")
        
        st.warning(f"""
        * **🔬 Explicación Fisiológica y Molecular (Relación Tensión-Longitud y Titina):**  
          1. **Tensión Activa Máxima ({ta_optima:.1f} N en L0):** Refleja la zona donde el sarcómero alcanza una longitud de ~2.0-2.2 µm, permitiendo el número máximo de acoplamientos entre las cabezas de miosina y los sitios activos de la actina. En posición corta, los filamentos se solapan e interfieren; en posición larga, se alejan y pierden contacto.  
          2. **Tensión Pasiva ({tp_larga:.1f} N en Estiramiento):** Al estirar el músculo sin activación eléctrica (sEMG neutro), la fuerza registrada proviene de la deformación elástica del Componente Elástico en Paralelo (CEP) y de la **Titina**, la proteína gigante intracelular que se comporta como un resorte molecular oponible a la tracción.

        * **💡 ¿Cómo se evidencia este cambio en el organismo del sujeto? (Concepto Sencillo):**  
          * **En posición acortada:** El músculo está 'arrugado', no tiene buen agarre para hacer fuerza y por eso se siente débil.  
          * **En posición óptima (L0):** El músculo está en su punto perfecto de enganche (como un engranaje ideal) donde el sujeto siente que puede empujar o tirar con su máxima capacidad.  
          * **En posición de estiramiento:** Aunque a las fibras activas les cuesta engancharse por estar tan lejos, el músculo se comporta como una **liga de goma tensa**. Aunque la persona relaje la mente y no haga fuerza voluntaria, el músculo estirado ofrece una gran resistencia natural a romperse. Esa 'liga' interna es principalmente la **Titina**.
        """)
