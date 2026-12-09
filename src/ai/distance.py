import math

def calculate_distacnce(position1,  position2):
    x =  position2[0] - position1[0]
    y = position2[1] - position1[1]

    distance =  math.sqrt(x**2 + y**2) 
    return distance