import requests

API_KEY = "c48553fb7bc82926f9229c137744006c"


def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    data = response.json()

    if response.status_code != 200:
        return "City not found"

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"The weather in {city} is {temp}°C with {desc}"


print("Weather Chatbot 🌤")
print("Type 'exit' to quit\n")

while True:

    city = input("Enter city: ")

    if city.lower() == "exit":
        break

    result = get_weather(city)

    print(result)