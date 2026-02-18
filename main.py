import csv
import re
from data import eras
with open('tracker.csv', mode ='r') as file:
    csvFile = csv.DictReader(file)
    for idx, era in enumerate(eras):
        print(f"{idx}: {era}")
    start = input("Enter the number of the starting era: ")
    start = int(start) if start.isdigit() and int(start) in range(len(eras)) else 0
    print(f"Starting from {eras[start]} era...")
    end = input("Enter the number of the ending era: ")
    end = int(end) if end.isdigit() and int(end) in range(len(eras)) else len(eras)-1
    print(f"Through to {eras[end]} era.")
    target_bpm = input("Enter the target BPM: ")
    target_bpm = int(target_bpm) if target_bpm.isdigit() and int(target_bpm) in range(999) else 0
    print(f"Targeting {target_bpm} BPM...")
    deviation = input("Enter the allowed BPM deviation above and below the target: ")
    deviation = int(deviation) if deviation.isdigit() and int(deviation) in range(999) else 0
    print(f"Allowing for {deviation} BPM deviation...")
    target_time = input("Enter the required time signature (Leave blank for 4/4. Note 3/4 != 6/8): ")
    target_time = '4/4' if target_time == '' else target_time
    print(f"Filtered to {target_time} time signature...")
    for line in csvFile:
        time_valid = line['TIME'] == target_time
        if not time_valid: continue
        bpm = re.split(r'[-*/\s]+', line['BPM'])[0] # deals with empty '- -' case as well. NOTE: only takes the first bpm if there are multiple.
        try:
            bpm = float(bpm)
        except ValueError:
            continue
        bpm_valid = bpm >= (target_bpm-deviation) and bpm <= target_bpm+deviation
        if not bpm_valid: continue
        # print(f"{bpm} is between {bpm-deviation} and {bpm+deviation}")
        era_valid = line['Era'] in eras[start:end+1]
        if not era_valid: continue
        # print(f'{line}, {bpm=}, {bpm_valid=}')
        print(line)
        pass