class AbnormalBehaviour:
    def __init__(self, strain_threshold, acceleration_threshold, strain_measurement, acceleration_measurement):
        self.strain_threshold = strain_threshold
        self.acceleration_threshold = acceleration_threshold
        self.strain_measurement = strain_measurement
        self.acceleration_measurement = acceleration_measurement

    def __str__(self):
        return f'Strain Threshold: {self.strain_threshold}\nAcceleration Threshold: {self.acceleration_threshold}.'

    def strain_check(self, abnormal_count=0):

        for i in range(1, len(self.strain_measurement)):
            difference_between_strains = abs(self.strain_measurement[i] - self.strain_measurement[i - 1])

            if difference_between_strains > self.strain_threshold:
                abnormal_count += 1

        return abnormal_count

    def acceleration_check(self, abnormal_count=0):

        for i in range(1, len(self.acceleration_measurement)):
            difference_between_acceleration = abs(self.acceleration_measurement[i] - self.acceleration_measurement[i - 1])

            if difference_between_acceleration > self.acceleration_threshold:
                abnormal_count +=1 

        return abnormal_count

    def calculate_threshold(self, reference_strain_difference, reference_acceleration_difference):
        self.strain_threshold = reference_strain_difference * 2.5
        self.acceleration_threshold = reference_acceleration_difference * 3.0

        print (f'Strain Threshold: {round(self.strain_threshold, 3)}\nAcceleration Threshold: {round(self.acceleration_threshold, 3)}')

    


    
