import numpy as np
def bell_for_sum(dice, sides):
    # dice: how many dice are rolled and added up
    # sides: how many sides each die has, numbered 1 to sides
    # return [centre, width]: the mean of the total and its standard deviation
    
    mean = (1 + sides) / 2
    variance = np.mean([(x-mean)**2 for x in range(1, sides+1)])
    stddev = np.sqrt(variance)

    centre = dice * mean
    width = np.sqrt(dice) * stddev
    return [centre, width]
