import time
from modules.PCA9685 import PCA9685

TEMPS_10 = 10   # temps pris pour faire 10 tour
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

    def Avancer(self, speed, temps):
        pwm.setDutycycle(self.PWMA, speed)
        pwm.setLevel(self.AIN1, 1)
        pwm.setLevel(self.AIN2, 0)
        pwm.setDutycycle(self.PWMB, speed)
        pwm.setLevel(self.BIN1, 1)
        pwm.setLevel(self.BIN2, 0)
        time.sleep(temps)

    def Reculer(self, speed, temps):
        pwm.setDutycycle(self.PWMA, speed)
        pwm.setLevel(self.AIN1, 0)
        pwm.setLevel(self.AIN2, 1)
        pwm.setDutycycle(self.PWMB, speed)
        pwm.setLevel(self.BIN1, 0)
        pwm.setLevel(self.BIN2, 1)
        time.sleep(temps)

    def Tourner(self, direction, temps):
        tmp = time.time()
        # direction == 1 sens trigo (à gauche), sinon sens antitrigo (droite)
        speed = 30
        pwm.setDutycycle(self.PWMB, speed) 
        pwm.setDutycycle(self.PWMA, speed)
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
        print(time.time()-tmp)
        time.sleep(temps - (time.time()-tmp))

    def Tourner_angle(self, angle): # angle en degré
        self.Stop()
        if angle > 0:
            dir = 1
        else :
            dir = 0
        tmp = (TEMPS_10/10)*(abs(angle) / 360)         # temps de rotation en s
        self.Tourner(dir, tmp)
        self.Stop()

    def run(self, forw, turn): # quand turn > ça tourne à droite (antitrigo)
        MASpeed = forw + turn
        MBSpeed = forw - turn
        if MASpeed < 0 :
            if MASpeed <= -100 :
                MASpeed = -100
            pwm.setLevel(self.AIN1, 0)
            pwm.setLevel(self.AIN2, 1)
            pwm.setDutycycle(self.PWMA, -MASpeed)
        else :
            if MASpeed >= 100 :
                MASpeed = 100
            pwm.setLevel(self.AIN1, 1)
            pwm.setLevel(self.AIN2, 0)
            pwm.setDutycycle(self.PWMA, MASpeed)

        if MBSpeed < 0 :
            if MBSpeed <= -100 :
                MBSpeed = -100
            pwm.setLevel(self.BIN1, 0)
            pwm.setLevel(self.BIN2, 1)
            pwm.setDutycycle(self.PWMB, -MBSpeed)
        else :
            if MBSpeed >= 100 :
                MBSpeed = 100
            pwm.setLevel(self.BIN1, 1)
            pwm.setLevel(self.BIN2, 0)
            pwm.setDutycycle(self.PWMB, MBSpeed)


    def Stop(self):
        pwm.setDutycycle(self.PWMA, 0)
        pwm.setDutycycle(self.PWMB, 0)





    def test1(self, num):
        pwm.setDutycycle(self.PWMA, 0)
        pwm.setDutycycle(self.PWMB, 0)
        

        if num == 1:
            pwm.setLevel(self.AIN1, 1)
            pwm.setLevel(self.AIN2, 0)
            for i in range(10):
                print('1')
                pwm.setDutycycle(self.PWMA, i*10)
                time.sleep(0.2)

        if num == 2:
            for i in range(10):
                pwm.setLevel(self.AIN1, 1)
                pwm.setLevel(self.AIN2, 0)
                print('2')
                pwm.setDutycycle(self.PWMA, i*10)
                time.sleep(0.2)

        if num == 3:
            for i in range(10):
                pwm.setLevel(self.AIN1, 0)
                pwm.setLevel(self.AIN2, 1)
                print('3')
                pwm.setDutycycle(self.PWMA, i*10)
                time.sleep(0.2)



    def test2(self, num):
        if num == 1:
            for i in range(10):
                self.run(i*10,0)
                time.sleep(0.2) 
            time.sleep(0.2)
            self.run (0,0)
            time.sleep(0.5)

        if num == 2:
            for i in range(10):
                self.run(0,i*10)
                time.sleep(0.2) 
            time.sleep(0.2)

            self.run (0,0)
            time.sleep(0.5)

        if num == 3:
            for i in range(10):
                self.run(i*10,i*10)
                time.sleep(0.2) 
            time.sleep(0.2)

            self.run (0,0)
            time.sleep(0.5)

        if num == 4:
            for i in range(5):
                self.run(i*10,0)
                time.sleep(0.2) 
            time.sleep(0.2)

            for i in range(5):
                self.run(50,i*10)
                time.sleep(0.2)
            time.sleep(0.2)

            self.run (0,0)
            time.sleep(0.2)


    
if __name__ == "__main__":
    M = MotorDriver()
    #M.test2(3)
    #time.sleep(0.5)
    #M.test2(4)
    #time.sleep(0.5)


    