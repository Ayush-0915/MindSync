# MindSync

MindSync is a student wellness app that estimates a mental health score from daily habits, social media use, sleep, physical activity, and perceived stress. It combines a FastAPI prediction service with a simple web form and result dashboard.

> **Disclaimer:** MindSync is for informational purposes only. Its score is not a diagnosis or a substitute for professional care.

## Preview

![MindSync prediction form and sample result](screenshots/mindsync-demo.png)

## Live app

- **Website:** https://mindsync-1-x180.onrender.com
- **API:** https://mindsync-7ps8.onrender.com
- **Interactive API docs:** https://mindsync-7ps8.onrender.com/docs

## Features

- Collects profile, academic, social media, lifestyle, and stress information.
- Validates the form values in the browser and with Pydantic.
- Sends the data to the prediction API and displays the returned score.
- Shows the score with a gauge and an informational signal band.
- Supports desktop and mobile layouts.

## Tech stack

- Python, FastAPI, Pydantic, Uvicorn
- pandas, joblib, scikit-learn
- HTML, CSS, and vanilla JavaScript

## Run locally

Use Python 3.11 and run these commands from the project directory.

1. Install the Python dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Start the API:

   ```powershell
   python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

   The API docs will be available at http://127.0.0.1:8000/docs.

3. In a second terminal, serve the website:

   ```powershell
   python -m http.server 5500 --bind 127.0.0.1
   ```

   Open http://127.0.0.1:5500 in your browser.

By default, the frontend in `script.js` sends predictions to the deployed Render API. To use the local API instead, set `API_BASE` near the top of `script.js` to `http://127.0.0.1:8000`.

## API

### `POST /predict`

Send a JSON body with these fields:

| Field | Type | Constraints |
| --- | --- | --- |
| `age` | integer | 10–100 |
| `gender` | string | `Male` or `Female` |
| `country` | string | Country name |
| `academic_level` | string | `Undergraduate`, `Graduate`, or `High School` |
| `most_used_platform` | string | Supported social media platform |
| `purpose_of_use` | string | `Networking`, `Education`, `Entertainment`, or `News` |
| `avg_daily_usage_hours` | number | 0–24 |
| `daily_unlocks` | integer | 0 or greater |
| `study_hours` | number | 0–24 |
| `physical_activity_hours` | number | 0–24 |
| `sleep_hours_per_night` | number | 0–24 |
| `stress_level` | string | `Low`, `Medium`, `High`, or `Very High` |

Example request:

```json
{
  "age": 20,
  "gender": "Female",
  "country": "India",
  "academic_level": "Undergraduate",
  "most_used_platform": "Instagram",
  "purpose_of_use": "Education",
  "avg_daily_usage_hours": 4.5,
  "daily_unlocks": 40,
  "study_hours": 6,
  "physical_activity_hours": 1.5,
  "sleep_hours_per_night": 7,
  "stress_level": "Medium"
}
```

Successful response:

```json
{
  "predicted_mental_health_score": 6.12
}
```

The root `GET /` endpoint returns a welcome message. FastAPI's interactive documentation is available at `/docs`.

## Project files

- `main.py` — FastAPI application and model inference.
- `Mental_Health_Model.pkl` — serialized prediction model used by the API.
- `index.html`, `style.css`, `script.js` — website interface and API integration.
- `requirements.txt` — Python dependencies.
- `ML Pipeline.ipynb` and `Student Social Media And Mental Health Impact.csv` — model exploration and source dataset.
- `screenshots/mindsync-demo.png` — screenshot used in this README.

## Credits

Made by Ayushh.
