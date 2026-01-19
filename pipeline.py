def extract():
    with open("../weather_scraper/weather_raw.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return data

