from weather import get_weather
from agent import analyze_weather

city = "Mumbai"

weather = get_weather(city)

print("Weather:")
print(weather)

print("\nAI Analysis:\n")

result = analyze_weather(weather)

print(result)