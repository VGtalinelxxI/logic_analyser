import board
from digitalio import DigitalInOut, Direction, Pull
import matplotlib.pyplot as plt
import time


dir(board)

#led = digitalio.DigitalInOut(board.G0)
#led.direction = digitalio.Direction.OUTPUT


switch = DigitalInOut(board.G0)
#switch.pull = Pull.UP

switch.direction = Direction.INPUT

record_length=2 #seconds
index=0
xs=[0]
ys=[0]
ys_mean=[0]

try:
    while not switch.value:
        pass
    t_start=time.time()
    while(time.time()-t_start<record_length):
        ys.append(switch.value)
        xs.append(time.time())
    t_end=time.time()
    plt.axis([t_start, t_end, min(ys)-1, max(ys)+1])
    plt.plot(xs,ys,color="r")
    plt.show()
except KeyboardInterrupt:
    exit()

