from PCA9685 import PCA9685
import time

Dir = [
    'forward',
    'backward',
]
pwm = PCA9685(0x40, debug=False)
pwm.setPWMFreq(50)


class MotorDriver():
    def __init__(self):
        self.PWMA = 0
        self.AIN1 = 1
        self.AIN2 = 2
        self.PWMB = 5
        self.BIN1 = 3
        self.BIN2 = 4

    def MotorRun(self, motor, index, speed):
        if speed > 100:
            return
        if(motor == 0):
            pwm.setDutycycle(self.PWMA, speed)
            if(index == Dir[0]):
                print ("1")
                pwm.setLevel(self.AIN1, 0)
                pwm.setLevel(self.AIN2, 1)
            else:
                print ("2")
                pwm.setLevel(self.AIN1, 1)
                pwm.setLevel(self.AIN2, 0)
        else:
            pwm.setDutycycle(self.PWMB, speed)
            if(index == Dir[0]):
                print ("3")
                pwm.setLevel(self.BIN1, 0)
                pwm.setLevel(self.BIN2, 1)
            else:
                print ("4")
                pwm.setLevel(self.BIN1, 1)
                pwm.setLevel(self.BIN2, 0)

    def Avancer(self, vitesse, temps):
        pwm.setDutycycle(self.PWMA, vitesse)
        pwm.setLevel(self.AIN1, 0)
        pwm.setLevel(self.AIN2, 1)
        pwm.setDutycycle(self.PWMB, vitesse)
        pwm.setLevel(self.BIN1, 0)
        pwm.setLevel(self.BIN2, 1)
        time.sleep(temps)

    def Reculer(self, vitesse, temps):
        pwm.setDutycycle(self.PWMA, vitesse)
        pwm.setLevel(self.AIN1, 1)
        pwm.setLevel(self.AIN2, 0)
        pwm.setDutycycle(self.PWMB, vitesse)
        pwm.setLevel(self.BIN1, 1)
        pwm.setLevel(self.BIN2, 0)
        time.sleep(temps)

    def Tourner(self, direction):
        # direction == 1 sens trigo, sinon sens antitrigo
        pwm.setDutycycle(self.PWMB, 50)
        pwm.setDutycycle(self.PWMA, 50)
        if direction == 0:
            pwm.setLevel(self.AIN1, 1)
            pwm.setLevel(self.AIN2, 0)

            pwm.setLevel(self.BIN1, 0)
            pwm.setLevel(self.BIN2, 1)
        elif direction == 1:
            pwm.setLevel(self.AIN1, 0)
            pwm.setLevel(self.AIN2, 1)

            pwm.setLevel(self.BIN1, 1)
            pwm.setLevel(self.BIN2, 0)
        time.sleep(2)


    def Stop(self, motor):
        pwm.setDutycycle(self.PWMA, 0)
        pwm.setDutycycle(self.PWMB, 0)

"""
print("this is a motor driver test code")
Motor = MotorDriver()

print("forward 2 s")
Motor.MotorRun(0, 'forward', 100)
Motor.MotorRun(1, 'forward', 100)
time.sleep(2)

print("backward 2 s")
Motor.MotorRun(0, 'backward', 100)
Motor.MotorRun(1, 'backward', 100)
time.sleep(2)

print("stop")
Motor.MotorStop(0)
Motor.MotorStop(1)
"""

Moteur = MotorDriver()

Moteur.Avancer(100,2)
Moteur.Tourner(1)
Moteur.Reculer(50,4)
Moteur.Tourner(0)
Moteur.Stop()