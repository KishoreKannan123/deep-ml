import math

def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mean = sum(values)/len(values)
    values = [abs(i-mean)**2 for i in values]
    return math.sqrt(sum(values)/len(values))

def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    average = sum(class_scores)/len(class_scores)
    std = spread(class_scores)
    return (score-average)/std
