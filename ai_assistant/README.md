# RappiPlus AI Business Insights

Asistente de inteligencia artificial local diseñado para consultar e interpretar los resultados del proyecto de análisis de datos RappiPlus.

## Descripción

Esta aplicación permite consultar información del negocio mediante lenguaje natural. Utiliza un modelo de lenguaje ejecutado localmente para responder preguntas sobre rentabilidad, marketing, conversión, retención y experimentación A/B.

Los indicadores se basan en los resultados previamente obtenidos en el análisis de datos de RappiPlus.

## Tecnologías utilizadas

- Python
- Streamlit
- Ollama
- Qwen 2.5 3B
- Pandas
- JSON

## Funcionalidades

- Visualización de indicadores clave del negocio.
- Análisis de inversión por canal de marketing.
- Consulta del funnel de conversión.
- Visualización de retención por cohortes.
- Interpretación de resultados de experimentos A/B.
- Asistente conversacional mediante inteligencia artificial.
- Cálculo de indicadores financieros mediante Python.

## Arquitectura

1. `metrics.json`: contiene los indicadores y resultados del análisis.
2. `app.py`: desarrolla la interfaz, visualizaciones y lógica del asistente.
3. Ollama: ejecuta localmente el modelo Qwen 2.5 3B.
4. Streamlit: permite interactuar con la aplicación desde el navegador.

## Instalación y ejecución

### 1. Instalar dependencias

```bash
pip install -r requirements.txt