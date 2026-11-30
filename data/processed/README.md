# Datos procesados

Se generan al ejecutar `notebooks/02_preprocessing.ipynb`:

| Archivo | Contenido |
|---------|-----------|
| `churn_preprocessed.joblib` | Matrices train/test (NB y PCA), `y`, pipelines y stats DQN |
| `preprocessing_meta.json` | Resumen liviano de columnas y formas (opcional en Git) |

En **Google Colab** suelen guardarse en `/content/processed/`. Descárgalos si quieres reutilizarlos en los notebooks 03–05 sin re-ejecutar todo el preprocesamiento.
