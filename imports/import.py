import os 
import sys
import time
import board
import numpy as np
import matplotlib.pyplot as plt
from analogio import AnalogIn
import argparse

index=0
max_index=40

current_probe = AnalogIn(board.G2)
tension_probe = AnalogIn(board.G1)
temp_probe = AnalogIn(board.G3)

def get_temperature(raw):
    Voutput = ((raw)/65536)*5
    R1=5100
    R1=1000
    Rt=R1*Voutput/(5-Voutput)
    R0=100 #100ohm at 0 degree
    alpha=0.00385
    temp=((Rt/R0)-1)/alpha
    return temp

def mean(lst): 
    return sum(lst) / len(lst) 


Ts=[0]
xs=[0]

while True:
    plt.axis([index-max_index, index, min(Ts)-1, max(Ts)+1])

    AvalT = temp_probe.value
    print(AvalT)
    temperature = get_temperature(AvalT)

    Ts.append(temperature)
    xs.append(index)

    Ts = Ts[-max_index:]
    xs = xs[-max_index:]

    plt.plot(xs,Ts,color="r")

    index+=1

    #print("V = {}, I = {}".format(tension,current))
    plt.pause(0.0005)

    #time.sleep(0.0)