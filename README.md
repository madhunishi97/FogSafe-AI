
🌫️ FogSafe AI
Winter Fog & Air Quality Safety Planner

Step Out Safely. Make Weather-Aware Travel Decisions.

FogSafe AI is a weather-based safety assistant that helps users understand current visibility, air quality and upcoming forecast conditions before planning outdoor activities or travel.

---

🚨 Problem Statement

Fog and poor air quality can affect outdoor activities and travel safety, especially during winter.

People may not always have visibility and air-quality information together when making everyday travel decisions.

💡 Our Solution

FogSafe AI combines live weather information, air pollution data and forecast screening into one simple dashboard.

Users can search for a city and view an outdoor advisory based on available weather and air-quality readings.

✨ Key Features

- 🌫️ **Visibility Monitoring** – Displays current atmospheric visibility.
- 🌡️ **Temperature Tracking** – Shows current temperature.
- 💧 **Humidity Monitoring** – Displays relative humidity.
- 🌬️ **Air Quality Index** – Shows AQI category and level.
- 🫧 **PM2.5 Monitoring** – Displays fine particulate matter readings.
- ⚠️ **Outdoor Advisory** – Combines visibility and AQI readings into a caution level.
- 🕒 **Best Time Forecast Screening** – Identifies an upcoming forecast period that meets selected visibility and humidity criteria.
- 🔎 **City Search** – Supports searching for different cities.
- 🛡️ **Input Validation** – Handles empty and invalid city searches.

 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python |
| Weather Data | OpenWeatherMap API |
| Serverless Framework | AWS SAM |
| Cloud Function Template | AWS Lambda |
| Version Control | Git & GitHub |

 🏗️ Project Architecture

```text
FogSafe-AI/
│
├── backend/
│   ├── lambda_function.py
│   └── server.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── screenshots/
│   ├── palladam-overview.png
│   ├── palladam-details.png
│   ├── coimbatore-overview.png
│   └── coimbatore-details.png
│
├── template.yaml
├── event.json
├── .gitignore
└── README.md
```

 ⚙️ How to Run Locally

1. Clone the repository

```bash
git clone https://github.com/madhunishi97/FogSafe-AI.git
```

 2. Open the project directory

```bash
cd FogSafe-AI
```

 3. Configure the API key

Create an API key through OpenWeatherMap.

In PowerShell, set the key for the current terminal session:

```powershell
$env:OPENWEATHER_API_KEY = "YOUR_API_KEY"
```

Keep your actual API key private. Never commit it to GitHub.

4. Start the backend

```powershell
py .\backend\server.py
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Keep this terminal running.

5. Start the frontend

Open `frontend/index.html` using VS Code Live Server.

Enter a city name and click Check Weather.

☁️ AWS SAM

FogSafe AI includes an AWS SAM template describing the serverless weather API using AWS Lambda and API Gateway.

The SAM template has been validated and the project build has been tested locally using AWS SAM CLI.

Note: AWS cloud deployment is not currently configured. The working prototype has been tested using a local Python backend.

 📸 Project Screenshots

 Palladam Dashboard

![Palladam Overview](screenshots/palladam-overview.png)

![Palladam Details](screenshots/palladam-details.png)

Coimbatore Dashboard

![Coimbatore Overview](screenshots/coimbatore-overview.png)

![Coimbatore Details](screenshots/coimbatore-details.png)

🔮 Future Enhancements

- Interactive weather and visibility maps.
- More detailed fog trend analysis.
- Forecast-based air-quality screening.
- Mobile-friendly experience.
- AWS cloud deployment.
- Additional weather and environmental data sources.

⚠️ Safety Disclaimer

FogSafe AI provides informational weather-based guidance only. It does not guarantee road or outdoor safety.

Always follow official weather alerts, traffic advisories and local authority instructions.

👩‍💻 Developer

Madhumitha

B.Tech – Artificial Intelligence and Data Science

GitHub: [@madhunishi97](https://github.com/madhunishi97)

---

 🌫️ FogSafe AI
Built for safer, weather-aware decisions.
