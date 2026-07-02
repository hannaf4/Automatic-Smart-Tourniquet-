import busio
import board
import smbus
import time
from math import pow

# Install Library files by typing "sudo pip3 install adafruit-circuitpython-amg88xx" at the Terminal.


class Heart_Rate_Sensor(object):

    def __init__(self):
        self.millis = lambda: int(round(time.time() * 1000))
        self.numberOfBeats = 5
        self.temp = [0]*(self.numberOfBeats+1)
        self.temp[-1] = self.millis()
        self.counter = 0
        self.sub = -1
        self.data_effect = True
        self.bpm_value = -1
        self.max_heartpulse_duty = 2000

    def sum_bpm(self):
        if self.data_effect:
            self.bpm_value = (60*self.numberOfBeats*1000)/(self.temp[self.numberOfBeats]-self.temp[0])
        self.data_effect = True

    def interrupt(self,null):
        self.temp[self.counter] = self.millis()
        if self.counter == 0:
            self.sub = self.temp[self.counter]-self.temp[self.numberOfBeats]
        else:
            self.sub = self.temp[self.counter]-self.temp[self.counter-1]
        if self.sub > self.max_heartpulse_duty:
            self.data_effect = False
            self.counter = 0
            ##print("BPM: ???")
            self.initialize_array()
            #self.arrayInit()
        if self.counter == self.numberOfBeats and self.data_effect:
            self.counter = 0
            self.sum_bpm()
        elif self.counter != self.numberOfBeats and self.data_effect:
            self.counter += 1
        else:
            self.counter = 0
            self.data_effect = True

    def initialize_array(self):
        self.temp = [0] * (self.numberOfBeats+1)
        self.temp[-1] = self.millis()

    def heart_rate(self):
        return int(self.bpm_value)

   

        

