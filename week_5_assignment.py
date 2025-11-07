def add_racer(racers, lap_times, new_racer, new_time):
    racers.append(new_racer)
    lap_times.append(new_time)
def disqualify_racer(racers, lap_times, racer_to_disqualify):
    if racer_to_disqualify in racers:
        racer_index=racers.index(racer_to_disqualify)
        racers.pop(racer_index)
        lap_times.pop(racer_index)
        return True
    else:
        return False
def get_fastest_laps(racers, lap_times, count):
    new_racers = racers[:]   
    new_lap_times = lap_times[:]
    fastest_racers = []
    i = 0  
    while i < count:              
        fastest_time = new_lap_times[0]
        fastest_index = 0
        j = 1
        while j < len(new_lap_times):
            if new_lap_times[j] < fastest_time:
                fastest_time = new_lap_times[j]
                fastest_index = j
            j += 1
        fastest_racers.append(new_racers[fastest_index])
        new_racers.pop(fastest_index)
        new_lap_times.pop(fastest_index)
        i += 1
    return fastest_racers
def manage_race_results(initial_racers,initial_times, new_racer_data,racer_to_disqualify,top_count):
    final_racers_list = initial_racers[:]
    lap_times = initial_times[:]
    add_racer(final_racers_list, lap_times, new_racer_data[0], new_racer_data[1])
    disqualify_racer(final_racers_list, lap_times, racer_to_disqualify)
    fastest_racer_names=get_fastest_laps(final_racers_list, lap_times, top_count)
    return final_racers_list, fastest_racer_names

final_racers_list,fastest_racer_names=manage_race_results(initial_racers=["Axel", "Blaze", "Cruz", "Dash", "Echo"],initial_times=[95.42, 94.88, 96.10, 95.90, 94.99],new_racer_data= ["Fang", 94.50],racer_to_disqualify="Dash",top_count=3)
print(f"Final racers list: {final_racers_list}")
print(f"Fastest racers list: {fastest_racer_names}")






