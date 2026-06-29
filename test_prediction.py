from weather import get_weather
from prediction import predict

weather = get_weather("Mumbai")

print(weather)

result = predict(weather)

print(result)