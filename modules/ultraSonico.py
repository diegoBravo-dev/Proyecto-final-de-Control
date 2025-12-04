import machine
from machine import Pin
import time
from micropython import const

pin_echo = const(12)
pin_trigger = const(11)


class UltraSonico:

    __slots__ = ("echo", "trigger", "echo_timeout_us")

    def __init__(self, pin_echo=pin_echo, pin_trigger=pin_trigger, echo_timeout_us=500*2*30):
        
        #Inicializamos pines
        self.echo = Pin(pin_echo, Pin.IN) 
        self.trigger = Pin(pin_trigger, Pin.OUT)

        self.trigger.value(0)  # Asegurarse de que el trigger esté apagado al inicio
        self.echo_timeout_us = echo_timeout_us #Aseguramos el timeout del sensor
        
    def send_pulse_and_wait(self):
        """
        Manda el pulso a trigger y se visualiza en echo
        Se usa el método de `machine.time_pulse_us()` para esperar el tiempo necesario hasta alguna respuesta.
        """
        self.trigger.value(0) # Estabiliza el sensor
        time.sleep_us(5)
        self.trigger.value(1)
        # manda un pulso de 10 us.
        time.sleep_us(10)
        self.trigger.value(0)
        try:
            pulse_time = machine.time_pulse_us(self.echo, 1, self.echo_timeout_us)
            return pulse_time
        except OSError as ex:
            if ex.args[0] == 110: # 110 = ETIMEDOUT
                raise OSError('Out of range')
            raise ex
    
    def distance_cm(self):
        """
        Get the distance in centimeters with floating point operations.
        It returns a float
        """
        pulse_time = self.send_pulse_and_wait()

        # To calculate the distance we get the pulse_time and divide it by 2 
        # (the pulse walk the distance twice) and by 29.1 becasue
        # the sound speed on air (343.2 m/s), that It's equivalent to
        # 0.034320 cm/us that is 1cm each 29.1us
        cms = (pulse_time / 2) / 29.1
        return cms