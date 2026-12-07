import random
def get_temperature():
    return random.randint(-10, 40)

def describe_weather():
    temp = get_temperature()
    if temp < 0:
        return "freezing!"
    elif temp < 15:
        return "cold."
    elif temp < 25:
        return "pleasant."
    else:
        return "hot!"