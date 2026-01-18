# Copyright (c) 2025, BlackBerry Limited. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import rpi_gpio as GPIO  # Import the QNX Raspberry Pi GPIO module for controlling GPIO pins
import time  # Import the time module for adding delays
import requests

orig_low=0

"""def buttonPressed(pin):
    flag=0
    requests.post(url,json=payload,headers=headers)
    print("button pressed")
    print("hey Saad")
    if GPIO.input(20) == GPIO.LOW:
        if orig_low ==0:
            print("inside block 1")
            GPIO.output(16, GPIO.HIGH)
            GPIO.output(26, GPIO.LOW)
            flag=1
            orig_low=1
        else:
            if flag==0:
                print("inside block 2")
                GPIO.output(16, GPIO.LOW)
                GPIO.output(26,GPIO.HIGH)
                orig_low=0
        flag=0"""
url="http://route-message-security-saadrahmanwarsi-dev.apps.rm2.thpm.p1.openshiftapps.com/head/postmessage"

payload= {"message":"Glowing","response":100}

headers= {"Content-Type": "application/json"}


# Set GPIO pin 16 as an output pin
GPIO.setup(16, GPIO.OUT)

GPIO.setup(26, GPIO.OUT)

GPIO.setup(20,GPIO.IN,GPIO.PUD_UP)
 
#GPIO.add_event_detect(20,GPIO.BOTH, callback=buttonPressed)


# Initially set GPIO pin 16 to LOW (turning it OFF)
GPIO.output(16, GPIO.LOW)

GPIO.output(26,GPIO.HIGH)

#orig_low=0


# Infinite loop to blink the LED
while True:
    if GPIO.input(20)== GPIO.LOW:
        requests.post(url,json=payload,headers=headers)
        if orig_low==0:
            orig_low=1
            GPIO.output(16,GPIO.HIGH)
            GPIO.output(26,GPIO.LOW)
        else:
            if orig_low==1:
                orig_low=0
                GPIO.output(16,GPIO.LOW)
                GPIO.output(26,GPIO.HIGH)
        

#GPIO.output(16, GPIO.HIGH)  # Turn LED ON
#GPIO.output(26, GPIO.LOW)
#requests.post(url,json=payload,headers=headers)
#time.sleep(0.5)  # Wait for 0.5 seconds
 
#GPIO.output(16, GPIO.LOW)  # Turn LED OFF
#GPIO.output(26, GPIO.HIGH)
#requests.post(url,json=payload,headers=headers)
#time.sleep(0.5)  # Wait for 0.5 seconds
