from skyfield.api import load, EarthSatellite
from skyfield.almanac import find_discrete


# TLE data
line1 = "1 43937U 19003F   19078.72632008  .00001541  00000-0  67261-4 0  9999"
line2 = "2 43937  97.2892 139.2924 0025720  36.6840  58.1783 15.23328199  9237"

satellite = EarthSatellite(line1, line2)


# Timescale
ts = load.timescale()
t0 = ts.utc(2019, 5, 10, 0)
t1 = ts.utc(2019, 5, 11, 0)   # Cover the next 24 hours


# Load ephemeris data for the Sun's position
eph = load("de421.bsp")


# Function to determine sunlight / eclipse
def is_illuminated(t):
    satellite_position = satellite.at(t)
    sunlit = satellite_position.is_sunlit(eph)

    return sunlit


# Evaluate every 0.0001 days (8.64 seconds)
is_illuminated.step_days = 0.0001


# Detect transitions between sunlight and eclipse
times, events = find_discrete(t0, t1, is_illuminated)


# Calculate and display sunlight durations
for i, (time, event) in enumerate(zip(times, events)):

    # Start of sunlight
    if event:

        # Check if the next event is the start of eclipse
        if i + 1 < len(events) and not events[i + 1]:

            illumination_duration = (
                times[i + 1].tt - time.tt
            ) * 86400

            illumination_minutes = illumination_duration / 60

            print(
                f"Illuminated from "
                f"{time.utc_strftime('%Y-%m-%d %H:%M:%S')} "
                f"for {illumination_minutes:.1f} minutes"
            )

# Note that the times are in UTC
