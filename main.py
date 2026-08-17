import machine
import utime
import dht

#initialize DHT22 on GP17
sensor = dht.DHT22(machine.Pin(17))

while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        print("Tempreture: {:.1f} C  Humidity: {:.1f}%".format(temp, hum))
    except Exception as e:
        print("Error reading sensor:", e)

    utime.sleep(2)
