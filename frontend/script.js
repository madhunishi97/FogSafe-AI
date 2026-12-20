
const API_URL = "http://127.0.0.1:8000/weather";

const cityInput = document.getElementById("cityInput");
const searchBtn = document.getElementById("searchBtn");

function setText(id, value) {
    document.getElementById(id).textContent = value;
}

function getVisibilityStatus(visibility) {
    if (visibility > 500) {
        return {
            color: "green",
            label: "Low fog risk",
            message: "Visibility is relatively good. Still follow local road conditions."
        };
    }

    if (visibility >= 150) {
        return {
            color: "yellow",
            label: "Moderate fog risk",
            message: "Reduced visibility. Travel cautiously and check local advisories."
        };
    }

    return {
        color: "red",
        label: "High fog risk",
        message: "Very low visibility. Consider delaying non-essential travel."
    };
}

function getAQIStatus(aqi) {
    const levels = {
        1: "Good",
        2: "Fair",
        3: "Moderate",
        4: "Poor",
        5: "Very Poor"
    };

    return levels[aqi] || "Unavailable";
}

function updateVerdict(data, fog) {
    const card = document.getElementById("verdictCard");

    card.classList.remove("green", "yellow", "red");

    const aqi = Number(data.air?.aqi);
    let level = fog.color;
    let title = "";
    let message = "";
    let icon = "";

    if (aqi >= 4 || fog.color === "red") {
        level = "red";
        title = "High Caution";
        message = "High fog or poor air quality detected. Consider postponing non-essential outdoor activities.";
        icon = "⚠️";
    } else if (aqi === 3 || fog.color === "yellow") {
        level = "yellow";
        title = "Moderate Caution";
        message = "Check current conditions and take precautions before going outdoors.";
        icon = "🌫️";
    } else {
        level = "green";
        title = "Lower Risk Conditions";
        message = "Current fog and air-quality readings are relatively better. Stay alert to changing conditions.";
        icon = "🌤️";
    }

    card.classList.add(level);

    setText("verdict", title);
    setText("verdictMessage", message);
    setText("verdictIcon", icon);
}

function displayWeather(data) {
    const visibility = Number(data.weather?.visibility);
    const temperature = data.weather?.temperature;
    const humidity = data.weather?.humidity;
    const aqi = Number(data.air?.aqi);
    const pm25 = data.air?.pm2_5;

    if (
        !Number.isFinite(visibility) ||
        !Number.isFinite(Number(temperature)) ||
        !Number.isFinite(Number(humidity)) ||
        !Number.isFinite(aqi) ||
        aqi < 1 ||
        aqi > 5 ||
        pm25 === undefined ||
        pm25 === null
    ) {
        throw new Error("Weather data is incomplete or invalid.");
    }

    const fog = getVisibilityStatus(visibility);

    setText("cityName", data.city || "Selected City");
    setText("visibility", `${visibility} m`);
    setText("visibilityStatus", fog.label);
    setText("temperature", `${temperature}°C`);
    setText("humidity", `${humidity}%`);
    setText("aqi", `${aqi} / 5`);
    setText("aqiStatus", getAQIStatus(aqi));
    setText("pm25", `${pm25}`);

    updateVerdict(data, fog);

    const bestTime = data.best_time;

    if (
        bestTime?.start &&
        bestTime.start !== "Not available"
    ) {
        setText(
            "bestTime",
            `Next Suitable Forecast: ${bestTime.start}`
        );

        setText(
            "bestTimeMessage",
            bestTime.reason ||
            "Based on available forecast conditions. Check local advisories before departure."
        );
    } else {
        setText("bestTime", "Forecast unavailable");

        setText(
            "bestTimeMessage",
            bestTime?.reason ||
            "A reliable departure time could not be determined from the available forecast."
        );
    }

    setText(
        "lastUpdated",
        data.updated_at
            ? `Updated: ${data.updated_at}`
            : "Latest available readings"
    );
}

async function searchCity() {
    const city = cityInput.value.trim();

    if (!city) {
        alert("Please enter a city name.");
        return;
    }

    searchBtn.disabled = true;
    searchBtn.textContent = "Checking...";

    try {
        const response = await fetch(
            `${API_URL}?city=${encodeURIComponent(city)}`
        );

        const data = await response.json();

        if (!response.ok || data.error) {
            throw new Error(
                data.error || "Unable to fetch weather information."
            );
        }

        displayWeather(data);

    } catch (error) {
        console.error("FogSafe error:", error);

        alert(
            error.message ||
            "Something went wrong. Please try again."
        );

    } finally {
        searchBtn.disabled = false;
        searchBtn.textContent = "Check Weather →";
    }
}

searchBtn.addEventListener("click", searchCity);

cityInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        searchCity();
    }
});
