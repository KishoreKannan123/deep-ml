import math
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mean = sum(values)/len(values)
    values = [abs(i-mean)**2 for i in values]
    return math.sqrt(sum(values)/len(values))
