import modules.bibMoteur as Moteur
import time

M = Moteur.MotorDriver()

print(180)
M.Tourner_angle(180)
time.sleep(3)
print(360)
M.Tourner_angle(360)
time.sleep(3)
print(5)
M.Tourner_angle(5)
time.sleep(3)
print(10)
M.Tourner_angle(10)
