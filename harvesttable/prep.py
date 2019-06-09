"""Estimate when a ticket will be ready given the current queue depth."""
def ready_in_minutes(queue_prep_minutes, station_capacity=2):
    # tickets cook in parallel up to the station capacity
    if station_capacity < 1:
        station_capacity = 1
    waves = [queue_prep_minutes[i:i + station_capacity]
             for i in range(0, len(queue_prep_minutes), station_capacity)]
    return sum(max(w) for w in waves) if waves else 0
