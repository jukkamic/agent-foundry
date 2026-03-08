#!/usr/bin/env python3
"""
Helsinki Snow Sentinel

Checks Helsinki weather and logs a "Vibe Check" when it's snowing.
Uses the free wttr.in API - no API key required.
"""

import argparse
import random
import requests
from datetime import datetime
from pathlib import Path
from typing import Callable, Optional, TypedDict

# Configuration
VIBE_LOG = Path(__file__).parent / "vibe_check.md"

# wttr.in weather codes that indicate snow
# https://github.com/chubin/wttr.in#weather-codes
SNOW_CODES = {
    179, 182, 185,  # Patchy snow
    227, 228, 230,  # Blizzard/blowing snow
    317, 323, 324, 326, 329, 332, 335, 336, 337, 338,  # Sleet/snow
    350, 352, 353, 356, 359,  # Ice pellets
    362, 365, 368,  # Light snow
    371, 374, 377,  # Moderate/heavy snow
}

# Additional: check for snow-related weather descriptions
SNOW_KEYWORDS = {"snow", "sleet", "blizzard", "ice pellets", "freezing"}


# Type definitions for weather data
class WeatherCondition(TypedDict):
    """Weather condition from wttr.in API."""
    temp_C: str
    FeelsLikeC: str
    humidity: str
    windspeedKmph: str
    weatherCode: str
    weatherDesc: list[dict[str, str]]


class WeatherData(TypedDict):
    """Weather data from wttr.in API."""
    current_condition: list[WeatherCondition]


# Input validation helpers
def safe_int(value, default=0, min_val=None, max_val=None):
    """Safely convert value to int with optional bounds checking."""
    try:
        val = int(value)
        if min_val is not None and val < min_val:
            return default
        if max_val is not None and val > max_val:
            return default
        return val
    except (ValueError, TypeError):
        return default


def safe_float(value, default=0.0, min_val=None, max_val=None):
    """Safely convert value to float with optional bounds checking."""
    try:
        val = float(value)
        if min_val is not None and val < min_val:
            return default
        if max_val is not None and val > max_val:
            return default
        return val
    except (ValueError, TypeError):
        return default


def get_current_conditions(weather_data: WeatherData) -> WeatherCondition:
    """Safely extract current conditions from weather data."""
    return weather_data.get("current_condition", [{}])[0]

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


def is_snowing(weather_data: WeatherData) -> bool:
    """Check if current weather indicates snow."""
    current = get_current_conditions(weather_data)

    # Check weather code (valid range: 0-999 for weather codes)
    weather_code = safe_int(current.get("weatherCode", 0), default=0, max_val=999)
    if weather_code in SNOW_CODES:
        return True

    # Check weather description for snow keywords
    for desc in current.get("weatherDesc", []):
        desc_text = desc.get("value", "").lower()
        if any(keyword in desc_text for keyword in SNOW_KEYWORDS):
            return True

    return False


def get_vibe(temp: float) -> str:
    """Select an appropriate vibe based on temperature."""
    # Colder = cozier
    if temp < -10:
        return "Deep Freeze Hygge"
    elif temp < 0:
        return random.choice(["Cozy", "Hygge", "Snuggle Weather"])
    else:
        return random.choice(["Magical", "Winter Wonderland", "Enchanting"])


def log_vibe_check(weather_data: WeatherData) -> str:
    """Append a vibe check entry to the markdown log."""
    current = get_current_conditions(weather_data)
    # Validate temperature bounds: -100°C to 60°C covers all Earth surface temps
    temp = safe_float(current.get("temp_C", 0), default=0.0, min_val=-100, max_val=60)
    description = current.get("weatherDesc", [{}])[0].get("value", "Unknown")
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


def main(weather_fetcher: Optional[Callable[[], WeatherData]] = None) -> None:
    """
    Main entry point for the sentinel.

    Args:
        weather_fetcher: Optional callable returning weather data. Should return
                        a dict matching wttr.in format:
                        {
                            "current_condition": [{
                                "temp_C": str,
                                "FeelsLikeC": str,
                                "humidity": str,
                                "windspeedKmph": str,
                                "weatherCode": str,
                                "weatherDesc": [{"value": str}]
                            }]
                        }
                        If None, uses the real get_weather() function.

    Example:
        >>> mock = lambda: {"current_condition": [{"temp_C": "-5", ...}]}
        >>> main(weather_fetcher=mock)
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
            current = get_current_conditions(weather)
            description = current.get("weatherDesc", [{}])[0].get("value", "Unknown")
            temp = current.get("temp_C", "?")
            print(f"   No snow today. Currently: {description} at {temp}°C")
            print("   Standing by for snow...")

    except Exception as e:
        print(f"❌ Error: {e}")
        raise


if __name__ == "__main__":
    args = parse_args()

    # Inject mock weather fetcher if --mock flag is set
    weather_fetcher = (lambda: MOCK_SNOWY_WEATHER) if args.mock else None

    main(weather_fetcher=weather_fetcher)
