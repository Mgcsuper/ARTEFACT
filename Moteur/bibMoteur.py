from PCA9685 import PCA9685
import time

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

    def Avancer(self, vitesse, temps):
        pwm.setDutycycle(self.PWMA, vitesse)
        pwm.setLevel(self.AIN1, 1)
        pwm.setLevel(self.AIN2, 0)
        pwm.setDutycycle(self.PWMB, vitesse)
        pwm.setLevel(self.BIN1, 1)
        pwm.setLevel(self.BIN2, 0)
        time.sleep(temps)

    def Reculer(self, vitesse, temps):
        pwm.setDutycycle(self.PWMA, vitesse)
        pwm.setLevel(self.AIN1, 0)
        pwm.setLevel(self.AIN2, 1)
        pwm.setDutycycle(self.PWMB, vitesse)
        pwm.setLevel(self.BIN1, 0)
        pwm.setLevel(self.BIN2, 1)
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
        time.sleep(0.5)


    def Stop(self):
        pwm.setDutycycle(self.PWMA, 0)
        pwm.setDutycycle(self.PWMB, 0)
        pwm.setLevel(self.AIN1, 0)
        pwm.setLevel(self.AIN2, 0)


Moteur = MotorDriver()

Moteur.Avancer(100,2)
Moteur.Tourner(1)
Moteur.Reculer(50,4)
Moteur.Tourner(0)
Moteur.Stop()