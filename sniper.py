import time
import requests
from curl_cffi import requests as cffi_requests

URL = "https://in.bookmyshow.com/cinemas/hyderabad/allu-cinemas-kokapet/buytickets/ALUC/20261224"
TOPIC = "YOUR_NTFY_TOPIC"

for _ in range(4):
    try:
        r = cffi_requests.get(URL, impersonate="chrome", timeout=15)
        text = r.text.upper()
        active_date = r.url.rstrip("/").split("/")[-1]
        idx = text.find("AVENGERS: DOOMSDAY")

        if (
            r.status_code == 200
            and active_date.isdigit()
            and active_date >= "20261224"
            and idx != -1
            and "DOLBY CINEMA" in text[idx : idx + 4000]
        ):
            msg = f"Doomsday DOLBY CINEMA live at Allu Cinemas! ({active_date})"
            requests.post(
                f"https://ntfy.sh/{TOPIC}",
                data=msg.encode("utf-8"),
                headers={"Title": "ALLU DOLBY LIVE!", "Priority": "max", "Click": URL},
            )
            raise SystemExit(0)
        print(f"20261224 -> {active_date}: Waiting (status {r.status_code})")
    except SystemExit:
        raise
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(60)
