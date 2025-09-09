import board
from digitalio import DigitalInOut, Direction, Pull
import matplotlib.pyplot as plt



dir(board)

#led = digitalio.DigitalInOut(board.G0)
#led.direction = digitalio.Direction.OUTPUT


switch = DigitalInOut(board.G0)
#switch.pull = Pull.UP

switch.direction = Direction.INPUT

max_index=100
index=0
xs=[0]
ys=[0]
ys_mean=[0]

try:
    while True:
        plt.axis([index-max_index, index, min(ys)-1, max(ys)+1])

        switch_state = switch.value
        if switch_state:
            yi=5
        else:
            yi=0

        ys.append(yi)
        xs.append(index)
        xs = xs[-max_index:]
        ys = ys[-max_index:]
        plt.plot(xs,ys,color="r")
        plt.pause(0.00001)

        index+=1
        #time.sleep(0.0)
except KeyboardInterrupt:
    exit()