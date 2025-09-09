import board
import digitalio
dir(board)

#led = digitalio.DigitalInOut(board.G0)
#led.direction = digitalio.Direction.OUTPUT

switch = digitalio.DigitalInOut(board.G0)
switch.direction = digitalio.Direction.INPUT
switch.drive_mode = digitalio.DriveMode.PUSH_PULL
switch.pull = digitalio.Pull.UP