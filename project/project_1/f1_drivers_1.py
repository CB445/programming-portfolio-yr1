import sys
import os
from statistics import mean
from tabulate import tabulate

def read_file(lap_times_1):
    """Reads the file and returns its content as lines."""
    try:
        with open(lap_times_1, 'r') as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Error: The file '{lap_times_1}' does not exist.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

def parse_data(lines):
    """Parses the data from the file."""
    location = lines[0].strip()
    lap_times = {}

    for line in lines[1:]:
        driver_code = line[:3]
        try:
            time = float(line[3:].strip())
        except ValueError:
            print(f"Invalid time format in line: {line.strip()}")
            continue

        if driver_code not in lap_times:
            lap_times[driver_code] = []
        lap_times[driver_code].append(time)

    return location, lap_times

def load_driver_info(file):
    """Loads additional driver information from a file."""
    driver_info = {}
    try:
        with open(file, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 4:
                    code, team, car_number, name = parts
                    driver_info[code] = {
                        'team': team,
                        'car_number': car_number,
                        'name': name
                    }
    except FileNotFoundError:
        print(f"Driver information file '{file}' not found. Proceeding without additional info.")
    return driver_info

def calculate_statistics(lap_times):
    """Calculates statistics for lap times."""
    fastest_overall = None
    fastest_driver = None
    driver_stats = {}

    for driver, times in lap_times.items():
        fastest_time = min(times)
        average_time = mean(times)

        driver_stats[driver] = {
            'fastest_time': fastest_time,
            'average_time': average_time,
            'all_times': times
        }

        if fastest_overall is None or fastest_time < fastest_overall:
            fastest_overall = fastest_time
            fastest_driver = driver

    overall_average = mean([time for times in lap_times.values() for time in times])

    return fastest_driver, fastest_overall, driver_stats, overall_average

def display_results(location, fastest_driver, fastest_time, driver_stats, overall_average, driver_info):
    """Displays the results in a formatted table."""
    print(f"Grand Prix Location: {location}\n")
    print(f"Fastest Driver: {fastest_driver} ({driver_info.get(fastest_driver, {}).get('name', 'Unknown')})")
    print(f"Fastest Lap Time: {fastest_time:.3f} seconds\n")
    print(f"Overall Average Lap Time: {overall_average:.3f} seconds\n")

    # Prepare data for table
    table_data = []
    for driver, stats in sorted(driver_stats.items(), key=lambda x: x[1]['fastest_time']):
        info = driver_info.get(driver, {})
        table_data.append([
            driver,
            info.get('name', 'Unknown'),
            info.get('team', 'Unknown'),
            f"{stats['fastest_time']:.3f}",
            f"{stats['average_time']:.3f}",
            ", ".join(f"{t:.3f}" for t in stats['all_times'])
        ])

    headers = ["Driver Code", "Driver Name", "Team", "Fastest Time", "Average Time", "All Lap Times"]
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


def main():
    # Directory to look for lap time files
    directory = os.getcwd()  # Current working directory
    lap_time_files = [f for f in os.listdir(directory) if f.startswith("lap_times_") and f.endswith(".txt")]

    if not lap_time_files:
        print("No lap time files found in the directory.")
        sys.exit(1)

    driver_info_file = "driver_info.txt"  # Update with the actual driver info file if needed
    driver_info = load_driver_info(driver_info_file)

    # Process each lap time file
    for filename in sorted(lap_time_files):
        print(f"\nProcessing file: {filename}")
        lines = read_file(filename)
        location, lap_times = parse_data(lines)
        fastest_driver, fastest_time, driver_stats, overall_average = calculate_statistics(lap_times)
        display_results(location, fastest_driver, fastest_time, driver_stats, overall_average, driver_info)


if __name__ == "__main__":
    main()
