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
