
import json
import urllib.parse
import urllib.request
from collections import Counter

STATIONS = {
    "Augusta, GA": "USW00003820",
    "Atlanta, GA": "USW00013874",
    "Savannah, GA": "USW00003822",
    "Charleston, SC": "USW00013880",
    "Columbia, SC": "USW00013883",
    "Jacksonville, FL": "USW00013889",
    "Orlando, FL": "USW00012815",
    "Raleigh, NC": "USW00013722",
}

ELEMENTS = ("TMAX", "TMIN", "PRCP")

BASE_URL = "https://www.ncei.noaa.gov/access/services/data/v1"

PARAMS = {
    "dataset": "daily-summaries",
    "startDate": "2015-01-01",
    "endDate": "2024-12-31",
    "dataTypes": ",".join(ELEMENTS),
    "units": "metric",
    "format": "json",
    "includeAttributes": "true",
}


def valid_value(value):
    return value not in (None, "", "-9999", -9999)


def parse_attributes(raw_attributes):
    """
    NOAA attribute order:
    Measurement flag, Quality flag, Source flag, Observation time.
    """
    if raw_attributes is None:
        return None

    parts = str(raw_attributes).split(",")

    # Pad shorter attribute strings so positions remain consistent.
    parts += [""] * (4 - len(parts))

    return {
        "measurement": parts[0].strip(),
        "quality": parts[1].strip(),
        "source": parts[2].strip(),
        "time": parts[3].strip(),
    }


for location, station_id in STATIONS.items():
    params = PARAMS.copy()
    params["stations"] = station_id

    url = BASE_URL + "?" + urllib.parse.urlencode(params)

    print("\n" + "=" * 65)
    print(f"Checking {location} ({station_id})")
    print("=" * 65)

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "WeatherStationResearch/1.0"}
        )

        with urllib.request.urlopen(request, timeout=90) as response:
            records = json.loads(response.read().decode("utf-8"))

        if not isinstance(records, list):
            print("Unexpected response:", records)
            continue

        print(f"Records returned: {len(records)}")

        # Display one example of the returned attribute structure.
        if records:
            print("\nExample record and available fields:")
            print(json.dumps(records[0], indent=2))

        for element in ELEMENTS:
            quality_flags = Counter()
            measurement_flags = Counter()

            valid_count = 0
            missing_count = 0
            attribute_missing_count = 0

            for record in records:
                value = record.get(element)

                if not valid_value(value):
                    missing_count += 1
                    continue

                valid_count += 1

                attribute_key = f"{element}_ATTRIBUTES"
                parsed = parse_attributes(record.get(attribute_key))

                if parsed is None:
                    attribute_missing_count += 1
                    continue

                quality_flag = parsed["quality"] or "BLANK"
                measurement_flag = parsed["measurement"] or "BLANK"

                quality_flags[quality_flag] += 1
                measurement_flags[measurement_flag] += 1

            failed_quality_count = sum(
                count
                for flag, count in quality_flags.items()
                if flag != "BLANK"
            )

            print(f"\n{element}")
            print(f"  Valid observations: {valid_count}")
            print(f"  Missing observations: {missing_count}")
            print(
                "  Records without returned attributes: "
                f"{attribute_missing_count}"
            )
            print(
                "  Quality flags: "
                f"{dict(sorted(quality_flags.items()))}"
            )
            print(
                "  Measurement flags: "
                f"{dict(sorted(measurement_flags.items()))}"
            )
            print(
                "  Nonblank quality flags: "
                f"{failed_quality_count}"
            )

    except Exception as error:
        print(f"RETRIEVAL ERROR: {error}")
