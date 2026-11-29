import csv 
from graphs import plot_strains
from graphs import plot_accelerations
from datetime import datetime #referenced from chatgpt on libraries 
from bridge_oop import AbnormalBehaviour


with open('Project files/Selected DiB/2023_02_20T03_10_53.csv', mode='r') as file:
    data = csv.DictReader(file)

    count = 0
    valid_count = 0 
    missing_count = 0
    timestamp_list = []
    total_strain_5 = 0
    total_strain_6 = 0
    total_strain_7 = 0
    total_strain_8 = 0
    total_strain_9 = 0
    total_strain_10 = 0
    total_acceleration_1 = 0
    total_acceleration_2 = 0
    total_acceleration_3 = 0
    total_acceleration_4 = 0
    total_acceleration_5 = 0
    acceleration_list_1 = []
    acceleration_list_2 = []
    acceleration_list_3 = []
    acceleration_list_4 = []
    acceleration_list_5 =[]
    strain_list_5 = []
    strain_list_6 = []
    strain_list_7 = []
    strain_list_8 = []
    strain_list_9 = []
    strain_list_10 = []

    for row in data:
        if row['ch_5'] == '':
            missing_count += 1
        elif row['ch_6'] == '':
            missing_count += 1
        elif row['ch_7'] == '':
            missing_count += 1
        elif row['ch_8'] == '':
            missing_count += 1
        elif row['ch_9'] == '':
            missing_count += 1
        elif row['ch_10'] == '':
            missing_count += 1
        elif row['ch_18'] == '':
            missing_count += 1
        elif row['ch_19'] == '':
            missing_count += 1
        elif row['ch_20'] == '':
            missing_count += 1
        elif row['ch_21'] == '':
            missing_count += 1
        elif row['ch_22'] == '':
            missing_count += 1
        else: 
            try:
                timestamp = datetime.fromisoformat(row['ts']) #referenced from chatgpt for libraries in order to shorten the timestamp into a single time.
                strain_5 = float(row['ch_5'])
                strain_6 = float(row['ch_6'])
                strain_7 = float(row['ch_7'])
                strain_8 = float(row['ch_8'])
                strain_9 = float(row['ch_9'])
                strain_10 = float(row['ch_10'])
                acceleration_1 = float(row['ch_18'])
                acceleration_2 = float(row['ch_19'])
                acceleration_3 = float(row['ch_20'])
                acceleration_4 = float(row['ch_21'])
                acceleration_5 = float(row['ch_22'])
                print('Timestamp:', timestamp, 'Acceleration 1 (m/s^2):', acceleration_1, 'Acceleration 2 (m/s^2):', acceleration_2, 'Acceleration 3 (m/s^2):', acceleration_3, 'Acceleration 4 (m/s^2):', acceleration_4, 'Acceleration 5 (m/s^2):', acceleration_5)
                
                valid_count += 1

                total_strain_5 += strain_5
                total_strain_6 += strain_6
                total_strain_7 += strain_7
                total_strain_8 += strain_8
                total_strain_9 += strain_9
                total_strain_10 += strain_10
                total_acceleration_1 += acceleration_1
                total_acceleration_2 += acceleration_2
                total_acceleration_3 += acceleration_3
                total_acceleration_4 += acceleration_4
                total_acceleration_5 += acceleration_5

                timestamp_list.append(timestamp)

                acceleration_list_1.append(acceleration_1)
                acceleration_list_2.append(acceleration_2)
                acceleration_list_3.append(acceleration_3)
                acceleration_list_4.append(acceleration_4)
                acceleration_list_5.append(acceleration_5)

                strain_list_5.append(strain_5)
                strain_list_6.append(strain_6)
                strain_list_7.append(strain_7)
                strain_list_8.append(strain_8)
                strain_list_9.append(strain_9)
                strain_list_10.append(strain_10)

            except ValueError:
                print('Nonnumerical measurement found!')

    print(valid_count)
#else: try, except was a concept I added to the code from ChatGPT to optimize and clean the data correctly. 

    if valid_count > 0:
        average_acceleration_1 = total_acceleration_1/valid_count
        average_acceleration_2 = total_acceleration_2/valid_count
        average_acceleration_3 = total_acceleration_3/valid_count
        average_acceleration_4 = total_acceleration_4/valid_count
        average_acceleration_5 = total_acceleration_5/valid_count
        average_strain_5 = total_strain_5/valid_count
        average_strain_6 = total_strain_6/valid_count
        average_strain_7 = total_strain_7/valid_count
        average_strain_8 = total_strain_8/valid_count
        average_strain_9 = total_strain_9/valid_count
        average_strain_10 = total_strain_10/valid_count

        print(f'Total Acceleration 1: {round(total_acceleration_1, 4)}\nTotal Acceleration 2: {round(total_acceleration_2, 4)}\nTotal Acceleration 3: {round(total_acceleration_3, 4)}\nTotal Acceleration 4: {round(total_acceleration_4, 4)}\nTotal Acceleration 5: {round(total_acceleration_5, 4)}')
        print(f'Total Strain 5: {total_strain_5}\nTotal Strain 6: {total_strain_6}\nTotal Strain 7: {total_strain_7}\nTotal Strain 8: {total_strain_8}\nTotal Strain 9: {total_strain_9}\nTotal Strain 10: {total_strain_10}')

        print(f'Minimum Acceleration 1: {min(acceleration_list_1)}\nMaximun acceleration 1: {max(acceleration_list_1)}')
        print(f'Minimum Acceleration 2: {min(acceleration_list_2)}\nMaximum Acceleration 2: {max(acceleration_list_2)}')
        print(f'Minimum Acceleration 3: {min(acceleration_list_3)}\nMaximun acceleration 3: {max(acceleration_list_3)}')
        print(f'Minimum Acceleration 4: {min(acceleration_list_4)}\nMaximum acceleration 4: {max(acceleration_list_4)}')
        print(f'Minimum Acceleration 5: {min(acceleration_list_5)}\nMaximum acceleration 5: {max(acceleration_list_5)}')
        
        print(f'Minimum Strain 5: {min(strain_list_5)}\nMaximum Strain 5: {max(strain_list_5)}')
        print(f'Minimum Strain 6: {min(strain_list_6)}\nMaximum Strain 6: {max(strain_list_6)}')
        print(f'Minimum Strain 7: {min(strain_list_7)}\nMaximun Strain 7: {max(strain_list_7)}')
        print(f'Minimum Strain 8: {min(strain_list_8)}\nMaximum Strain 8: {max(strain_list_8)}')
        print(f'Minimum Strain 9: {min(strain_list_9)}\nMaximum Strain 9: {max(strain_list_9)}')
        print(f'Minimum Strain 10: {min(strain_list_10)}\nMaximum Strain 10: {max(strain_list_10)}')

        print(f'Average Strain 5: {round(average_strain_5, 4)}')
        print(f'Average Strain 6: {round(average_strain_6, 4)}')
        print(f'Average Strain 7: {round(average_strain_7, 4)}')
        print(f'Average Strain 8: {round(average_strain_8, 4)}')
        print(f'Average Strain 9: {round(average_strain_9, 4)}')
        print(f'Average Strain 10: {round(average_strain_10, 4)}')

        print(f'Average Acceleration 1: {round(average_acceleration_1, 4)}')
        print(f'Average Acceleration 2: {round(average_acceleration_2, 4)}')
        print(f'Average Acceleration 3: {round(average_acceleration_3, 4)}')
        print(f'Average Acceleration 4: {round(average_acceleration_4, 4)}')
        print(f'Average Acceleration 5: {round(average_acceleration_5, 4)}')

    else:
        print('No measurement found!')

reference_strain_difference = 0
reference_acceleration_difference = 0

for i in range(1, len(strain_list_10)):
    strain_difference = abs(strain_list_10[i] - strain_list_10[i - 1])

    if strain_difference > reference_strain_difference:
        reference_strain_difference = strain_difference
for i in range(1, len(acceleration_list_5)):
    acceleration_difference = abs(acceleration_list_5[i] - acceleration_list_5[i - 1])   

    if acceleration_difference > reference_acceleration_difference:
        reference_acceleration_difference = acceleration_difference

print(f'Reference Strain Difference: {reference_strain_difference}\nReference Acceleration Difference: {reference_acceleration_difference}')

if valid_count > 1:
    sensor = AbnormalBehaviour(0, 0, strain_list_10, acceleration_list_5)
    sensor.calculate_threshold(reference_strain_difference, reference_acceleration_difference)
#   print('Abnormal Changes in Strain: {sensor.strain_check()}\nAbnormal Changes in Acceleration: {sensor.acceleration_check()})


if valid_count > 0:
    plot_strains(timestamp_list, strain_list_5,strain_list_6,strain_list_7, strain_list_8, strain_list_9, strain_list_10)
    plot_accelerations(timestamp_list, acceleration_list_1, acceleration_list_2, acceleration_list_3, acceleration_list_4, acceleration_list_5)
else:
    pass

    
