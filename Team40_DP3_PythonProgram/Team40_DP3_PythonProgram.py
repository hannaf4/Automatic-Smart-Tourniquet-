
'''
Team 40

Name: Andrew Su (sua16)
Name: Fady Hanna (hannaf4)

Date: March 1st, 2024


'''



# Importing sensory library and setting up input and output devices
import time
from sensor_library import *
import RPi.GPIO as GPIO   

sensor = Heart_Rate_Sensor()
sensor.initialize_array()

from gpiozero import Motor
import sys

from gpiozero import Buzzer
import sys
buzzer = Buzzer(27)

from gpiozero import Button
import sys 
button = Button(23)

motor = Motor(forward = 16, backward = 12)
GPIO.setmode(GPIO.BCM)
GPIO.setup(17, GPIO.IN, pull_up_down = GPIO.PUD_UP)
GPIO.setwarnings(False)
GPIO.add_event_detect(17, GPIO.RISING,sensor.interrupt)

# Function to get heart rate from sensor
def heart_rate_function():
    heart_rate = sensor.heart_rate()
    return heart_rate

# Function to collect a rolling average of heart rates
def rolling():
    heart_rate_list = []
    error = False
    for i in range(5):      # Collect heart rate data fo 5 itterations
        heart_rate_data = heart_rate_function()     # Get heart rate data
        heart_rate_list.append(heart_rate_data)
        time.sleep(1)       # Sleep function to prevent overlap in data input 
        if heart_rate_data < 0:     # Check if heat rate data is invalid
            error = True
    
    if error:
        return None     # Invalid data returns as "None" (No value) 
        
    else:
        average = sum(heart_rate_list)/len(heart_rate_list)  
        return average          
    time.sleep(5)

# Function to control the tightening mechanism based on average heart rate        
def tightening_function(heart_rate):
    
    if heart_rate > 70:     # Heart rate must be greater than 70 to activate tightening mechanism  
        buzzer.on()     # Activates buzzer once to indicate tightening 
        time.sleep(0.5)
        buzzer.off()
        time.sleep(0.5)
        motor.forward()
        return "\tRotating\tOn"     # Return motor and buzzer status
       
    else:
        motor.stop()
        return "\tOff\t\tOff"       # Return motor and buzzer status
        time.sleep(3)

# Function to print the table
def table(measured_average, direction):
    if measured_average == 'N/A': 
        print(measured_average,"\t\t\t" ,direction)     # Different print function if "measured_average" is a string
    else: 
        print('{:.2f}'.format(float(measured_average)), "\t\t\t" ,direction)        # Format average to 2 decimal places

# Main function
def main():
    print("Average Heart Rate\t\tMotor\t\tBuzzer")          # Print headers for the structure of the table
  

# While loop to monitor the button state
    while button.is_pressed == False:
        measured_heart_rate = rolling()     # Get rolling average of heart rate
        if measured_heart_rate is not None:     # Determines if measured heart rate has errors in its measurements  
            average_heart_rate = (measured_heart_rate)            
            motor_direction = tightening_function(average_heart_rate)       # Determine the direction of the motor based on heart rate   
            table(average_heart_rate, motor_direction)      # Indicates average heart rate, motor and buzzer status in table 
            time.sleep(1)
        else:
            table("N/A","\tOff\t\tOff")  # If heart rate is not available, print "N/A", and motor and buzzer status in table 


    
    table("N/A", "\tRotating\tOn")      # Indicates average heart rate, motor and buzzer status in table 
    for i in range(3):      # Activates buzzer three times to inidcate loosening  
        buzzer.on()
        time.sleep(0.5)  
        buzzer.off()
        time.sleep(0.5)
    motor.backward()
    time.sleep(5)
    motor.stop()
    table("N/A","\tOff\t\toff")     # Indicates mechanism is off in table 
        


        
            
            

        



