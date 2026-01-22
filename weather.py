import requests
import matplotlib.pyplot as plt

# ===== PASTE YOUR API KEY BELOW =====
API_KEY = "G3ozx5xtEqGAGi3VdsQGKGHxuwqSJDTn38vEUEREQweQ"
CITY = "Hyderabad"
# ===================================

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if response.status_code == 200:
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        weather = data["weather"][0]["description"]

        print("City:", CITY)
        print("Temperature:", temperature, "°C")
        print("Feels Like:", feels_like, "°C")
        print("Weather:", weather)

        plt.bar(["Temperature", "Feels Like"], [temperature, feels_like])
        plt.title(f"Weather Report of {CITY}")
        plt.ylabel("Temperature (°C)")
        plt.show()
    else:
        print("Weather data temporarily unavailable.")
        print("Reason:", data.get("message", "Unknown issue"))

except Exception:
    print("Unable to connect to weather service. Please try again later.")
