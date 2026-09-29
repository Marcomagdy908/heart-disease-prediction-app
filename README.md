# ❤️ Heart Disease Prediction

**Python · Streamlit · pandas · scikit-learn**

An educational machine learning project with a Streamlit interface for exploring predictions from a saved heart disease classifier.

## ✨ Feature reel

- Sidebar inputs for ten model features, including age, cholesterol, blood pressure, and exercise measurements.
- Numerical preprocessing using a saved scaler.
- Classification results and model probability output.
- Notebooks for preprocessing, feature selection, PCA, supervised and unsupervised learning, and hyperparameter tuning.

## 🚀 Getting started

Use Python 3.11 or later, preferably in a virtual environment. Run commands from the repository root because the app loads model files using relative paths.

```bash
git clone https://github.com/Marcomagdy908/heart-disease-prediction-app.git
cd heart-disease-prediction-app
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\activate` on Windows.

On Windows, install the recorded environment:

```bash
python -m pip install -r requirements.txt
python -m streamlit run ui/app.py
```

The full requirements include Windows-specific `pywin32`. For macOS/Linux, the UI's core dependencies can be installed separately:

```bash
python -m pip install streamlit==1.49.1 pandas==2.3.2 numpy==2.3.3 matplotlib==3.10.6 joblib==1.5.2 scikit-learn==1.7.2
python -m streamlit run ui/app.py
```

Keep scikit-learn compatible with the version used to save the model artifacts.

## 🗂️ Project map

| Path | Contents |
| --- | --- |
| `ui/app.py` | Streamlit interface and inference |
| `models/` | Saved classifier and scaler |
| `data/` | Cleaned and processed datasets |
| `notebooks/` | Experiments and model development |
| `results/evaluation_metrcis.txt` | Recorded evaluation results |
| `ROC.png` | ROC comparison figure |
| `report_sprints.pdf` | Project report |

## 📊 Recorded results

The evaluation file reports **84% accuracy on a 61-sample test set** for the tuned SVM. These are recorded experimental results, not a newly reproduced evaluation or evidence of clinical validation.

This is a learning and research demo. Its output is not a medical diagnosis.


---

[Marco Magdy](https://github.com/Marcomagdy908) · [More projects](https://github.com/Marcomagdy908?tab=repositories)
