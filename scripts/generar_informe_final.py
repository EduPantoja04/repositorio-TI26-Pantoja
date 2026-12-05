"""Genera el informe final LI22 Tema 9 (Churn) en formato DOCX."""
from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

OUT = Path(__file__).resolve().parents[1] / "docs" / "informe_final_tema9.docx"
FECHA = date.today().strftime("%d/%m/%Y")


def set_normal(doc):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)


def p(doc, text, *, bold=False, italic=False, center=False, size=12):
    para = doc.add_paragraph()
    if center:
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = "Times New Roman"
    return para


def bullets(doc, items):
    for item in items:
        para = doc.add_paragraph(item, style="List Bullet")
        for run in para.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)


def main():
    doc = Document()
    set_normal(doc)

    # --- Portada ---
    for _ in range(2):
        doc.add_paragraph()
    p(doc, "UNIVERSIDAD DEL VALLE", bold=True, center=True, size=16)
    p(doc, "Ingeniería de Sistemas Informáticos", center=True)
    p(doc, "Tecnologías Emergentes I — LI22 Proyecto ML + Exposición", center=True)
    doc.add_paragraph()
    p(doc, "INFORME FINAL", bold=True, center=True, size=14)
    p(
        doc,
        "Escenario 9: Predicción de abandono de clientes (Churn)",
        bold=True,
        center=True,
        size=13,
    )
    doc.add_paragraph()
    p(doc, "Estudiante: Pantoja Fernandez Luis Eduardo", center=True)
    p(doc, "Dataset: Telecom customer (Kaggle — abhinav89)", center=True)
    p(doc, "Modelos: Naive Bayes | PCA | Deep Q-Network (DQN)", center=True)
    p(doc, f"Fecha: {FECHA}", center=True)
    doc.add_page_break()

    # --- Índice ---
    doc.add_heading("Índice", level=1)
    for item in [
        "1. Introducción",
        "2. Descripción del dataset",
        "3. Análisis exploratorio (EDA)",
        "4. Preprocesamiento",
        "5. Fundamentos teóricos y base matemática de los algoritmos",
        "6. Implementación",
        "7. Entrenamiento y evaluación",
        "8. Aprendizaje por refuerzo (entorno DQN)",
        "9. Análisis comparativo e interpretación",
        "10. Conclusiones, limitaciones y mejoras",
        "11. Referencias bibliográficas (APA)",
    ]:
        doc.add_paragraph(item)
    doc.add_page_break()

    # --- 1 ---
    doc.add_heading("1. Introducción", level=1)
    p(
        doc,
        "En telecomunicaciones, el abandono de clientes (churn) ocurre cuando una persona "
        "cancela el servicio o se cambia a otra empresa. Retener a un cliente suele costar "
        "menos que conseguir uno nuevo. Por eso es útil detectar a tiempo quién tiene riesgo "
        "de irse y decidir qué acción de retención conviene.",
    )
    p(
        doc,
        "Este trabajo corresponde al escenario 9 de la guía LI22. Se aplican tres enfoques "
        "de Machine Learning sobre un dataset público de clientes telecom:",
    )
    bullets(
        doc,
        [
            "Aprendizaje supervisado: Naive Bayes, para estimar si un cliente se va o se queda.",
            "Aprendizaje no supervisado: PCA, para resumir muchas variables de comportamiento.",
            "Aprendizaje por refuerzo: DQN, para simular decisiones de retención (descuento, promoción o atención).",
        ],
    )
    p(doc, "Objetivo general", bold=True)
    p(
        doc,
        "Construir un flujo completo de detección de riesgo, comprensión del comportamiento "
        "y decisión de retención, documentado de forma reproducible en un repositorio GitHub.",
    )
    p(doc, "Objetivos específicos", bold=True)
    bullets(
        doc,
        [
            "Explorar y justificar el dataset Telecom customer de Kaggle.",
            "Preparar los datos (nulos, codificación, escalado y partición train/test).",
            "Entrenar y evaluar Naive Bayes con matriz de confusión y F1-score.",
            "Aplicar PCA, reportar varianza explicada e interpretar componentes.",
            "Implementar un entorno simulado de retención y entrenar un agente DQN.",
            "Interpretar los tres enfoques de forma conjunta dentro del escenario de churn.",
        ],
    )

    # --- 2 ---
    doc.add_heading("2. Descripción del dataset", level=1)
    p(
        doc,
        "Fuente: Kaggle — abhinav89/telecom-customer "
        "(https://www.kaggle.com/datasets/abhinav89/telecom-customer). "
        "Archivo: Telecom_customer churn.csv. Licencia publicada en Kaggle: Unknown "
        "(se declara como limitación). El dataset fue reservado con el docente.",
    )
    p(doc, "Tamaño y tipos", bold=True)
    bullets(
        doc,
        [
            "100.000 filas (clientes) y 100 columnas.",
            "Aproximadamente 79 variables numéricas y 21 categóricas.",
            "Variable objetivo: churn (0 = permanece, 1 = abandona).",
            "Porcentaje de abandono observado: 49,56% (casi balanceado).",
        ],
    )
    p(doc, "Variables relevantes para el escenario 9", bold=True)
    bullets(
        doc,
        [
            "Antigüedad: months (meses de servicio), eqpdays (días con el equipo actual).",
            "Facturación: rev_Mean (ingreso/factura media), totmrc_Mean (cargo recurrente), ovrrev_Mean (excesos).",
            "Reclamos / atención: no existe una columna llamada “reclamos”; se usa el proxy custcare_Mean "
            "(y relacionadas cc_mou_Mean), que representa llamadas a atención al cliente.",
            "Uso y calidad: mou_Mean (minutos), totcalls, drop_vce_Mean (llamadas caídas), entre otras.",
        ],
    )
    p(doc, "Limitaciones del dataset", bold=True)
    bullets(
        doc,
        [
            "La ficha de Kaggle documenta pocas columnas; el diccionario completo se arma por grupos (uso, factura, atención, hogar).",
            "Hay valores nulos en 43 columnas.",
            "Algunas variables demográficas son sensibles; ethnic y flags kid* no se usaron como predictores principales.",
            "Customer_ID no se usa como predictor.",
        ],
    )

    # --- 3 ---
    doc.add_heading("3. Análisis exploratorio (EDA)", level=1)
    p(
        doc,
        "El análisis exploratorio se realizó en el notebook 01_EDA.ipynb. Se verificó que el "
        "dataset cumple los mínimos de LI22 (≥5.000 filas, ≥13 columnas, ≥10 numéricas y ≥3 categóricas).",
    )
    p(doc, "Hallazgos principales", bold=True)
    bullets(
        doc,
        [
            "El balance de churn está casi equilibrado (~50% / 50%). Aun así, la evaluación no se basa solo en accuracy.",
            "Existen nulos en 43 columnas; numbcars supera el 40% de vacíos.",
            "Boxplots de months, rev_Mean y custcare_Mean no muestran una diferencia enorme a simple vista entre quien se queda y quien se va.",
            "El mapa de correlación muestra relaciones fuertes entre variables de uso y facturación "
            "(por ejemplo rev_Mean con mou_Mean ≈ 0,71). Eso justifica PCA y debilita el supuesto de independencia de Naive Bayes.",
            "La correlación directa de muchas variables con churn es débil; no hay una sola columna “mágica”.",
        ],
    )
    p(
        doc,
        "Evidencias gráficas: distribución de churn, boxplots de variables clave y heatmap de correlación "
        "(incluidas también en la presentación).",
    )

    # --- 4 ---
    doc.add_heading("4. Preprocesamiento", level=1)
    p(
        doc,
        "El preprocesamiento se implementó en 02_preprocessing.ipynb (y se puede regenerar "
        "dentro de los notebooks 03, 04 y 06 si no existe el archivo joblib).",
    )
    p(doc, "Decisiones aplicadas", bold=True)
    bullets(
        doc,
        [
            "Se eliminaron: Customer_ID, ethnic, columnas kid* y columnas con ≥40% de nulos (numbcars).",
            "Imputación: mediana en numéricas y moda en categóricas (calculadas solo con train).",
            "Codificación: One-Hot de categóricas seleccionadas.",
            "Escalado: StandardScaler (necesario para PCA y útil para unificar escalas).",
            "Partición: 80% entrenamiento / 20% prueba, estratificada, random_state=42.",
            "No se usaron las 100 columnas en cada modelo: Naive Bayes usó un subconjunto; PCA un bloque numérico amplio; DQN un estado de 4 variables.",
        ],
    )
    p(doc, "Resumen de features", bold=True)
    bullets(
        doc,
        [
            "Naive Bayes: 13 numéricas + 8 categóricas (después del one-hot resultan más columnas).",
            "PCA: 52 variables numéricas de comportamiento (escaladas, sin etiqueta churn).",
            "DQN: months, rev_Mean, custcare_Mean, eqpdays.",
        ],
    )

    # --- 5 ---
    doc.add_heading("5. Fundamentos teóricos y base matemática de los algoritmos", level=1)

    doc.add_heading("5.1 Naive Bayes (supervisado)", level=2)
    p(
        doc,
        "Naive Bayes clasifica calculando qué clase es más probable dado un vector de características x. "
        "Se basa en el teorema de Bayes:",
    )
    p(doc, "P(y|x) = P(x|y) · P(y) / P(x)", italic=True, center=True)
    p(
        doc,
        "En la práctica se compara P(y|x) entre clases. El modelo “ingenuo” asume que, dada la clase y, "
        "las variables son independientes:",
    )
    p(doc, "P(x|y) ≈ P(x1|y) · P(x2|y) · … · P(xn|y)", italic=True, center=True)
    p(
        doc,
        "Con variables continuas se usa GaussianNB: cada P(xi|y) se modela con una campana de Gauss "
        "(media y varianza por clase). Función de decisión: elegir la clase y con mayor P(y|x). "
        "Limitación: en telecom muchas variables están correlacionadas, así que el supuesto no es perfecto; "
        "igual se usa porque es el algoritmo asignado y sirve como baseline interpretable.",
    )

    doc.add_heading("5.2 PCA (no supervisado)", level=2)
    p(
        doc,
        "PCA (Análisis de Componentes Principales) resume muchas variables numéricas en pocos ejes nuevos "
        "llamados componentes. No predice churn y no crea grupos de clientes. Busca direcciones donde los "
        "datos más se “estiran” (mayor varianza).",
    )
    p(
        doc,
        "De forma simple: se estandarizan las variables, se calcula cómo se relacionan entre sí y se obtienen "
        "nuevos ejes ordenados de mayor a menor importancia. La proporción de varianza del componente k es:",
    )
    p(doc, "varianza_explicada_k = λk / (λ1 + λ2 + … + λp)", italic=True, center=True)
    p(
        doc,
        "Criterio usado: elegir el menor número de componentes que acumulen al menos 90% de la varianza. "
        "La etiqueta churn NO entra al entrenamiento de PCA; solo se usa después para colorear gráficos.",
    )

    doc.add_heading("5.3 DQN (aprendizaje por refuerzo)", level=2)
    p(
        doc,
        "DQN (Deep Q-Network) enseña a un agente a tomar decisiones mediante prueba y error. "
        "No se entrena “directo” sobre el CSV: se construye un entorno simulado de retención.",
    )
    bullets(
        doc,
        [
            "Estado s: descripción del cliente (antigüedad, factura, atención, días de equipo).",
            "Acción a: no intervenir, descuento, promoción o atención personalizada.",
            "Recompensa r: +1 si permanece menos el costo de la oferta; −1 si abandona.",
            "El agente aprende una función Q(s,a) ≈ valor esperado de tomar la acción a en el estado s.",
        ],
    )
    p(
        doc,
        "Actualización tipo Bellman (idea de la función objetivo a minimizar con la red neuronal):",
    )
    p(
        doc,
        "L = ( r + γ · max_a' Q(s', a') − Q(s, a) )²",
        italic=True,
        center=True,
    )
    p(
        doc,
        "γ (gamma) descuenta el futuro. Se usa exploración ε-greedy: a veces prueba al azar y a veces "
        "elige la mejor acción conocida. Con el tiempo baja ε para explotar lo aprendido.",
    )

    # --- 6 ---
    doc.add_heading("6. Implementación", level=1)
    p(doc, "Librerías principales", bold=True)
    bullets(
        doc,
        [
            "pandas, numpy: manejo de datos.",
            "matplotlib, seaborn: gráficos.",
            "scikit-learn: train_test_split, imputers, OneHotEncoder, StandardScaler, GaussianNB, PCA, métricas.",
            "PyTorch: red neuronal del DQN.",
            "joblib: guardado opcional de matrices preprocesadas.",
        ],
    )
    p(doc, "Organización del código", bold=True)
    bullets(
        doc,
        [
            "01_EDA.ipynb — exploración.",
            "02_preprocessing.ipynb — limpieza y pipelines.",
            "03_supervised_model.ipynb — Naive Bayes.",
            "04_unsupervised_model.ipynb — PCA.",
            "05_reinforcement_learning.ipynb — entorno + DQN.",
            "06_model_comparison.ipynb — lectura conjunta.",
        ],
    )
    p(doc, "Hiperparámetros y decisiones", bold=True)
    bullets(
        doc,
        [
            "Partición estratificada 80/20, seed=42.",
            "GaussianNB con parámetros por defecto de scikit-learn.",
            "PCA con random_state=42; umbral de varianza acumulada 90%.",
            "DQN: red 4→64→64→4, Adam lr=1e-3, gamma=0.95, ε de 1.0 a 0.05, batch=64, 4000 episodios, target network cada 200 pasos.",
            "Costos de acciones DQN: nada=0.00, descuento=0.35, promo=0.25, atención=0.45 (para evitar que el agente siempre ofrezca descuentos).",
        ],
    )

    # --- 7 ---
    doc.add_heading("7. Entrenamiento y evaluación", level=1)
    doc.add_heading("7.1 Naive Bayes", level=2)
    p(
        doc,
        "Se entrenó GaussianNB sobre el set preprocesado y se evaluó en test (20.000 clientes).",
    )
    bullets(
        doc,
        [
            "Accuracy: 0,5453",
            "Precision: 0,5277",
            "Recall: 0,7851",
            "F1-score: 0,6312",
            "ROC-AUC: 0,5811",
            "Matriz de confusión [ [TN=3123, FP=6965], [FN=2130, TP=7782] ]",
        ],
    )
    p(
        doc,
        "Interpretación simple: el modelo detecta bastantes clientes que sí se van (recall alto), "
        "pero también marca erróneamente a muchos que se quedaban (falsos positivos). El AUC 0,58 "
        "indica un desempeño moderado, apenas por encima del azar (0,50). Se reporta como baseline "
        "del algoritmo asignado, no como el mejor modelo posible.",
    )

    doc.add_heading("7.2 PCA", level=2)
    bullets(
        doc,
        [
            "Variables de entrada: 52 numéricas estandarizadas.",
            "Componentes para ≥90% de varianza: 20 (varianza acumulada ≈ 0,905).",
            "PC1 explica ≈ 36,3% y PC2 ≈ 11,3% de la varianza.",
        ],
    )
    p(
        doc,
        "Las gráficas de varianza acumulada y la proyección PC1–PC2 (coloreada por churn solo para "
        "interpretación) se incluyen en la presentación. Frase clave: PCA reduce dimensionalidad; "
        "no clasifica ni genera clusters.",
    )

    # --- 8 ---
    doc.add_heading("8. Aprendizaje por refuerzo (entorno DQN)", level=1)
    p(doc, "Definición del entorno", bold=True)
    bullets(
        doc,
        [
            "Estados: months, rev_Mean, custcare_Mean, eqpdays (normalizados entre 0 y 1).",
            "Acciones: 0=no intervenir, 1=descuento, 2=promoción, 3=atención personalizada.",
            "Recompensa: si permanece → 1 − costo; si abandona → −1 (con pequeño ajuste por costo).",
            "Terminación: un paso por episodio (un cliente = una decisión).",
            "Calibración: el CSV aporta clientes reales para armar estados y una probabilidad base de abandono; la dinámica premio/castigo es simulada.",
        ],
    )
    p(doc, "Entrenamiento y evolución", bold=True)
    p(
        doc,
        "Se entrenó durante 4000 episodios con buffer de experiencias y red objetivo. "
        "La curva de recompensa media (ventana 100) muestra al inicio valores inestables o bajos "
        "y luego una estabilización hacia recompensas menos negativas / ligeramente positivas, "
        "señal de que el agente deja de decidir al azar y empieza a preferir acciones con mejor "
        "balance entre retención y costo. Evidencia gráfica: notebook 05 y diapositiva de DQN.",
    )

    # --- 9 ---
    doc.add_heading("9. Análisis comparativo e interpretación", level=1)
    p(
        doc,
        "Los tres enfoques no se comparan con una sola métrica porque responden preguntas distintas:",
    )
    bullets(
        doc,
        [
            "Naive Bayes → Detectar quién puede irse (clasificación; F1/matriz).",
            "PCA → Entender / resumir el comportamiento (varianza explicada).",
            "DQN → Decidir la acción de retención (recompensa en entorno simulado).",
        ],
    )
    p(
        doc,
        "Flujo propuesto para el escenario: Detectar → Entender → Actuar. "
        "Un área de retención podría usar Naive Bayes para priorizar llamadas, PCA para explicar "
        "perfiles de uso/factura/atención, y DQN para sugerir el tipo de oferta considerando su costo.",
    )

    # --- 10 ---
    doc.add_heading("10. Conclusiones, limitaciones y mejoras", level=1)
    p(doc, "Conclusiones", bold=True)
    bullets(
        doc,
        [
            "Se cumplió el escenario 9 con los tres algoritmos asignados sobre un dataset justificado y reservado.",
            "El preprocesamiento y la selección de subconjuntos de variables fueron necesarios por nulos, correlaciones y el tipo de cada modelo.",
            "Naive Bayes ofrece un detector de riesgo interpretable, con F1≈0,63 y AUC≈0,58.",
            "PCA reduce 52 variables a 20 componentes con ~90% de varianza, sin usar la etiqueta churn en el entrenamiento.",
            "DQN permite simular políticas de retención con costos explícitos y evidencia de aprendizaje en la curva de recompensa.",
        ],
    )
    p(doc, "Limitaciones", bold=True)
    bullets(
        doc,
        [
            "El supuesto de independencia de Naive Bayes es débil ante variables correlacionadas.",
            "El desempeño predictivo de NB es moderado.",
            "PCA pierde detalle al comprimir información y no predice abandono por sí solo.",
            "El entorno DQN es una simulación académica, no un call center real.",
            "Licencia del dataset marcada como Unknown en Kaggle.",
        ],
    )
    p(doc, "Mejoras futuras", bold=True)
    bullets(
        doc,
        [
            "Ajustar el umbral de decisión de Naive Bayes según costo de negocio.",
            "Aumentar episodios y afinar costos/recompensas del DQN.",
            "Probar validación cruzada y comparación con otro clasificador solo como referencia (sin sustituir el modelo asignado).",
            "Enriquecer el diccionario de variables con documentación Cell2Cell/Duke.",
        ],
    )

    # --- 11 ---
    doc.add_heading("11. Referencias bibliográficas (APA)", level=1)
    refs = [
        "Géron, A. (2019). Hands-on machine learning with Scikit-Learn, Keras, and TensorFlow "
        "(2nd ed.). O’Reilly Media.",
        "James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). An introduction to statistical "
        "learning: With applications in R (2nd ed.). Springer.",
        "Sutton, R. S., & Barto, A. G. (2018). Reinforcement learning: An introduction (2nd ed.). "
        "MIT Press.",
        "Abhinav89. (n.d.). Telecom customer [Data set]. Kaggle. "
        "https://www.kaggle.com/datasets/abhinav89/telecom-customer",
        "Universidad del Valle. (n.d.). LI22 — Proyecto ML + exposición [Documento de asignatura]. "
        "Tecnologías Emergentes I.",
    ]
    for ref in refs:
        para = doc.add_paragraph(ref)
        para.paragraph_format.first_line_indent = Cm(-1.25)
        para.paragraph_format.left_indent = Cm(1.25)

    doc.add_paragraph()
    p(
        doc,
        "Nota: Las tres primeras referencias son libros (requisito mínimo APA de la guía). "
        "Las dos últimas documentan dataset y enunciado del proyecto.",
        italic=True,
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print("OK", OUT, "bytes", OUT.stat().st_size)


if __name__ == "__main__":
    main()
