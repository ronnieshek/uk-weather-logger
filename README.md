# UK Weather Logger

A Python script that fetches live weather for several UK cities from the free
Open-Meteo API and appends the results to a CSV file.

## What it does

- Calls the Open-Meteo forecast API for London, Manchester and Edinburgh
- Reads the time, temperature and wind speed from the JSON response
- Labels each reading COLD, MILD or WARM with a small function
- Appends one row per city to `cities_log.csv`, writing the header only once
- Skips any city whose request fails and reports how many were saved

## Example output

```
London: 6.6C, wind 7.9 km/h, MILD
Manchester: 4.9C, wind 6.8 km/h, COLD
Edinburgh: 5.7C, wind 15.8 km/h, MILD
Saved 3 of 3 cities
```

See `sample_output.csv` for the file it produces.

## How to run

1. Install Python 3
2. Install the dependency: `pip install -r requirements.txt`
3. Run: `python weather_logger.py`

## Skills practised

Python functions, lists of dictionaries, HTTP requests with the `requests`
library, JSON parsing, CSV writing, and error handling with `try/except`.

## Data source

[Open-Meteo](https://open-meteo.com) (free, no API key needed).

## Next steps

Run on a schedule, add more cities, and chart the logged data.
