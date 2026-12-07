from time import sleep

from machine import SPI, Pin
from ssd1306 import SSD1306_SPI

# Pantalla
ANCHO = 128
ALTO = 64
TAM_CARACTER = 8
Y_CENTRO = (ALTO - TAM_CARACTER) // 2

# Pines
PIN_LED_VERDE = 4
PIN_LED_ROJO = 22
PIN_SCK = 18
PIN_MOSI = 23
PIN_DC = 16
PIN_RES = 17
PIN_CS = 5

# Comportamiento
TEXTO = "Hello World!"
VUELTAS = 3
PAUSA_ENTRE_VUELTAS = 0.5
TIEMPO_LISTO = 2

led_verde = Pin(PIN_LED_VERDE, Pin.OUT)
led_rojo = Pin(PIN_LED_ROJO, Pin.OUT)

spi = SPI(2, baudrate=10_000_000, sck=Pin(PIN_SCK), mosi=Pin(PIN_MOSI))
dc = Pin(PIN_DC)
res = Pin(PIN_RES)
cs = Pin(PIN_CS)

pantalla = SSD1306_SPI(ANCHO, ALTO, spi, dc, res, cs)


def limpiar_pantalla():
    """Borra la pantalla."""
    pantalla.fill(0)
    pantalla.show()


def mostrar_centrado(texto):
    """Borra la pantalla y muestra el texto centrado.

    Args:
        texto: Texto a mostrar en una sola línea. Máximo 16
            caracteres; si es más largo, se corta.
    """
    x = (ANCHO - len(texto) * TAM_CARACTER) // 2
    pantalla.fill(0)
    pantalla.text(texto, x, Y_CENTRO)
    pantalla.show()


def desplazar_derecha(texto, paso=2, pausa=0.02):
    """Desplaza el texto de izquierda a derecha en un solo recorrido.

    Al terminar, deja la pantalla limpia.

    Args:
        texto: Texto a mostrar en una sola línea.
        paso: Píxeles que avanza el texto en cada cuadro.
        pausa: Segundos de espera entre cuadros.
    """
    x_inicio = -len(texto) * TAM_CARACTER

    for x in range(x_inicio, ANCHO, paso):
        pantalla.fill(0)
        pantalla.text(texto, x, Y_CENTRO)
        pantalla.show()
        sleep(pausa)

    limpiar_pantalla()


def main():
    for _ in range(VUELTAS):
        led_rojo.on()
        desplazar_derecha(TEXTO)
        led_rojo.off()
        sleep(PAUSA_ENTRE_VUELTAS)

    led_verde.on()
    mostrar_centrado("Listo")
    sleep(TIEMPO_LISTO)
    led_verde.off()
    limpiar_pantalla()


if __name__ == "__main__":
    main()
