# Mindful ML Service

This Flask app serves a ten-question mental-health questionnaire and uses a scikit-learn Random Forest to suggest a support community.

## Local setup

Use Python 3.12. From this directory, create a virtual environment and install the runtime dependencies:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The scikit-learn pin matches the estimator's recorded serialization version.

Obtain the trusted estimator separately from the project maintainer and place it at `model/mental_health_state_model.pickle`. From this directory, run:

```powershell
.\.venv\Scripts\python.exe app.py
```

Open `http://127.0.0.1:5000/`. The entry point enables Flask debug mode for local development.

## API

| Method | Path | Input | Response |
| --- | --- | --- | --- |
| GET | `/` | None | Questionnaire HTML |
| POST | `/` | JSON with `phq1`, `phq2`, `gad1`, `gad2`, `pcl1`, `pcl2`, `cssrs1`, `cssrs2`, `audit1`, and `audit2` | JSON with `condition` |

The app multiplies the PHQ and GAD answer sums by 3 and the PCL sum by 10. It uses the C-SSRS and AUDIT sums directly. The resulting five scores feed the estimator in that order. The repository contains the questionnaire and inference code. The original training dataset and validation results are unavailable here.
