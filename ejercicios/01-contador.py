from time import sleep

from machine import SPI, Pin
from ssd1306 import SSD1306_SPI

ANCHO = 128
ALTO = 64
TAM_CARACTER = 8

led_azul = Pin(2, Pin.OUT)
led_verde = Pin(4, Pin.OUT)
led_rojo = Pin(22, Pin.OUT)

leds = [led_azul, led_verde, led_rojo]

spi = SPI(2, baudrate=10_000_000, sck=Pin(18), mosi=Pin(23))
dc = Pin(16)
res = Pin(17)
cs = Pin(5)

pantalla = SSD1306_SPI(ANCHO, ALTO, spi, dc, res, cs)


def mostrar_centrado(texto):
    """Borra la pantalla y muestra el texto centrado.

    Args:
        texto: Texto a mostrar en una sola línea. Máximo 16
            caracteres; si es más largo, se corta.
    """
    x = (ANCHO - len(texto) * TAM_CARACTER) // 2
    y = (ALTO - TAM_CARACTER) // 2
    pantalla.fill(0)
    pantalla.text(texto, x, y)
    pantalla.show()


def parpadear(leds, duracion):
    """Prende y apaga varios LEDs al mismo tiempo.

    Args:
        leds: Lista de objetos Pin configurados como salida.
        duracion: Tiempo total del parpadeo en segundos. La mitad
            del tiempo los LEDs están prendidos y la otra mitad apagados.
    """
    pausa = duracion / 2
    encender(leds)
    sleep(pausa)
    apagar(leds)
    sleep(pausa)


def encender(leds):
    """Prende todos los LEDs de la lista."""
    for led in leds:
        led.on()


def apagar(leds):
    """Apaga todos los LEDs de la lista."""
    for led in leds:
        led.off()


for n in range(11):
    mostrar_centrado(str(n))
    parpadear(leds, 1)

mostrar_centrado("Listo")
