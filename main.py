from modules.bombaClass import Bomba
from modules.ultraSonico import UltraSonico
from time import sleep

bomba = Bomba()

sensor = UltraSonico()

while True:
    distance = sensor.distance_cm()
    print('Distance:', distance, 'cm')
    sleep(1)