🌫️ FogSafe AI
Smart Winter Fog and Air Quality Safety Planner

Step Out Safely. Make informed outdoor travel decisions with weather and air-quality insights.**

FogSafe AI is a winter safety assistant that helps users understand current weather conditions, visibility, humidity and air quality before planning outdoor activities.

🎯 Problem Statement

Fog and poor air quality can affect outdoor visibility and comfort. People may not have an easy way to view these conditions together before travelling.

💡 Our Solution

FogSafe AI combines live weather information, air-quality readings and upcoming forecast data to provide an easy-to-understand outdoor advisory.

✨ Key Features

- 🌫️ **Visibility Monitoring** – Displays current atmospheric visibility.
- 🌡️ **Temperature Tracking** – Shows current temperature.
- 💧 **Humidity Monitoring** – Displays relative humidity.
- 🌬️ **Air Quality Index** – Shows AQI levels and category.
- 🫧 **PM2.5 Monitoring** – Displays particulate matter readings.
- 🕒 **Smart Travel Advisor** – Identifies an upcoming forecast slot based on selected visibility and humidity criteria.
- ⚠️ **Outdoor Advisory** – Provides a combined fog and air-quality caution level.
- 🔎 **City Search** – Search weather conditions for different locations.

🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python |
| Weather Data | OpenWeatherMap API |
| AWS Integration | AWS SAM |
| Serverless Configuration | AWS Lambda |
| Development | Visual Studio Code |

🏗️ Project Structure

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
├── event.json
├── template.yaml
├── .gitignore
└── README.md
```

🚀 Run Locally

1. Clone the repository

```bash
git clone https://github.com/madhunishi97/FogSafe-AI.git
cd FogSafe-AI
```

2. Configure the API key

In PowerShell:

```powershell
$env:OPENWEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"
```

Replace the placeholder with your own OpenWeatherMap API key. Never upload your API key to GitHub.

3. Start the backend

```powershell
py .\backend\server.py
```

Backend runs at:

`http://127.0.0.1:8000`

 4. Launch the frontend

Open `frontend/index.html` using the VS Code Live Server extension.

Search for a city and explore its weather dashboard.

☁️ AWS

The project includes an AWS SAM template configured for an AWS Lambda function and API Gateway event.

Validate the template:

```powershell
sam validate --template-file template.yaml
```

Build the project:

```powershell
sam build --template-file template.yaml
```

**Note:** The current prototype is tested locally. AWS cloud deployment is not yet configured.

⚠️ Safety Disclaimer

FogSafe AI provides weather-based guidance for informational purposes only. Forecast screening does not guarantee safe travel conditions. Always follow official weather and traffic advisories.

👩‍💻 Developer

Madhunishi

GitHub: [@madhunishi97](https://github.com/madhunishi97)

---

FogSafe AI – Built for safer winter mornings. 🌫️