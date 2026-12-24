# RappiPlus | Data Analytics & AI Business Intelligence

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![SQL](https://img.shields.io/badge/SQL-Analysis-orange?logo=postgresql)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)
![Qwen](https://img.shields.io/badge/Qwen-2.5%203B-purple)

**Proyecto integral de análisis de datos, inteligencia de negocios e inteligencia artificial aplicado a una empresa ficticia de comercio electrónico.**

Este repositorio reúne dos componentes complementarios:

1. **Análisis de datos y Business Intelligence:** limpieza, transformación, análisis exploratorio, métricas de negocio, consultas SQL y dashboard interactivo en Power BI.
2. **Aplicación de inteligencia artificial:** asistente empresarial desarrollado con Python y Streamlit, conectado localmente a Ollama y al modelo Qwen 2.5 3B para interpretar los indicadores del proyecto y responder preguntas de negocio.

---

## 1. Descripción del proyecto

RappiPlus es un proyecto de análisis de datos enfocado en comprender el desempeño comercial de una empresa de comercio electrónico.

El objetivo principal es transformar datos operativos, comerciales y de marketing en información útil para la toma de decisiones.

El proyecto aborda preguntas relacionadas con:

- ¿Cuál es el beneficio calculado y qué proporción representa sobre los ingresos?
- ¿Qué canales concentran la mayor inversión en marketing?
- ¿En qué etapa del proceso de compra se presenta la mayor caída?
- ¿Cómo evoluciona la retención de clientes?
- ¿La nueva interfaz mejoró significativamente la conversión?
- ¿Cómo puede utilizarse inteligencia artificial para consultar e interpretar los resultados?

## 2. Objetivos

- Limpiar y preparar conjuntos de datos para su análisis.
- Analizar ingresos, costos, marketing y rentabilidad.
- Evaluar el comportamiento de los usuarios durante el proceso de compra.
- Analizar la retención de clientes mediante cohortes.
- Interpretar los resultados de un experimento A/B.
- Construir un dashboard ejecutivo en Power BI.
- Desarrollar un asistente de inteligencia artificial que permita consultar los principales resultados mediante lenguaje natural.

## 3. Herramientas y tecnologías

| Tecnología | Aplicación |
|---|---|
| Python | Limpieza, transformación y análisis de datos |
| Pandas | Manipulación y procesamiento de datos |
| SQL | Consultas y análisis de información |
| Jupyter Notebook | Desarrollo y documentación del análisis |
| Power BI | Visualización y dashboard ejecutivo |
| Streamlit | Desarrollo de la aplicación web local |
| Ollama | Ejecución local del modelo de inteligencia artificial |
| Qwen 2.5 3B | Modelo de lenguaje utilizado por el asistente |
| Requests | Comunicación HTTP con Ollama |
| JSON | Almacenamiento y suministro de métricas al asistente |
| Git y GitHub | Control de versiones y documentación del proyecto |

---

# PARTE I. ANÁLISIS DE DATOS Y BUSINESS INTELLIGENCE

## 4. Proceso de análisis

El proyecto se desarrolló mediante un flujo de trabajo que comprende las siguientes etapas:

### 4.1. Exploración y limpieza de datos

Se realizó una revisión de los conjuntos de datos para identificar problemas de calidad, valores faltantes, duplicados, inconsistencias y tipos de datos.

Posteriormente, se aplicaron procesos de limpieza y transformación utilizando Python y Pandas.

### 4.2. Análisis de ingresos, costos y beneficio calculado

Se evaluó el desempeño económico de RappiPlus mediante la comparación de ingresos, costos de productos y gastos de marketing.

Principales resultados:

| Indicador | Resultado |
|---|---:|
| Ingresos totales | 51,966,981.56 |
| Costos de productos | 43,124,069.01 |
| Inversión en marketing | 2,871,843.53 |
| Beneficio calculado | 5,971,069.02 |
| Margen sobre ingresos | 11.49% |

**Nota metodológica:** el beneficio calculado corresponde a los ingresos menos los costos de productos y la inversión en marketing considerados en el análisis. No debe interpretarse como beneficio neto contable, ya que no se dispone de información completa sobre gastos operativos, financieros e impuestos.

### 4.3. Análisis de marketing

Se analizó la distribución de la inversión entre los diferentes canales de marketing.

El canal Social registró la mayor inversión individual, con 918,043.21.

A partir de los datos disponibles se identificaron oportunidades para revisar la distribución del presupuesto. Sin embargo, no se calcularon indicadores de ROI por canal, porque no se dispone de información sobre ingresos atribuidos a cada uno.

### 4.4. Análisis del embudo de conversión

Se estudiaron los eventos del proceso de compra para identificar las transiciones con mayor pérdida de usuarios.

Entre los resultados se identificó una caída entre los eventos `begin_checkout` y `add_payment_info`.

La tasa de avance calculada entre los conteos agregados fue de 86.71%, equivalente a una diferencia del 13.29%.

**Nota metodológica:** los resultados se calcularon utilizando conteos de usuarios únicos por evento. Por lo tanto, representan una comparación agregada y no permiten afirmar que se haya seguido individualmente a los mismos usuarios a través de todo el proceso.

### 4.5. Análisis de retención por cohortes

Se realizó un análisis de cohortes para estudiar la evolución de la retención de clientes a lo largo del tiempo.

Este análisis permite observar patrones de recurrencia, identificar cambios en el comportamiento de los usuarios y generar oportunidades para diseñar estrategias de fidelización.

### 4.6. Experimento A/B

Se evaluó el desempeño de una nueva interfaz mediante la comparación de los grupos de control y tratamiento.

| Indicador | Resultado |
|---|---:|
| Conversión del grupo de control | 15.69% |
| Conversión del grupo de tratamiento | 16.29% |
| Valor p | 0.4161 |
| Nivel de significancia | 0.05 |

Aunque el grupo de tratamiento presentó una conversión ligeramente superior, el valor p fue mayor que el nivel de significancia establecido.

**Conclusión:** no existe evidencia estadística suficiente para afirmar que la nueva interfaz mejoró la conversión.

## 5. Dashboard ejecutivo en Power BI

Se desarrolló un dashboard para presentar los principales indicadores del negocio y facilitar la interpretación de los resultados.

El dashboard integra información sobre:

- Indicadores generales del negocio.
- Ingresos, costos y beneficio calculado.
- Desempeño de los canales de marketing.
- Comportamiento del embudo de conversión.
- Retención de clientes.
- Resultados del experimento A/B.

### Vista general del dashboard

![Dashboard ejecutivo de RappiPlus](./overview-ejecutivo.png)

### Detalle del dashboard

![Detalle del dashboard de RappiPlus](./detalle-dashboard.png)

## 6. Notebook de análisis

El análisis completo, incluyendo la exploración, limpieza, transformación y evaluación de los datos, se encuentra documentado en el siguiente notebook:

**[Consultar notebook de análisis en GitHub](./RappiPlus_Analisis.ipynb)**

---

# PARTE II. APLICACIÓN DE INTELIGENCIA ARTIFICIAL

## 7. RappiPlus AI Business Insights

Como extensión del proyecto de análisis de datos, se desarrolló una aplicación que incorpora un asistente de inteligencia artificial para facilitar la consulta e interpretación de los indicadores del negocio.

La aplicación permite explorar los resultados del proyecto mediante una interfaz desarrollada en Streamlit y realizar preguntas en lenguaje natural.

El asistente utiliza el modelo **Qwen 2.5 3B**, ejecutado localmente mediante **Ollama**.

No depende de una API comercial externa para generar las respuestas: el modelo se ejecuta en el equipo donde se inicia la aplicación.

## 8. Funcionalidades de la aplicación

### 8.1. Dashboard de indicadores

La aplicación presenta los principales KPIs del proyecto mediante tarjetas e indicadores visuales.

![Dashboard de la aplicación RappiPlus AI](./images/rappiplus-ai-dashboard.png)

### 8.2. Asistente conversacional con IA

Permite realizar preguntas sobre los resultados del análisis y recibir respuestas en lenguaje natural.

Incluye preguntas sugeridas e historial de conversación.

![Asistente de inteligencia artificial](./images/rappiplus-ai-assistant.png)

### 8.3. Interpretación de resultados financieros

El asistente puede explicar los ingresos, costos, beneficio calculado y margen, teniendo en cuenta las limitaciones de los datos disponibles.

![Análisis de beneficio y rentabilidad](./images/rappiplus-ai-profitability.png)

### 8.4. Interpretación del embudo de conversión

Permite consultar las tasas de avance y las diferencias entre eventos, evitando presentar los conteos agregados como un seguimiento individual de usuarios.

![Análisis del embudo de conversión](./images/rappiplus-ai-funnel.png)

### 8.5. Interpretación del experimento A/B

El asistente explica los resultados del experimento, las diferencias de conversión y el significado del valor p.

![Interpretación del experimento A/B](./images/rappiplus-ai-ab-test.png)

## 9. Arquitectura y funcionamiento de la inteligencia artificial

La aplicación utiliza una arquitectura local que conecta la interfaz de Streamlit con un modelo de lenguaje ejecutado mediante Ollama.

### 9.1. Componentes principales

| Componente | Función |
|---|---|
| Streamlit | Interfaz de usuario y presentación de resultados |
| Python | Lógica de la aplicación y procesamiento de solicitudes |
| metrics.json | Almacenamiento de los indicadores utilizados como contexto |
| System prompt | Instrucciones y reglas para orientar las respuestas del modelo |
| Ollama | Servidor local que administra y ejecuta el modelo |
| Qwen 2.5 3B | Modelo de lenguaje que interpreta las preguntas y genera respuestas |
| Requests | Comunicación entre Python y la API local de Ollama |

### 9.2. Flujo de funcionamiento

El funcionamiento de la aplicación sigue este proceso:

1. El usuario ingresa una pregunta desde la interfaz de Streamlit.
2. Python recibe la consulta y prepara el contexto del proyecto.
3. La aplicación incorpora los indicadores almacenados en `metrics.json`.
4. Se construye el mensaje para el modelo utilizando el contexto y las instrucciones del system prompt.
5. Python envía la solicitud mediante HTTP a la API local de Ollama.
6. Ollama procesa la consulta utilizando Qwen 2.5 3B.
7. El modelo genera una respuesta.
8. Streamlit presenta la respuesta al usuario.

### 9.3. Diagrama de arquitectura

```mermaid
flowchart TD
    A[Usuario] --> B[Interfaz Streamlit]
    B --> C[Aplicación Python]
    C --> D[metrics.json]
    C --> E[System Prompt]
    D --> C
    E --> C
    C --> F[API local de Ollama]
    F --> G[Modelo Qwen 2.5 3B]
    G --> F
    F --> C
    C --> B
    B --> H[Respuesta al usuario]
```

## 10. Control de respuestas y contexto de negocio

Uno de los aspectos importantes del desarrollo fue establecer instrucciones específicas para orientar las respuestas del modelo y reducir interpretaciones incorrectas de los resultados.

El system prompt incorpora reglas relacionadas con:

- Utilizar los indicadores proporcionados como fuente de contexto.
- No inventar cifras ni atribuir resultados que no estén respaldados por los datos.
- Diferenciar los resultados observados de las hipótesis y recomendaciones.
- No calcular ROI por canal cuando no existe información de ingresos atribuidos.
- No interpretar el beneficio calculado como beneficio neto contable.
- Explicar correctamente el significado del valor p en el experimento A/B.
- Evitar presentar las comparaciones agregadas del embudo como seguimiento individual de usuarios.
- Reconocer las limitaciones de la información disponible.

Estas instrucciones buscan mejorar la consistencia y pertinencia de las respuestas. No garantizan que el modelo esté completamente libre de errores, por lo que sus respuestas deben contrastarse con los resultados originales cuando se utilicen para tomar decisiones.

## 11. Instalación y ejecución local

La aplicación está diseñada para ejecutarse localmente en un equipo que tenga Python y Ollama instalados.

### Requisitos

- Python 3.10 o superior.
- Ollama instalado.
- Modelo Qwen 2.5 3B descargado.
- Dependencias de Python especificadas en `requirements.txt`.

### Paso 1. Instalar Ollama

Descargar e instalar Ollama desde:

https://ollama.com/

### Paso 2. Descargar el modelo

Abrir una terminal y ejecutar:

```bash
ollama pull qwen2.5:3b
```

Verificar que el modelo esté instalado:

```bash
ollama list
```

### Paso 3. Instalar dependencias

Clonar el repositorio:

```bash
git clone https://github.com/nicsebm-bit/rappiplus-analisis-de-datos.git
```

Entrar a la carpeta de la aplicación:

```bash
cd rappiplus-analisis-de-datos/ai_assistant
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

### Paso 4. Ejecutar la aplicación

Ejecutar:

```bash
streamlit run app.py
```

Streamlit abrirá la aplicación en el navegador.

**Importante:** Ollama debe estar instalado y ejecutándose localmente para que el asistente pueda comunicarse con el modelo Qwen.

## 12. Estructura del repositorio

```text
rappiplus-analisis-de-datos/
│
├── ai_assistant/
│   ├── app.py
│   ├── metrics.json
│   ├── requirements.txt
│   └── README.md
│
├── images/
│   ├── rappiplus-ai-dashboard.png
│   ├── rappiplus-ai-assistant.png
│   ├── rappiplus-ai-profitability.png
│   ├── rappiplus-ai-funnel.png
│   └── rappiplus-ai-ab-test.png
│
├── RappiPlus_Analisis.ipynb
├── proyecto_final.pbix
├── catalog_clean.csv
├── marketing_clean.csv
├── orders_clean.csv
├── overview-ejecutivo.png
├── detalle-dashboard.png
├── .gitignore
└── README.md
```

## 13. Limitaciones y consideraciones técnicas

- La aplicación de inteligencia artificial se ejecuta localmente y no cuenta con una demo pública interactiva alojada en internet.
- Para ejecutarla es necesario instalar Python, Ollama y el modelo Qwen 2.5 3B.
- El asistente utiliza los indicadores suministrados mediante `metrics.json` como contexto; no realiza una consulta directa a una base de datos en tiempo real.
- La calidad de las respuestas depende del contexto suministrado y de las capacidades del modelo.
- Las respuestas generadas por IA deben interpretarse considerando las limitaciones metodológicas del análisis original.

---

# 14. Conclusiones y aprendizajes

El proyecto RappiPlus integra diferentes etapas del trabajo de un analista de datos, desde la preparación de la información hasta la comunicación de resultados y el desarrollo de una solución basada en inteligencia artificial.

Entre los principales aprendizajes se encuentran:

- Preparación y transformación de datos con Python y Pandas.
- Análisis de indicadores comerciales y financieros.
- Aplicación de SQL para consultas y análisis.
- Análisis de comportamiento de usuarios, conversión y retención.
- Interpretación estadística de experimentos A/B.
- Construcción de dashboards ejecutivos en Power BI.
- Integración de modelos de lenguaje mediante Ollama.
- Desarrollo de interfaces interactivas con Streamlit.
- Diseño de instrucciones para orientar las respuestas de modelos de inteligencia artificial.
- Comunicación de resultados y reconocimiento de limitaciones metodológicas.

**El resultado es un proyecto que conecta análisis de datos, Business Intelligence e inteligencia artificial para convertir información empresarial en conocimiento útil para la toma de decisiones.**

---

## 15. Autor

Proyecto desarrollado como parte del programa de formación en análisis de datos de TripleTen.

**Repositorio:** [RappiPlus - Data Analytics & AI Business Intelligence](https://github.com/nicsebm-bit/rappiplus-analisis-de-datos)