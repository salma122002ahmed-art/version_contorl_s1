"""
'digital_out.py'
===================================
Example of turning on and off a LED
from the Adafruit IO Python Client
"""
# Import standard python modules
import time

# Import Raspberry Pi GPIO library
import RPi.GPIO as GPIO 

# import Adafruit IO REST client.
from Adafruit_IO import Client, Feed, RequestError

# led set up
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering
GPIO.setup(8, GPIO.OUT, initial=GPIO.LOW) # Set pin 8 to be an output pin and set initial value to low (off)

# Set to your Adafruit IO key.
# Remember, your key is a secret,
# so make sure not to publish it when you publish this code!
ADAFRUIT_IO_KEY = 'ACTIVE KEY'

# Set to your Adafruit IO username.
# (go to https://accounts.adafruit.com to find your username)
ADAFRUIT_IO_USERNAME = 'USERNAME'

# Create an instance of the REST client.
aio = Client(ADAFRUIT_IO_USERNAME, ADAFRUIT_IO_KEY)

try: # if we have a 'digital' feed
    digital = aio.feeds('digital')
except RequestError: # create a digital feed
    feed = Feed(name="digital")
    digital = aio.create_feed(feed)
    # the created feed will be empty, so with no value aio.receive(digital.key) will result in 404 error
    # after creating the feed, send an intial value
    aio.send(digital.key, 0) 

try:
    while True:
        data = aio.receive(digital.key)
        if int(data.value) == 1:
            GPIO.output(8, GPIO.HIGH) # Turn on
            print('received <- ON\n')
        elif int(data.value) == 0:
            print('received <- OFF\n')
            GPIO.output(8, GPIO.LOW) # Turn off

        # timeout so we dont flood adafruit-io with requests
        time.sleep(0.5)
finally:
    GPIO.cleanup() # this ensures a clean exit  