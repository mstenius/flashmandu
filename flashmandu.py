#!/usr/bin/python

# Requires:
# The python-broadlink package
# A Broadlink SmartPlug (such as a Clas Ohlson smart plug) available on the network.

import broadlink
import time
import urllib
import json

city = "Kathmandu"
openweather_key = "" # Put your OpenWeatherMap API key here

def sunny_and_clear(city):
    url = "http://api.openweathermap.org/data/2.5/weather?q=" + city + "&APPID=" + openweather_key
    response = urllib.urlopen(url)
    json_str = response.read()
    weather_data = json.loads(json_str)
    
    sky = weather_data["weather"][0]["main"]
    print "Sky in " + city + " is: " + sky

    data_time = weather_data["dt"]
    sunrise = weather_data["sys"]["sunrise"]
    sunset = weather_data["sys"]["sunset"]
    sun_is_up = (data_time > sunrise) & (data_time < sunset)
    if sun_is_up:
        print "Sun in " + city + " is: Up"
    else:
        print "Sun in " + city + " is: Down"
        
    return (sky == "Clear" and sun_is_up)
    # return (sky != "Clear" and not sun_is_up)
    

devices = broadlink.discover(timeout=3)
if len(devices) > 0:
    # Just assume the first is the one we want
    if devices[0].auth():
        if sunny_and_clear(city):
            devices[0].set_power(True)
        else:
            devices[0].set_power(False)
    else:
        print "Broadcom device authentication failed."
else:
    print "No Broadcom device found."
