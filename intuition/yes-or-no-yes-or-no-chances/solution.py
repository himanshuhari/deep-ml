import numpy as np
import math 

def chance_yes(score):

    return ((math.exp(score))/(math.exp(score)+1))
    
    
    # score: one number, positive leans yes, negative leans no
    # return the chance of yes
    pass
