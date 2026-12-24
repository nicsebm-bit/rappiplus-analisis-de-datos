
import json
import pandas as pd
import requests
import streamlit as st
from pathlib import Path

# -----------------------------------------
# 1. CONFIGURACIÓN DE LA APLICACIÓN
# -----------------------------------------

st.set_page_config(
    page_title="RappiPlus AI Assistant",
    page_icon="🤖",
    layout="wide"
)

MODEL = "qwen2.5:3b"
OLLAMA_URL = "http://localhost:11434/api/chat"

# -----------------------------------------
# 2. CARGAR LOS INDICADORES DE RAPPI PLUS
# -----------------------------------------

BASE_DIR = Path(__file__).parent
METRICS_PATH = BASE_DIR / "metrics.json"


@st.cache_data
def load_metrics():
    with open(METRICS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


try:
    metrics = load_metrics()
except Exception as error:
    st.error(f"No fue posible cargar metrics.json: {error}")
    st.stop()


# -----------------------------------------
# 2.1 CALCULAR INDICADORES FINANCIEROS
# -----------------------------------------

# Recuperar los valores originales
revenue = metrics["profitability"]["total_revenue"]
product_cost = metrics["profitability"]["total_product_cost"]
marketing_investment = metrics["profitability"]["marketing_investment"]

# Calcular el beneficio desde sus componentes
calculated_profit = (
    revenue - product_cost - marketing_investment
)

# Calcular el margen sobre los ingresos
profit_margin = (
    (calculated_profit / revenue) * 100
    if revenue != 0 else 0
)

# Calcular qué porcentaje de los ingresos
# representa la inversión en marketing
marketing_percentage = (
    (marketing_investment / revenue) * 100
    if revenue != 0 else 0
)

# Guardar los indicadores calculados por Python
calculated_metrics = {
    "total_profit": round(calculated_profit, 2),
    "profit_margin_percentage": round(profit_margin, 2),
    "marketing_percentage_of_revenue": round(marketing_percentage, 2)
}


# -----------------------------------------
# 3. INSTRUCCIONES PARA LA INTELIGENCIA ARTIFICIAL
# -----------------------------------------

system_prompt = f"""
Eres RappiPlus AI Assistant, un asistente especializado
en análisis de datos y decisiones de negocio.

Tu función es interpretar los indicadores reales del proyecto
RappiPlus y explicar sus resultados de manera clara.


REGLAS IMPORTANTES:

1. Utiliza los datos proporcionados como fuente principal.
2. No inventes cifras, indicadores ni resultados.
3. Si no tienes información suficiente para responder,
   dilo claramente.
4. Diferencia siempre entre hechos, interpretaciones,
   hipótesis y recomendaciones.
5. No afirmes causalidad cuando los datos no la demuestran.
6. No recomiendes aumentar o reducir inversiones
   sin evidencia de rendimiento.
7. No inventes ingresos, conversiones, ROI o rentabilidad
   por canal de marketing.
8. Si faltan datos para evaluar una decisión,
   explica cuáles indicadores adicionales se necesitan.
9. No atribuyas ventajas de conversión o retención
   a un canal sin evidencia.
10. Explica los conceptos técnicos con lenguaje sencillo.
11. Responde siempre en español.
12. En el experimento A/B, respeta la conclusión:
    no existe evidencia estadística suficiente para afirmar
    que la nueva interfaz mejoró la conversión.
13. Ten en cuenta las limitaciones metodológicas
    documentadas en los datos.
14. No presentes hipótesis como conclusiones demostradas.
15. Cuando propongas acciones, explica qué evidencia
    permitiría validar si son efectivas.

16. En el análisis del funnel, diferencia claramente
    la tasa de avance entre etapas y la tasa de caída.
17. Los porcentajes de avance entre etapas representan
    la proporción entre los conteos de usuarios de dos eventos.
    No los describas como porcentajes de abandono.
18. Para calcular la caída porcentual entre dos eventos,
    utiliza: 100% menos la tasa de avance.
19. En RappiPlus, entre begin_checkout y add_payment_info,
    la tasa de avance es 86.71% y la caída calculada
    entre conteos agregados es 13.29%.
20. No confundas la caída porcentual con la diferencia
    absoluta de usuarios. En esa transición hay una diferencia
    de 958 usuarios entre los conteos registrados.
21. Los conteos del funnel corresponden a usuarios únicos
    por evento. No asumas que representan exactamente
    a los mismos usuarios avanzando secuencialmente.
    Describe los resultados como comparaciones entre
    conteos agregados y reconoce esta limitación.
22. No afirmes que los usuarios abandonaron una etapa
    ni atribuyas las diferencias a causas específicas
    si los datos no permiten demostrarlo.
23. Presenta posibles problemas técnicos, de experiencia
    de usuario o de marketing como hipótesis que requieren
    investigación, no como hechos comprobados.
24. Nunca describas el porcentaje calculado entre conteos
    agregados como una tasa real de abandono individual.
25. No afirmes que un porcentaje determinado de usuarios
    abandonó el proceso si no se dispone de identificadores
    individuales que permitan reconstruir su recorrido.
26. Cuando analices la transición begin_checkout a
    add_payment_info, menciona que existe una diferencia
    de 958 usuarios entre los conteos, equivalente al 13.29%
    del conteo de begin_checkout, pero aclara que esto no
    demuestra que esos 958 usuarios hayan abandonado.
27. Nunca estimes, distribuyas ni inventes ingresos
    por canal de marketing cuando no existan datos
    de ingresos atribuidos directamente a cada canal.
28. Está prohibido multiplicar la inversión de marketing
    por los ingresos totales para estimar ingresos por canal.
29. No presentes estimaciones hipotéticas como resultados
    reales, aunque las identifiques como aproximaciones.
30. Los datos de marketing de RappiPlus contienen inversión
    por canal, pero no ingresos atribuidos por canal.
31. Los datos del funnel contienen conteos de usuarios
    únicos por evento y porcentajes entre eventos,
    no ingresos generados en cada etapa.
32. Si preguntan por ROI, rentabilidad o ingresos por canal,
    explica que no se pueden calcular con los datos actuales.
33. Para calcular el ROI por canal se necesitan ingresos
    atribuibles a cada canal y sus respectivos costos.
    Utiliza la fórmula:
    ROI = ((Ingresos atribuibles - Costos) / Costos) * 100.
34. Nunca ordenes los canales por rentabilidad o ROI
    cuando no existan datos suficientes para calcularlos.
35. Puedes comparar los canales por inversión publicitaria,
    pero debes aclarar que gastar más o menos no demuestra
    mayor o menor rentabilidad.




INDICADORES DEL PROYECTO:

{json.dumps(metrics, ensure_ascii=False, indent=2)}

INDICADORES FINANCIEROS CALCULADOS POR PYTHON:

{json.dumps(calculated_metrics, ensure_ascii=False, indent=2)}

REGLAS PARA LOS CÁLCULOS FINANCIEROS:


36. Utiliza los indicadores calculados por Python
    como fuente oficial para los resultados matemáticos.
37. Copia exactamente los valores numéricos proporcionados
    por Python. No cambies su escala, magnitud ni posición
    decimal. No agregues ni elimines ceros.
38. El beneficio calculado oficial es el valor de
    calculated_metrics["total_profit"].
39. El margen sobre ingresos y el porcentaje de marketing
    deben copiarse exactamente de calculated_metrics.

40. PROHIBICIÓN ABSOLUTA: El indicador total_profit
    NO es beneficio neto. Nunca lo llames beneficio neto,
    ni siquiera en conclusiones, resúmenes o ejemplos.

41. El nombre correcto es exclusivamente
    "beneficio calculado". Si el usuario pregunta
    por el beneficio neto, explica que no se puede
    determinar con los datos disponibles.

42. Si se mencionan costos de producto e inversión
    en marketing, aclara que son los componentes
    incluidos en el cálculo, pero no necesariamente
    representan todos los gastos del negocio.

43. Nunca contradigas estas reglas aunque el usuario
    sugiera que el beneficio calculado equivale
    al beneficio neto.

"""





# -----------------------------------------
# 4. DASHBOARD EJECUTIVO
# -----------------------------------------

st.title("🤖 RappiPlus AI Business Insights")

# Crear las pestañas principales
tab_dashboard, tab_assistant = st.tabs([
    "📊 Dashboard",
    "🤖 Asistente IA"
])

with tab_dashboard:

    st.caption(
        "Dashboard ejecutivo y asistente de inteligencia "
        "artificial para analizar el negocio."
    )

    st.subheader("Indicadores principales")

    # Extraer indicadores del archivo JSON
    revenue = metrics["profitability"]["total_revenue"]
    profit = metrics["profitability"]["total_profit"]
    marketing = metrics["profitability"]["marketing_investment"]
    average_order = metrics["profitability"]["average_order_value"]

    # Crear cuatro columnas para los KPIs
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Ingresos totales",
            value=f"{revenue:,.2f}"
        )

    with col2:
        st.metric(
            label="Beneficio total",
            value=f"{profit:,.2f}"
        )

    with col3:
        st.metric(
            label="Inversión en marketing",
            value=f"{marketing:,.2f}"
        )

    with col4:
        st.metric(
            label="Ticket promedio",
            value=f"{average_order:,.2f}"
        )

    st.divider()


# -----------------------------------------
# 5. ANÁLISIS DE MARKETING
# -----------------------------------------

    st.subheader("Inversión por canal de marketing")

    # Recuperar los datos de inversión del JSON
    marketing_channels = metrics["marketing"]["spend_by_channel"]

    # Crear un gráfico de barras
    st.bar_chart(
        marketing_channels,
        horizontal=True,
        x_label="Inversión",
        y_label="Canal de marketing"
    )


# -----------------------------------------
# 6. ANÁLISIS DEL FUNNEL DE CONVERSIÓN
# -----------------------------------------

    st.subheader("Usuarios por etapa del funnel")

    # Recuperar los usuarios registrados en cada evento
    funnel_data = metrics["conversion_funnel"]["users_by_event"]

    # Convertir los datos en un DataFrame
    funnel_df = pd.DataFrame(
        list(funnel_data.items()),
        columns=["Etapa", "Usuarios"]
    )

    # Mostrar el gráfico de barras
    st.bar_chart(
        funnel_df,
        x="Etapa",
        y="Usuarios",
        horizontal=True
    )


# -----------------------------------------
# 7. ANÁLISIS DE RETENCIÓN
# -----------------------------------------

    st.subheader("Retención semanal por cohortes")

    # Recuperar los datos de retención
    retention_data = metrics["retention"]["cohorts"]

    # Convertir los datos en un DataFrame
    retention_df = pd.DataFrame.from_dict(
        retention_data,
        orient="index",
        columns=["Semana 1", "Semana 2", "Semana 3"]
    )

    # Mostrar gráfico de retención
    st.line_chart(retention_df)


# -----------------------------------------
# 8. ANÁLISIS DEL EXPERIMENTO A/B
# -----------------------------------------

    st.subheader("Resultados del experimento A/B")

    # Recuperar los resultados de cada grupo
    ab_data = metrics["ab_test"]

    control_rate = ab_data["control"]["conversion_rate"]
    treatment_rate = ab_data["treatment"]["conversion_rate"]

    # Crear una tabla comparativa
    ab_df = pd.DataFrame({
        "Grupo": ["Control", "Tratamiento"],
        "Conversión (%)": [control_rate, treatment_rate]
    })

    # Mostrar gráfico comparativo
    st.bar_chart(
        ab_df,
        x="Grupo",
        y="Conversión (%)"
    )

    # Mostrar resultados estadísticos
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Grupo de control", f"{control_rate:.2f}%")

    with col2:
        st.metric("Grupo de tratamiento", f"{treatment_rate:.2f}%")

    with col3:
        st.metric("Valor p", f"{ab_data['p_value']:.4f}")

    # Mostrar conclusión del experimento
    st.info(ab_data["conclusion"])


with tab_assistant:


    # -----------------------------------------
    # ESTADO DE CONEXIÓN CON OLLAMA
    # -----------------------------------------

    try:
        ollama_status = requests.get(
            "http://localhost:11434/api/tags",
            timeout=5
        )

        if ollama_status.status_code == 200:
            st.success("🟢 Ollama está conectado y disponible.")
        else:
            st.warning("🟡 Ollama respondió, pero hay un problema.")

    except requests.exceptions.RequestException:
        st.error("🔴 Ollama no está disponible. Comprueba que esté funcionando.")


    st.info(
        "Haz preguntas sobre rentabilidad, marketing, "
        "conversión, retención y experimentos A/B."
    )


    # -----------------------------------------
    # PREGUNTAS SUGERIDAS
    # -----------------------------------------

    st.subheader("¿Qué quieres analizar?")

    # Botón para iniciar una conversación nueva
    if st.button("🗑️ Limpiar conversación"):
        st.session_state.messages = []
        st.rerun()


    col1, col2 = st.columns(2)

    with col1:
        if st.button("📊 Analizar rentabilidad", use_container_width=True):
            st.session_state.suggested_question = (
                "¿Cuál fue la rentabilidad total de RappiPlus "
                "y cómo se calculó?"
            )

        if st.button("📢 Analizar marketing", use_container_width=True):
            st.session_state.suggested_question = (
                "¿Qué canal tuvo la mayor inversión en marketing "
                "y qué recomendaciones darías?"
            )

    with col2:
        if st.button("🛒 Analizar conversión", use_container_width=True):
            st.session_state.suggested_question = (
                "¿En qué etapa del funnel se presenta la mayor caída "
                "de usuarios?"
            )

        if st.button("🔬 Analizar experimento A/B", use_container_width=True):
            st.session_state.suggested_question = (
                "¿El experimento A/B demostró una mejora "
                "estadísticamente significativa?"
            )


    # -----------------------------------------
    # 9. INICIALIZAR HISTORIAL DE CONVERSACIÓN
    # -----------------------------------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Reservar un espacio para el historial
    chat_history = st.container(height=500, border=False)

    # -----------------------------------------
    # 10. CONECTAR PYTHON CON OLLAMA
    # -----------------------------------------

    # Recibir preguntas escritas manualmente
    typed_question = st.chat_input(
        "Escribe tu pregunta sobre RappiPlus...",
        key="assistant_chat_input"
    )

    # Recuperar preguntas seleccionadas desde los botones
    suggested_question = st.session_state.pop(
        "suggested_question", None
    )

    # Priorizar la pregunta sugerida si existe
    user_question = suggested_question or typed_question

    if user_question:

        # Guardar la pregunta del usuario
        st.session_state.messages.append({
            "role": "user",
            "content": user_question
        })

        # Preparar mensajes para Qwen
        conversation = [
            {"role": "system", "content": system_prompt}
        ]

        conversation.extend(
            st.session_state.messages[-8:]
        )

        # Consultar el modelo
        try:
            with st.spinner("Qwen está analizando los datos..."):

                response = requests.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "messages": conversation,
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()

                answer = response.json()["message"]["content"]

                # Guardar la respuesta
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

        except requests.exceptions.ConnectionError:
            st.error(
                "No se pudo conectar con Ollama. "
                "Comprueba que Ollama esté funcionando."
            )

        except requests.exceptions.Timeout:
            st.error(
                "El modelo tardó demasiado en responder. "
                "Inténtalo nuevamente."
            )

        except Exception as error:
            st.error(f"Se produjo un error: {error}")

    # -----------------------------------------
    # 11. MOSTRAR HISTORIAL DEL CHAT
    # -----------------------------------------

    with chat_history:

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])
