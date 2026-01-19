import re

def transform(data):
    daily = []

    for item in data:
        numbers = re.findall(r"-?\d+", item)
        if len(numbers) == 2:
            daily.append({
                "min_temp": int(numbers[0]),
                "max_temp": int(numbers[1])
            })

    avg_min = sum(d["min_temp"] for d in daily) / len(daily)
    avg_max = sum(d["max_temp"] for d in daily) / len(daily)

    return {
        "days": daily,
        "average_min": round(avg_min, 1),
        "average_max": round(avg_max, 1)
    }
