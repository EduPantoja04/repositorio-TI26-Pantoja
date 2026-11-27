# Plan de desarrollo — Tema 9: Predicción de abandono de clientes (Churn)

**Materia:** Tecnologías Emergentes I (LI22)  
**Universidad:** Universidad del Valle  
**Estudiante:** Pantoja Fernandez Luis Eduardo  
**Escenario asignado:** N.º 9 — Predicción de abandono de clientes (Churn)  
**Docente (compartir repo):** efrainf.luna@gmail.com  
**Dataset propuesto:** [Telecom customer (abhinav89 / Kaggle)](https://www.kaggle.com/datasets/abhinav89/telecom-customer)

---

## 1. Modelos asignados (matriz LI22)

| Enfoque | Algoritmo | Actividad mínima |
|--------|-----------|------------------|
| Supervisado | **Naive Bayes** | Clasificar clientes según probabilidad de abandonar (antigüedad, facturación, reclamos/atención). Evaluar matriz de confusión y F1-score (también accuracy, precision, recall y ROC-AUC). |
| No supervisado | **PCA** | Reducir variables de comportamiento e identificar componentes que explican las principales diferencias. Informar varianza explicada. PCA **no** es clustering. |
| Refuerzo | **Deep Q-Network (DQN)** | Simular un agente que elija estrategias de retención (descuento, promoción, atención personalizada) para maximizar permanencia. Entorno interactivo obligatorio; no entrenar DQN “directo” sobre el CSV. |

---

## 2. Verificación del dataset frente a la guía LI22

### 2.1 Requisitos de la sección 2

| Requisito LI22 | Dataset `abhinav89/telecom-customer` | Cumple |
|----------------|--------------------------------------|--------|
| ≥ 5.000 registros | ~100.000 filas | Sí |
| ≥ 13 columnas | ~100 variables | Sí |
| ≥ 3 categóricas y ≥ 10 numéricas | ~21 categóricas y ~79 numéricas (familia Cell2Cell) | Sí (confirmar al cargar el CSV) |
| Preprocesamiento necesario | Nulos en muchas columnas, codificación y escalado | Sí |
| Fuente identificable y descripción de variables | Kaggle + origen Cell2Cell/Duke; la ficha de Kaggle solo lista ~10 columnas | Sí **si** el informe incluye diccionario por grupos |
| Permite los tres enfoques | Etiqueta `churn`, variables de uso/facturación, y calibración de entorno RL | Sí |

**Licencia en Kaggle:** Unknown. Declararla en el informe y respetar condiciones de uso.

**Reserva:** Coordinar con el docente que este dataset no lo use otro equipo antes de avanzar el desarrollo.

### 2.2 Encaje con el enunciado del tema 9

| Concepto del enunciado | Columnas / proxy en el dataset |
|------------------------|--------------------------------|
| Antigüedad | `months`, `eqpdays` |
| Facturación | `rev_Mean`, `totmrc_Mean`, `ovrrev_Mean`, `ovrrev` relacionadas |
| Reclamos | No hay columna “reclamos”; proxy: `custcare_Mean`, `cc_mou_Mean`, `ccrndmou_Mean` (llamadas a atención por consultas/quejas) |
| Objetivo | `churn` (0/1) |

### 2.3 ¿Se usan las ~100 columnas en toda la práctica?

**No es obligatorio ni recomendable usar las 100 variables en cada modelo.** LI22 define **mínimos** sobre el dataset elegido. El dataset **cumple** al describirlo completo en el informe; el desarrollo usa **subconjuntos justificados**:

| Fase / notebook | Uso de columnas | Criterio |
|-----------------|-----------------|----------|
| `01_EDA` | Explorar casi todo el dataset (salvo IDs) | Cumplir descripción, nulos, correlaciones y justificar recortes |
| `02_preprocessing` | Generar tablas procesadas documentadas | Exportar sets de features acordados |
| `03_supervised_model` (Naive Bayes) | Subconjunto moderado (p. ej. 15–40 predictores) | Incluir antigüedad, facturación, atención; categóricas útiles; excluir `Customer_ID`, nulos extremos y redundancias (corr > 0,9) |
| `04_unsupervised_model` (PCA) | Muchas numéricas de comportamiento (p. ej. 40–70), sin `churn` | PCA existe para reducir dimensionalidad; estandarizar |
| `05_reinforcement_learning` (DQN) | 2–6 variables agregadas en el estado | Entorno simulado calibrado con el CSV |
| Informe | Tabla “columnas usadas por notebook” | Transparencia para la rúbrica |

---

## 3. Estructura del repositorio (sección 5 LI22)

```text
repositorio-TI26-Pantoja/
├── README.md
├── .gitignore
├── requirements.txt
├── data/
│   ├── raw/          # CSV crudo (ignorado si es muy pesado; documentar descarga)
│   └── processed/
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_supervised_model.ipynb
│   ├── 04_unsupervised_model.ipynb
│   ├── 05_reinforcement_learning.ipynb
│   └── 06_model_comparison.ipynb
└── docs/
    ├── plan_desarrollo_tema9_churn.md   # este archivo (sí versionado)
    ├── informe_base_tema9.docx          # esqueleto del informe
    ├── informe_final.pdf                # al cerrar el proyecto
    └── presentacion.pdf                 # al cerrar el proyecto
```

`docs/notas_presentacion_defensa.md` es apoyo personal para la defensa y **no se sube** (está en `.gitignore`).

---

## 4. Trabajo por partes y historial de commits

La rúbrica otorga **10 puntos** al repositorio GitHub completo, organizado y **con historial de commits**. El trabajo **no** debe subirse en un solo commit final.

### 4.1 Principios

1. Un commit = un avance verificable (estructura, EDA, un modelo, docs).
2. Mensajes claros en español o inglés consistente, enfocados en el *porqué*.
3. Empujar a `origin` periódicamente (`git push`) para evidenciar el historial remoto.
4. No mezclar en el mismo commit: datos crudos grandes + código + informe final.
5. No versionar `docs/notas_presentacion_defensa.md`.

### 4.2 Secuencia sugerida de commits (mínimo recomendado)

| Orden | Contenido del commit | Evidencia en el repo |
|------|----------------------|----------------------|
| 1 | `.gitignore` y estructura de carpetas (`data/`, `notebooks/`, `docs/`) | Scaffold inicial LI22 |
| 2 | Plan de desarrollo y README actualizado | Justificación del dataset y del alcance |
| 3 | Esqueleto del informe (`.docx`) | Base documental |
| 4 | `requirements.txt` + instrucciones de descarga del dataset | Reproducibilidad |
| 5 | `01_EDA.ipynb` (análisis exploratorio) | Estadísticas, nulos, balance de `churn` |
| 6 | `02_preprocessing.ipynb` + salidas en `data/processed/` (si son livianas) | Pipeline justificado |
| 7 | `03_supervised_model.ipynb` (Naive Bayes + métricas) | Matriz de confusión, F1 |
| 8 | `04_unsupervised_model.ipynb` (PCA + varianza) | Componentes interpretados |
| 9 | `05_reinforcement_learning.ipynb` (entorno + DQN) | Curva de recompensa |
| 10 | `06_model_comparison.ipynb` | Lectura conjunta en el escenario |
| 11 | `informe_final.pdf` y `presentacion.pdf` | Entregables de cierre |
| 12 | Ajustes finales / correcciones tras defensa o revisión | Commits pequeños de pulido |

Se pueden subdividir más (por ejemplo un commit solo de visualizaciones del EDA). Evitar “WIP enorme” sin mensaje útil.

### 4.3 Flujo de trabajo recomendado

```mermaid
flowchart LR
  reserva[Reservar dataset] --> scaffold[Commits estructura]
  scaffold --> eda[Commit 01_EDA]
  eda --> prep[Commit 02_preprocessing]
  prep --> nb[Commit 03_NaiveBayes]
  prep --> pca[Commit 04_PCA]
  prep --> dqn[Commit 05_DQN]
  nb --> comp[Commit 06_comparacion]
  pca --> comp
  dqn --> comp
  comp --> docsFinal[Commits informe y presentación]
```

---

## 5. Diseño mínimo por enfoque

### 5.1 Naive Bayes (supervisado)

- Variable objetivo: `churn`.
- Partición train/test **estratificada**.
- Codificar categóricas; tratar nulos; no usar `Customer_ID`.
- Preferir `GaussianNB` sobre features numéricas ya preparadas (o pipeline documentado).
- Métricas: matriz de confusión, accuracy, precision, recall, **F1**, ROC-AUC.
- Discutir el supuesto de independencia frente a variables de uso correlacionadas.
- Aunque el balance sea ~50/50 en esta extracción, no depender solo de accuracy (sección 9 LI22).

### 5.2 PCA (no supervisado)

- Solo variables numéricas de comportamiento, **estandarizadas**, **sin** etiqueta `churn` en el entrenamiento.
- Reportar varianza explicada y criterio de número de componentes.
- Interpretar cargas (minutos, cargos, calidad, atención).
- Frase fija para la defensa: *PCA reduce dimensiones; no clasifica ni genera grupos*.

### 5.3 DQN (refuerzo)

- Construir un **entorno simulado** de retención.
- **Estados** (ejemplo): antigüedad, nivel de factura, intensidad de atención al cliente, riesgo agregado.
- **Acciones:** no intervenir / descuento / promoción / atención personalizada.
- **Recompensa:** permanencia menos costo de la oferta.
- Documentar: terminación, gamma, epsilon, episodios, curva de recompensa acumulada.
- Red pequeña y explicable en la oral.

---

## 6. Riesgos y decisiones abiertas

- Licencia Unknown en Kaggle.
- Diccionario incompleto en la página del dataset → completar por grupos Cell2Cell.
- CSV ~46 MB: preferible no forzar el push si molesta; documentar descarga Kaggle + `.gitignore` de `data/raw/*.csv`.
- Variables sensibles (`ethnic`, hogar): contexto en EDA; no como foco del agente de retención.
- No confundir PCA con clustering ni DQN con predicción tabular directa.

---

## 7. Lista de control de la rúbrica (100 pts)

| N.º | Criterio | Pts | Estado |
|-----|----------|-----|--------|
| 1 | Repositorio organizado + historial de commits | 10 | En progreso (commits por partes) |
| 2 | Calidad del dataset y preprocesamiento justificado | 10 | Pendiente |
| 3 | Fundamentos teóricos + matemáticas | 10 | Pendiente (informe) |
| 4 | Implementación limpia y reproducible de los 3 enfoques | 15 | Pendiente |
| 5 | Evaluación, parámetros y comparación | 10 | Pendiente |
| 6 | Análisis e interpretación | 15 | Pendiente |
| 7 | Presentación clara y visualizaciones | 15 | Pendiente (PDF + oral) |
| 8 | Defensa oral y respuestas técnicas | 15 | Pendiente |

---

## 8. Defensa oral (sección 7) — recordatorio

Demostrar: problema, justificación del dataset, variables y preprocesamiento, fundamentos de los tres algoritmos, ejecución y resultados, limitaciones, y respuesta a preguntas técnicas.

El guion detallado de diapositivas está en el archivo local `docs/notas_presentacion_defensa.md` (no versionado).
