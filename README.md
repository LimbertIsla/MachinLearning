<div align="center">

# 🤖 Machine Learning: Modelos, Análisis y Predicciones

Este repositorio es el epicentro de mis proyectos prácticos de Inteligencia Artificial y Aprendizaje Automático. Contiene implementaciones de algoritmos que van desde el análisis exploratorio hasta el despliegue de modelos predictivos.

![Estado](https://img.shields.io/badge/Estado-En%20Desarrollo-blue?style=for-the-badge)
![Área](https://img.shields.io/badge/Área-Machine%20Learning-9cf?style=for-the-badge&logo=googlescholar)
![Datos](https://img.shields.io/badge/Dato-Data--Driven-brightgreen?style=for-the-badge&logo=databricks)

</div>

---

## 📌 Descripción General

El objetivo de este repositorio es aplicar y dominar las principales técnicas de Machine Learning para resolver problemas reales mediante el análisis de datos. Aquí encontrarás proyectos de aprendizaje supervisado, no supervisado y experimentación con deep learning.

Cada subcarpeta del proyecto contiene un `Notebook (.ipynb)` completo con:
1.  Limpieza de datos (Data Wrangling).
2.  Análisis Exploratorio de Datos (EDA) detallado.
3.  Ingeniería de Características (Feature Engineering).
4.  Entrenamiento de múltiples modelos y selección del mejor candidato.
5.  Evaluación de métricas de desempeño.

---

## 🔭 Tipos de Proyectos Incluidos

| Categoría | Técnica | Algoritmos / Bibliotecas | Proyectos Ejemplos |
| :--- | :--- | :--- | :--- |
| **Aprendizaje Supervisado** | Regresión y Clasificación | Regresión Lineal/Logística, Decision Trees, Random Forest, SVM, XGBoost, Scikit-Learn | Predicción de precios, Clasificación de malware, Detección de fraude. |
| **Aprendizaje No Supervisado** | Clustering y Reducción | K-Means, DBSCAN, PCA, t-SNE | Segmentación de clientes, Detección de anomalías en redes. |
| **Análisis de Datos** | EDA y Visualización | Pandas, NumPy, Matplotlib, Seaborn | Dashboard de datos climáticos, Análisis de series temporales. |
| **Deep Learning** | Redes Neuronales | TensorFlow, Keras, PyTorch | Clasificación de imágenes, Procesamiento de Lenguaje Natural (NLP). |

---

## 🛠️ Stack Tecnológico (Data Science & ML)

<!-- EFECTO VISUAL DE "LLUVIA DE LOGOS" DINÁMICOS -->
<p align="left">
  <!-- Python - El núcleo -->
  <a href="https://www.python.org" target="_blank">
    <img src="https://raw.githubusercontent.com/danielcranney/profile-badges/main/badges/python/python-original.svg" alt="Python" width="55" height="55" style="margin: 0 10px; animation: rain 3s linear infinite;" />
  </a>
  <!-- TensorFlow - Deep Learning -->
  <a href="https://www.tensorflow.org" target="_blank">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/tensorflow/tensorflow-original.svg" alt="TensorFlow" width="55" height="55" style="margin: 0 10px; animation: rain 4s linear infinite;" />
  </a>
  <!-- Scikit-Learn - ML Clásico -->
  <a href="https://scikit-learn.org" target="_blank">
    <img src="https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn" width="130" style="margin: 0 10px; animation: rain 3.5s linear infinite;" />
  </a>
  <!-- Pandas - Datos -->
  <a href="https://pandas.pydata.org" target="_blank">
    <img src="https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" width="100" style="margin: 0 10px; animation: rain 4.5s linear infinite;" />
  </a>
  <!-- NumPy - Cálculo -->
  <a href="https://numpy.org" target="_blank">
    <img src="https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" width="100" style="margin: 0 10px; animation: rain 2.5s linear infinite;" />
  </a>
  <!-- PyTorch -->
  <a href="https://pytorch.org" target="_blank">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/pytorch/pytorch-original.svg" alt="PyTorch" width="55" height="55" style="margin: 0 10px; animation: rain 5s linear infinite;" />
  </a>
</p>

<!-- CSS PARA LA ANIMACIÓN DE LLUVIA -->
<style>
@keyframes rain {
  0% { transform: translateY(-30px); opacity: 0; }
  20% { opacity: 1; }
  80% { opacity: 1; }
  100% { transform: translateY(100px); opacity: 0; }
}
</style>

---

## 📂 Estructura del Proyecto

Cada directorio principal representa un proyecto o un área de estudio diferente.

```text
MachineLearning/
├── 01-analisis-exploratorio/
│   ├── analisis-crimen-redes/  # EDA y visualización de datos de redes
│   └── notebook.ipynb
├── 0 supervised-learning/
│   ├── deteccion-fraude-bancario/ # Regresión Logística y Random Forest
│   │   ├── data/
│   │   └── clasificacion.ipynb
│   └── prediccion-vivienda/     # Regresión Lineal
├── 03-unsupervised-learning/
│   └── segmentacion-clientes-k-means/
├── 04-deep-learning/
│   └── clasificacion-imagenes-cnn/
└── README.md
