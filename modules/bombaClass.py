from machine import PWM, Pin
from time import sleep
import gc
from micropython import const

PWM_FREQ = const(1000)  # Frecuencia del PWM en HZ
pin_pwm = const(15)
pin_enable1 = const(14)
pin_enable2 = const(13)

class Bomba:
    __slots__ = ("pwm", "speed", "enable1", "enable2", "led_estatus")

    def __init__(self, pin=pin_pwm, freq=PWM_FREQ, enable1=pin_enable1, enable2=pin_enable2, led=True):
        # Excepciones puntuales: deja que fallen si el hardware no está presente
        self.pwm = PWM(Pin(pin))
        self.pwm.freq(freq)
        self.speed = 0
        self.enable1 = Pin(enable1, Pin.OUT)
        self.enable2 = Pin(enable2, Pin.OUT)
        self.led_estatus = Pin("LED", Pin.OUT) if led else None
        self.enable1.value(0)
        self.enable2.value(0)
        if self.led_estatus:
            self.led_estatus.value(1)

    def set_speed(self, speed):
        if speed < 0 or speed > 100:
            raise ValueError("La velocidad debe estar entre 0% y 100%")
        self.speed = speed
        duty_cycle = int((speed / 100) * 65535)
        self.pwm.duty_u16(duty_cycle)

    def go_on(self):
        self.enable1.value(1)
        self.enable2.value(0)
        # Evitar prints en producción para ahorrar memoria/CPU

    def stop(self):
        self.set_speed(0)

    def cleanup(self):
        try:
            self.pwm.deinit()
        except Exception:
            pass
        try:
            self.enable1.value(0)
            self.enable2.value(0)
        except Exception:
            pass
        # Forzar recolección si necesitas liberar memoria inmediatamente
        gc.collect()

    def check_bomba(self):
        # Evitar prints frecuentes; usar solo para debugging con serial
        while True:
            for duty in range(0, 65535, 100):
                self.pwm.duty_u16(duty)
                sleep(0.01)
            for duty in range(65535, 0, -100):
                self.pwm.duty_u16(duty)
                sleep(0.01)