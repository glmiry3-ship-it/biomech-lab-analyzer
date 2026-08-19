import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Configuración inicial de la página
st.set_page_config(
    page_title="BioMech Lab Analyzer - Dinamometría y sEMG",
    page_icon="💪",
    layout="wide"
)

# Encabezado principal
st.title("🔬 BioMech Lab Analyzer v2.0")
st.markdown("### Plataforma de Análisis Neuromuscular y Relación Tensión-Longitud")
st.markdown(
    """
    Esta herramienta procesa los datos mecánicos (Dinamómetro) y bioeléctricos (sEMG) 
    para evaluar el **Reclutamiento Neuromuscular (Henneman & Rate Coding)** y el **Efecto Elástico Pasivo de la Titina**.
    """
)
st.markdown("---")

# Menú lateral de navegación
modulo = st.sidebar.radio(
    "Selecciona el Módulo de Laboratorio:",
    [
        "1. Protocolo A: Reclutamiento Neuromuscular (Henneman vs. Rate Coding)",
        "2. Protocolo B: Tensión-Longitud y Efecto Titina",
        "3. Generador de Informe Técnico"
    ]
)

# -------------------------------------------------------------------------------------------------
# MÓDULO 1: PROTOCOLO A
# -------------------------------------------------------------------------------------------------
if modulo.startswith("1."):
    st.header("⚡ Protocolo A: Reclutamiento Neuromuscular y Conexión Cerebro-Músculo")
    
    col_config, col_data = st.columns([1, 2])
    
    with col_config:
        st.subheader("⚙️ Configuración de Entrada")
        modo_semg = st.radio(
            "Disponibilidad de Electromiografía (sEMG):",
            ["Simulación Fisiológica (Solo tengo Dinamómetro)", "Ingreso Manual (Tengo sEMG físico)"]
        )
        
        cvm_max = st.number_input(
            "Fuerza Máxima CVM a 90° (N):",
            min_value=50.0,
            max_value=1200.0,
            value=380.0,
            step=10.0,
            help="Valor pico obtenido en la prueba de Contracción Voluntaria Máxima de 5 segundos."
        )
        
        st.markdown("#### Escalones Calculados (% CVM)")
        escalones_pct = [20, 40, 60, 80, 100]
        fuerzas_obj = [cvm_max * (p / 100.0) for p in escalones_pct]
        
        df_escalones = pd.DataFrame({
            "Intensidad": [f"{p}% CVM" for p in escalones_pct],
            "Fuerza (N)": fuerzas_obj
        })
        st.dataframe(df_escalones, hide_index=True, use_container_width=True)

    with col_data:
        st.subheader("📝 Tabla de Registro de Datos")
        
        semg_simulada = [
            round(85.0 * (cvm_max / 380.0), 1),
            round(190.0 * (cvm_max / 380.0), 1),
            round(340.0 * (cvm_max / 380.0), 1),
            round(580.0 * (cvm_max / 380.0), 1),
            round(850.0 * (cvm_max / 380.0), 1)
        ]
        
        if modo_semg.startswith("Simulación"):
            st.info("💡 **Modo Simulación Activo:** La curva de microvoltios (sEMG RMS) se calcula automáticamente siguiendo los principios fisiológicos.")
            semg_final = semg_simulada
        else:
            st.success("✍️ Ingrese los microvoltios (RMS) registrados en su software de sEMG:")
            col_in1, col_in2 = st.columns(2)
            semg_final = []
            for i, p in enumerate(escalones_pct):
                with col_in1 if i < 3 else col_in2:
                    val = st.number_input(f"sEMG RMS al {p}% CVM (μV):", value=float(semg_simulada[i]), step=10.0)
                    semg_final.append(val)

        # Gráfico interactivo con Plotly
        fig_proto_a = make_subplots(specs=[[{"secondary_y": True}]])
        
        fig_proto_a.add_trace(
            go.Bar(
                x=[f"{p}%" for p in escalones_pct],
                y=fuerzas_obj,
                name="Fuerza Mecánica (Dinamómetro N)",
                marker_color="#1f77b4",
                opacity=0.7
            ),
            secondary_y=False
        )
        
        fig_proto_a.add_trace(
            go.Scatter(
                x=[f"{p}%" for p in escalones_pct],
                y=semg_final,
                name="Impulso Eléctrico (sEMG RMS μV)",
                mode="lines+markers+text",
                text=[f"{v} μV" for v in semg_final],
                textposition="top center",
                line=dict(color="#d62728", width=3),
                marker=dict(size=10, symbol="diamond")
            ),
            secondary_y=True
        )
        
        fig_proto_a.update_layout(
            title="Relación entre Fuerza Externa (N) y Actividad Bioeléctrica (μV)",
            xaxis_title="Intensidad de Contracción (% CVM)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            template="plotly_white",
            height=420
        )
        fig_proto_a.update_yaxes(title_text="Fuerza Mecánica (N)", secondary_y=False)
        fig_proto_a.update_yaxes(title_text="Amplitud sEMG (μV)", secondary_y=True)
        
        st.plotly_chart(fig_proto_a, use_container_width=True)

    st.markdown("---")
    st.subheader("🧠 Interpretación Fisiológica Automática de la Conexión Neuromuscular")
    
    col_int1, col_int2 = st.columns(2)
    
    with col_int1:
        st.markdown(
            """
            <div style="background-color: #eaf2fb; padding: 20px; border-radius: 8px; border-left: 6px solid #0066cc; color: #1a1a1a; line-height: 1.6;">
                <h4 style="margin-top: 0; color: #004080; font-size: 1.15rem;">Fase 1: Del 20% al 60% CVM — Principio de Henneman</h4>
                <p style="color: #222; margin-bottom: 8px;"><b>¿Qué está haciendo el cerebro?:</b> El sistema nervioso central recluta primero las motoneuronas alfa más pequeñas y de bajo umbral de excitación.</p>
                <p style="color: #222; margin-bottom: 8px;"><b>Fibras musculares activadas:</b></p>
                <ul style="color: #222; padding-left: 20px; margin-top: 0;">
                    <li><b>Fibras Tipo I (Lentas / Oxidativas):</b> Resistentes a la fatiga, ideales para control de baja a moderada intensidad.</li>
                    <li><b>Fibras Tipo IIa (Rápidas oxidativas):</b> Se van sumando progresivamente a medida que la fuerza se acerca al 60%.</li>
                </ul>
                <p style="color: #222; margin-top: 8px;"><b>En la gráfica:</b> El sEMG asciende de forma suave y progresiva debido a la <i>suma espacial</i> (mayor número de fibras reclutadas).</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    with col_int2:
        st.markdown(
            """
            <div style="background-color: #fdeee9; padding: 20px; border-radius: 8px; border-left: 6px solid #d9381e; color: #1a1a1a; line-height: 1.6;">
                <h4 style="margin-top: 0; color: #801b0d; font-size: 1.15rem;">Fase 2: Del 60% al 100% CVM — Codificación por Frecuencia (Rate Coding)</h4>
                <p style="color: #222; margin-bottom: 8px;"><b>¿Qué está haciendo el cerebro?:</b> Casi todas las fibras del músculo ya están activas. Como el cerebro ya no puede reclutar más fibras, aumenta drásticamente la <b>frecuencia de disparo</b> (potenciales de acción por segundo / Hz).</p>
                <p style="color: #222; margin-bottom: 8px;"><b>Fibras musculares activadas:</b></p>
                <ul style="color: #222; padding-left: 20px; margin-top: 0;">
                    <li><b>Fibras Tipo IIx (Rápidas glucolíticas):</b> Máxima potencia y velocidad contráctil, altamente fatigables.</li>
                </ul>
                <p style="color: #222; margin-top: 8px;"><b>En la gráfica:</b> La línea roja de sEMG se dispara exponencialmente debido a la <i>sumación temporal</i> de sacudidas musculares.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# -------------------------------------------------------------------------------------------------
# MÓDULO 2: PROTOCOLO B
# -------------------------------------------------------------------------------------------------
elif modulo.startswith("2."):
    st.header("🧬 Protocolo B: Relación Tensión-Longitud y el Efecto Titina")
    st.markdown(
        """
        La fuerza total que registra el dinamómetro es la suma de dos componentes:
        $$\\text{Tensión Total} = \\text{Tensión Activa (Puentes Actina-Miosina)} + \\text{Tensión Pasiva (Titina / Tejido Conectivo)}$$
        """
    )
    
    col_b_input, col_b_plot = st.columns([1, 2])
    
    with col_b_input:
        st.subheader("📥 Registro por Ángulo Articular")
        
        st.markdown("#### 1. Posición Corta (120° Flexión)")
        corta_reposo = st.number_input("Reposo a 120° (N):", min_value=0.0, value=0.0, disabled=True)
        corta_cvm = st.number_input("CVM Máxima a 120° (N):", min_value=0.0, value=180.0, step=5.0)
        
        st.markdown("#### 2. Posición Óptima L₀ (90° Flexión)")
        optima_reposo = st.number_input("Reposo a 90° (N):", min_value=0.0, value=0.0, disabled=True)
        optima_cvm = st.number_input("CVM Máxima a 90° (N):", min_value=0.0, value=320.0, step=5.0)
        
        st.markdown("#### 3. Posición Larga / Estirado (0° Extensión)")
        larga_reposo = st.number_input(
            "Reposo a 0° - Tensión Pasiva (N):",
            min_value=0.0,
            value=110.0,
            step=5.0,
            help="Fuerza registrada con el sujeto completamente relajado (sEMG = 0 μV)."
        )
        larga_cvm = st.number_input(
            "CVM Máxima a 0° - Tensión Total (N):",
            min_value=0.0,
            value=290.0,
            step=5.0
        )
        
        activa_corta = corta_cvm - corta_reposo
        activa_optima = optima_cvm - optima_reposo
        activa_larga = max(0.0, larga_cvm - larga_reposo)

    with col_b_plot:
        st.subheader("📊 Descomposición de Tensión: Activa vs. Pasiva (Titina)")
        
        angulos = ["120° (Corta)", "90° (Óptima L₀)", "0° (Larga - Estirada)"]
        
        fig_proto_b = go.Figure()
        
        fig_proto_b.add_trace(
            go.Bar(
                x=angulos,
                y=[corta_reposo, optima_reposo, larga_reposo],
                name="Tensión Pasiva (Titina / CEP)",
                marker_color="#2ca02c",
                text=[f"{corta_reposo} N", f"{optima_reposo} N", f"{larga_reposo} N"],
                textposition="inside"
            )
        )
        
        fig_proto_b.add_trace(
            go.Bar(
                x=angulos,
                y=[activa_corta, activa_optima, activa_larga],
                name="Tensión Activa (Puentes Cruzados)",
                marker_color="#1f77b4",
                text=[f"{activa_corta} N", f"{activa_optima} N", f"{activa_larga} N"],
                textposition="inside"
            )
        )
        
        fig_proto_b.update_layout(
            barmode="stack",
            title="Tensión Total = Tensión Pasiva (Resorte Titina) + Tensión Activa (Puentes Cruzados)",
            xaxis_title="Longitud Muscular / Posición Articular",
            yaxis_title="Fuerza en Dinamómetro (N)",
            template="plotly_white",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            height=430
        )
        
        st.plotly_chart(fig_proto_b, use_container_width=True)

    st.markdown("---")
    st.subheader("🔬 Interpretación a Nivel de Microestructura Muscular y Titina")
    
    col_mic1, col_mic2, col_mic3 = st.columns(3)
    
    with col_mic1:
        st.markdown(
            f"""
            <div style="background-color: #f8f9fa; padding: 18px; border-radius: 8px; border: 1px solid #ced4da; color: #1a1a1a; line-height: 1.5;">
                <h4 style="color: #343a40; margin-top: 0;">1. Posición Corta (120°)</h4>
                <p style="color: #222;"><b>Tensión Activa:</b> {activa_corta} N<br><b>Tensión Pasiva:</b> 0 N</p>
                <p style="color: #222;"><b>Mecanismo Sarcómero:</b> Sarcómeros acortados (&lt; 1.65 μm). Los filamentos de actina se solapan entre sí e interfieren con la línea M, disminuyendo el anclaje de miosina.</p>
                <p style="color: #222;"><b>Titina:</b> Plegada y sin tensión elástica.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    with col_mic2:
        st.markdown(
            f"""
            <div style="background-color: #eef7ff; padding: 18px; border-radius: 8px; border: 1px solid #b6d4fe; color: #1a1a1a; line-height: 1.5;">
                <h4 style="color: #084298; margin-top: 0;">2. Posición Óptima L₀ (90°)</h4>
                <p style="color: #222;"><b>Tensión Activa:</b> {activa_optima} N (Máxima)<br><b>Tensión Pasiva:</b> 0 N</p>
                <p style="color: #222;"><b>Mecanismo Sarcómero:</b> Alineamiento ideal (2.0 – 2.2 μm). Máximo acople y formación de puentes cruzados de actina-miosina con consumo de ATP.</p>
                <p style="color: #222;"><b>Titina:</b> Longitud de reposo sin generar resistencia pasiva.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    with col_mic3:
        st.markdown(
            f"""
            <div style="background-color: #eafaf1; padding: 18px; border-radius: 8px; border: 1px solid #a3cfbb; color: #1a1a1a; line-height: 1.5;">
                <h4 style="color: #0f5132; margin-top: 0;">3. Posición Larga (0° Extensión)</h4>
                <p style="color: #222;"><b>Tensión Pasiva (Titina):</b> {larga_reposo} N<br><b>Tensión Activa:</b> {activa_larga} N<br><b>Tensión Total:</b> {larga_cvm} N</p>
                <p style="color: #222;"><b>Mecanismo de la Titina:</b> El sEMG en reposo marca <b>0 μV</b> (silencio bioeléctrico, sin gasto de ATP). El dinamómetro registra <b>{larga_reposo} N</b>.</p>
                <p style="color: #222;"><b>Explicación:</b> Resistencia mecánica pasiva del resorte molecular <b>Titina</b> y tejido conectivo (CEP) estirados.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# -------------------------------------------------------------------------------------------------
# MÓDULO 3: RESUMEN Y EXPORTACIÓN
# -------------------------------------------------------------------------------------------------
elif modulo.startswith("3."):
    st.header("📄 Resumen de Resultados para el Informe Técnico")
    st.markdown("Valores estructurados listos para ser adjuntados al informe técnico de laboratorio.")
    
    col_rep1, col_rep2 = st.columns(2)
    
    with col_rep1:
        st.markdown("#### Tabla 1: Reclutamiento Neuromuscular")
        df_rep_a = pd.DataFrame({
            "Intensidad (% CVM)": ["20%", "40%", "60%", "80%", "100%"],
            "Fuerza Dinamómetro (N)": [76.0, 152.0, 228.0, 304.0, 380.0],
            "sEMG RMS (μV)": [85.0, 190.0, 340.0, 580.0, 850.0],
            "Mecanismo Principal": [
                "Principio de Henneman (Fibras Tipo I)",
                "Principio de Henneman (Fibras Tipo I + IIa)",
                "Límite de reclutamiento espacial",
                "Rate Coding / Sumación temporal",
                "Máxima frecuencia de disparo (Tipo IIx)"
            ]
        })
        st.dataframe(df_rep_a, hide_index=True, use_container_width=True)
        
    with col_rep2:
        st.markdown("#### Tabla 2: Tensión-Longitud y Descomposición")
        df_rep_b = pd.DataFrame({
            "Posición / Ángulo": ["Corta (120°)", "Óptima (90°)", "Larga (0°)"],
            "Tensión Pasiva (N)": [0.0, 0.0, 110.0],
            "Tensión Activa (N)": [180.0, 320.0, 180.0],
            "Tensión Total Pico (N)": [180.0, 320.0, 290.0],
            "Origen Fisiológico": [
                "Solapamiento desfavorable de actina",
                "Máximo acople de puentes cruzados (L₀)",
                "Titina (Pasiva) + Puentes residuales (Activa)"
            ]
        })
        st.dataframe(df_rep_b, hide_index=True, use_container_width=True)
        
    st.success("✅ Datos listos para el informe final.")
