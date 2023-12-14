import modules.bibMoteur as Moteur
import time

def test_angle():
    print('in test_angle')
    M = Moteur.MotorDriver()

    print(180)
    M.Tourner_angle(180)
    time.sleep(3)
    print(360)
    M.Tourner_angle(360)
    time.sleep(3)
    print(10)
    M.Tourner_angle(10)
    time.sleep(3)
    print(-10)
    M.Tourner_angle(-10)
    
