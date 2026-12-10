import time
import requests
import cloudscraper

BASE = "https://in.bookmyshow.com/cinemas/hyderabad/allu-cinemas-kokapet/buytickets/ALUC/"
DATES = ["20261224", "20261225", "20261226", "20261227", "20261228", "20261229", "20261230", "20261231"]
TOPIC = "DoomsdayTracker"

scraper = cloudscraper.create_scraper(
    browser={"browser": "chrome", "platform": "windows", "mobile": False}
)

# Loop for ~4.5 minutes inside each 5-minute GitHub Actions run
for _ in range(6):
    for d in DATES:
        try:
            url = BASE + d
            r = scraper.get(url, timeout=15)
            text = r.text.upper()
            active_date = r.url.rstrip("/").split("/")[-1]
            idx = text.find("AVENGERS: DOOMSDAY")

            if (
                active_date.isdigit()
                and active_date >= "20261224"
                and idx != -1
                and "DOLBY CINEMA" in text[idx : idx + 4000]
            ):
                msg = f"Doomsday DOLBY CINEMA live at Allu Cinemas! ({active_date})"
                requests.post(
                    f"https://ntfy.sh/{TOPIC}",
                    data=msg.encode("utf-8"),
                    headers={
                        "Title": "ALLU DOLBY LIVE!",
                        "Priority": "max",
                        "Click": url,
                    },
                )
                raise SystemExit(0)
            print(f"{d} -> {active_date}: Waiting (status {r.status_code})")
        except SystemExit:
            raise
        except Exception as e:
            print(f"Error on {d}: {e}")
    time.sleep(45)
