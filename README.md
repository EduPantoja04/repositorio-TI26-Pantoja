# repositorio-TI26-Pantoja

Proyecto **LI22 — Tecnologías Emergentes I** (Universidad del Valle).

| Campo | Detalle |
|-------|---------|
| Estudiante | Pantoja Fernandez Luis Eduardo |
| Escenario | N.º 9 — Predicción de abandono de clientes (Churn) |
| Modelos | Naive Bayes · PCA · Deep Q-Network (DQN) |
| Dataset | [Telecom customer (Kaggle — abhinav89)](https://www.kaggle.com/datasets/abhinav89/telecom-customer) — **reservado con el docente** |
| Archivo local | `data/raw/Telecom_customer_churn.csv` (separador `,`) |

## Estructura

```text
├── data/raw/          # CSV crudo (NO se sube a Git; ~46 MB)
├── data/processed/    # Datos preparados
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_supervised_model.ipynb      # Naive Bayes
│   ├── 04_unsupervised_model.ipynb    # PCA
│   ├── 05_reinforcement_learning.ipynb # DQN
│   └── 06_model_comparison.ipynb
├── docs/              # Plan, informe y presentación
├── requirements.txt   # Dependencias Python
└── .gitignore
```

## ¿Repositorio y Google Colab?

**Sí: los notebooks deben vivir en este repositorio GitHub** (estructura exigida por LI22: `notebooks/01_EDA.ipynb` … `06_…`).

**Ejecutarlos en Google Colab es opcional pero recomendable** si en la práctica anterior del curso trabajaron así (GPU gratis para DQN, menos fricción de instalación). Flujo típico del curso:

1. Subes/commiteas los `.ipynb` a GitHub (historial de trabajo).
2. En Colab abres el notebook desde GitHub o clonas el repo.
3. Subes el CSV a Colab/Drive (no está en Git por tamaño).
4. Al cerrar, **descargas el `.ipynb` ejecutado** y lo vuelves a commitear al repo (evidencia de resultados).

También puedes correr todo en local con Jupyter + `requirements.txt`. Lo importante para la rúbrica es el **código versionado en GitHub**, no dónde lo ejecutaste.

### Abrir en Colab (ejemplo)

```python
# Celda 1 — clonar repo (público) o subir el .ipynb manualmente
# !git clone https://github.com/EduPantoja04/repositorio-TI26-Pantoja.git
# %cd repositorio-TI26-Pantoja
# !pip install -r requirements.txt

# Celda 2 — ruta al CSV (ajusta según cómo lo subas)
# Opción A: archivo subido a /content/
DATA_PATH = "/content/Telecom_customer_churn.csv"
# Opción B: Google Drive montado
# from google.colab import drive
# drive.mount("/content/drive")
# DATA_PATH = "/content/drive/MyDrive/.../Telecom_customer_churn.csv"

# Opción C: local / clone con data/raw
# DATA_PATH = "data/raw/Telecom_customer_churn.csv"

import pandas as pd
df = pd.read_csv(DATA_PATH)  # separador por defecto: coma
df.shape
```

## Dataset

1. Descargar desde Kaggle: [abhinav89/telecom-customer](https://www.kaggle.com/datasets/abhinav89/telecom-customer).
2. Guardar como `data/raw/Telecom_customer_churn.csv`.
3. El CSV usa **coma (`,`)** como separador; `pandas.read_csv` sin `sep=` es suficiente.
4. El archivo **no se versiona** (`.gitignore`) por tamaño (~46 MB). En el informe se cita la fuente.

Columnas clave del escenario 9: `churn`, `months`, `rev_Mean` / `totmrc_Mean` (facturación), `custcare_Mean` (proxy de reclamos/atención).

## Dependencias (`requirements.txt`)

| Bloque | Paquetes | Para qué |
|--------|----------|----------|
| Datos / notebooks | `pandas`, `numpy`, `jupyter`, `ipykernel` | Cargar CSV y notebooks |
| Gráficos | `matplotlib`, `seaborn` | EDA y diapositivas |
| ML clásico | `scikit-learn`, `scipy`, `joblib` | Naive Bayes y PCA |
| Refuerzo | `torch`, `gymnasium` | DQN y entorno simulado |

```bash
# Local
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Colab
!pip install -r requirements.txt
```

En Colab muchas librerías ya vienen instaladas; instala sobre todo lo que falte (`gymnasium`, o `torch` si la versión no alcanza).

## Documentación

- [Plan de desarrollo del tema 9](docs/plan_desarrollo_tema9_churn.md)
- Informe base: `docs/informe_base_tema9.docx`
- Entregables finales: `docs/informe_final.pdf`, `docs/presentacion.pdf`

## Método de trabajo

Desarrollo **por partes**, con commits incrementales (rúbrica: historial en GitHub). Orden: `requirements` → EDA → preprocessing → NB → PCA → DQN → comparación → informe/presentación.

## Docente

Compartir el repositorio con: `efrainf.luna@gmail.com`
