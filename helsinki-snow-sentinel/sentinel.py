#!/usr/bin/env python3
"""
Helsinki Snow Sentinel

Checks Helsinki weather and logs a "Vibe Check" when it's snowing.
Uses the free wttr.in API - no API key required.
"""

import argparse
import requests
from datetime import datetime
from pathlib import Path

# Configuration
VIBE_LOG = Path(__file__).parent / "vibe_check.md"

# wttr.in weather codes that indicate snow
# https://github.com/chubin/wttr.in#weather-codes
SNOW_CODES = {
    227, 228,  # Blowing/drifting snow
    317, 323, 324, 335, 336, 337, 338,  # Sleet
    350, 352, 353, 356, 359,  # Ice pellets
    362, 365, 368,  # Light snow
    371, 374, 377,  # Moderate/heavy snow
    179, 182, 185,  # Patchy snow
    227, 230,  # Blizzard conditions
    323, 326, 329, 332, 335, 338,  # Snow various intensities
}

# Additional: check for snow-related weather descriptions
SNOW_KEYWORDS = {"snow", "sleet", "blizzard", "ice pellets", "freezing"}

# Mock data for testing
MOCK_SNOWY_WEATHER = {
    "current_condition": [{
        "temp_C": "-2",
        "FeelsLikeC": "-6",
        "humidity": "88",
        "windspeedKmph": "12",
        "weatherCode": "326",
        "weatherDesc": [{"value": "Light snow"}]
    }]
}


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Helsinki Snow Sentinel - Monitors weather and logs snow vibes"
    )
    parser.add_argument(
        '--mock',
        action='store_true',
        help='Use mock weather data for testing (simulates snow at -2°C)'
    )
    return parser.parse_args()


def get_weather():
    """Fetch current weather for Helsinki using wttr.in API (no key needed)."""
    url = "https://wttr.in/Helsinki"
    params = {"format": "j1"}

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def is_snowing(weather_data):
    """Check if current weather indicates snow."""
    current = weather_data.get("current_condition", [{}])[0]

    # Check weather code
    weather_code = int(current.get("weatherCode", 0))
    if weather_code in SNOW_CODES:
        return True

    # Check weather description for snow keywords
    for desc in current.get("weatherDesc", []):
        desc_text = desc.get("value", "").lower()
        if any(keyword in desc_text for keyword in SNOW_KEYWORDS):
            return True

    return False


def get_vibe(temp):
    """Select an appropriate vibe based on temperature."""
    import random

    # Colder = cozier
    if temp < -10:
        return "Deep Freeze Hygge"
    elif temp < 0:
        return random.choice(["Cozy", "Hygge", "Snuggle Weather"])
    else:
        return random.choice(["Magical", "Winter Wonderland", "Enchanting"])


def log_vibe_check(weather_data):
    """Append a vibe check entry to the markdown log."""
    current = weather_data["current_condition"][0]
    temp = float(current["temp_C"])
    description = current["weatherDesc"][0]["value"]
    vibe = get_vibe(temp)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    entry = f"""## Vibe Check - {timestamp}

❄️ It's snowing in Helsinki! Currently: {description}

| Metric | Value |
|--------|-------|
| Temp | {temp}°C |
| Feels Like | {current['FeelsLikeC']}°C |
| Humidity | {current['humidity']}% |
| Wind | {current['windspeedKmph']} km/h |

**Vibe:** {vibe}

---

"""
    with open(VIBE_LOG, "a", encoding="utf-8") as f:
        f.write(entry)

    print(f"❄️  Vibe check logged! It's {description} at {temp}°C")
    print(f"   Vibe: {vibe}")
    return vibe


def initialize_log():
    """Create the vibe check log file with header if it doesn't exist."""
    if not VIBE_LOG.exists():
        header = """# Helsinki Snow Sentinel - Vibe Check Log

A chronicle of snowy days in Helsinki. When the snow falls, we document the vibes.

---

"""
        with open(VIBE_LOG, "w", encoding="utf-8") as f:
            f.write(header)


def main(weather_fetcher=None):
    """
    Main entry point for the sentinel.

    Args:
        weather_fetcher: Optional callable returning weather data.
                        If None, uses the real get_weather() function.
    """
    print("🌨️  Helsinki Snow Sentinel activated...")

    try:
        # Initialize log file
        initialize_log()

        # Dependency injection: use provided fetcher or default to real API
        fetch_weather = weather_fetcher or get_weather
        print("   Fetching Helsinki weather...")
        weather = fetch_weather()

        # Check for snow
        if is_snowing(weather):
            log_vibe_check(weather)
        else:
            current = weather["current_condition"][0]
            description = current["weatherDesc"][0]["value"]
            temp = current["temp_C"]
            print(f"   No snow today. Currently: {description} at {temp}°C")
            print("   Standing by for snow...")

    except Exception as e:
        print(f"❌ Error: {e}")
        raise


if __name__ == "__main__":
    args = parse_args()

    # Inject mock weather fetcher if --mock flag is set
    weather_fetcher = lambda: MOCK_SNOWY_WEATHER if args.mock else None

    main(weather_fetcher=weather_fetcher)
