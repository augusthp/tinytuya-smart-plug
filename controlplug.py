import json
import tinytuya

with open("devices.json") as f:
    dev = json.load(f)[0]
#Device ip and Key are set during intial run of tinytuya
plug = tinytuya.OutletDevice(dev["id"], dev["ip"], dev["key"], version=3.4)

print(plug.status())    # current DPS
is_on = plug.status()["dps"]["1"] #create is_on if plug is on
if is_on:
	plug.turn_off() #turn plug off if is_on exists
else:
	plug.turn_on() #is_on doesn't exist so turn plug on
