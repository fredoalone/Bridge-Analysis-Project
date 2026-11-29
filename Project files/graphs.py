import matplotlib.pyplot as plot 

def plot_strains(timestamp_list, strain_list_5, strain_list_6, strain_list_7, strain_list_8, strain_list_9, strain_list_10):
    plot.figure()
    plot.xlabel('Time (secs)')
    plot.ylabel('Strains')

    plot.plot(timestamp_list, strain_list_5, label='SG5')
    plot.plot(timestamp_list, strain_list_6, label='SG6')
    plot.plot(timestamp_list, strain_list_7, label='SG7')
    plot.plot(timestamp_list, strain_list_8, label='SG8')
    plot.plot(timestamp_list, strain_list_9, label='SG9')
    plot.plot(timestamp_list, strain_list_10, label='SG10')

    plot.legend()
    plot.grid(True)
    plot.show()

def plot_accelerations(timestamp_list, acceleration_list_1, acceleration_list_2, acceleration_list_3, acceleration_list_4, acceleration_list_5):
    plot.figure()
    plot.xlabel('Time (secs)')
    plot.ylabel('Accelerations (m/s^2)')

    plot.plot(timestamp_list, acceleration_list_1, label='A1')
    plot.plot(timestamp_list, acceleration_list_2, label='A2')
    plot.plot(timestamp_list, acceleration_list_3, label='A3')
    plot.plot(timestamp_list, acceleration_list_4, label='A4')
    plot.plot(timestamp_list, acceleration_list_5, label='A5')

    plot.legend()
    plot.grid(True)
    plot.show()