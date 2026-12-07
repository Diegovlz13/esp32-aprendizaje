# Guía rápida: ESP32 con MicroPython

## Rutina diaria

### Mac

```bash
cd ~/Documents/esp32
source .venv/bin/activate
code .
```

- Puerto: `/dev/cu.usbserial-130`
- Ver puertos: `ls /dev/cu.*`

### Windows (PowerShell)

```powershell
cd $HOME\Desktop\esp32
.venv\Scripts\Activate.ps1
code .
```

- Puerto: `COM11`
- Ver puertos: Administrador de dispositivos → **Ports (COM & LPT)**

> Si el puerto cambia (otro USB, reconexión), actualízalo en los comandos.

---

## Flujo de trabajo por ejercicio

Siempre desde la raíz del proyecto (`esp32`), con el entorno activo.

1. **Guarda** el archivo (`Cmd + S` / `Ctrl + S`).
2. **Formatea y revisa** con `ruff`.
3. **Corre** en la placa.
4. **Detén** con `Ctrl + C`.

### Mac

```bash
ruff format ejercicios/archivo.py
ruff check --fix ejercicios/archivo.py
mpremote connect /dev/cu.usbserial-130 run ejercicios/archivo.py
```

### Windows (PowerShell)

```powershell
ruff format ejercicios\archivo.py
ruff check --fix ejercicios\archivo.py
mpremote connect COM11 run ejercicios\archivo.py
```

---

## Ruff: formato y revisión de código

### Comandos

| Comando | Qué hace |
|---|---|
| `ruff format` | Corrige el formato (espacios, líneas en blanco, comillas). **Modifica el archivo.** |
| `ruff check` | Busca errores (imports, variables no definidas, etc.) y solo los reporta. |
| `ruff check --fix` | Además, corrige automáticamente los errores marcados con `[*]`. |

### Mac

```bash
# Un archivo
ruff format ejercicios/archivo.py
ruff check --fix ejercicios/archivo.py

# Todos los ejercicios
ruff format ejercicios/
ruff check --fix ejercicios/

# Todo el proyecto
ruff format .
ruff check --fix .
```

### Windows (PowerShell)

```powershell
# Un archivo
ruff format ejercicios\archivo.py
ruff check --fix ejercicios\archivo.py

# Todos los ejercicios
ruff format ejercicios\
ruff check --fix ejercicios\

# Todo el proyecto
ruff format .
ruff check --fix .
```

### Notas

- **Córrelo desde la raíz (`esp32`).** Si lo corres dentro de otra carpeta, ahí se crea la carpeta `.ruff_cache`.
- **Para tu código, usa `ejercicios/`.** Con `.` también se revisa `lib/ssd1306.py`, que no es tuyo y puede marcar errores que no te tocan.
- **`E902`** significa que no encontró el archivo: revisa la ruta y la carpeta en la que estás.
- **Mensajes comunes:**
  - `I001`: imports desordenados. Se corrige con `--fix`.
  - `F821`: nombre no definido; por ejemplo, usar una variable local de otra función.
  - `All checks passed!`: todo en orden.

---

## Comandos y teclas

| Acción | Comando o tecla |
|---|---|
| Correr un archivo (sin guardarlo en la placa) | `mpremote connect <puerto> run archivo.py` |
| Detener el programa | `Ctrl + C` |
| Abrir la REPL | `mpremote connect <puerto> repl` |
| Salir de la REPL | `Ctrl + ]` |
| Modo pegar en la REPL | `Ctrl + E` … `Ctrl + D` |
| Ver archivos en la placa | `mpremote connect <puerto> ls :` |
| Instalar un paquete en la placa | `mpremote connect <puerto> mip install <paquete>` |
| Repetir el último comando | `Flecha arriba` + `Enter` |
| Limpiar la terminal | `clear` (Mac) / `Ctrl + L` o `cls` (Windows) |
| Salir del entorno virtual | `deactivate` |
| Abrir VS Code en la carpeta | `code .` |
| Reiniciar la placa | Botón **EN** |

> Los `:` en mpremote indican una ruta **dentro de la placa**.

---

## Configurar el proyecto en una computadora nueva

### 1. Entorno virtual

```bash
# Mac
python3 -m venv .venv --prompt esp32
source .venv/bin/activate

# Windows
python -m venv .venv --prompt esp32
.venv\Scripts\Activate.ps1
```

### 2. Paquetes

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Si no hay `requirements.txt`:

```bash
python -m pip install mpremote esptool micropython-esp32-stubs ruff
```

Para actualizar la lista después de instalar algo nuevo:

```bash
python -m pip freeze > requirements.txt
```

> Usa siempre `python -m pip` en lugar de `pip` para instalar en el Python correcto.

### 3. VS Code

1. Instala la extensión **Python** (Microsoft).
2. `Cmd/Ctrl + Shift + P` → **Python: Select Interpreter** → elige `.venv`.
3. Revisa `.vscode/settings.json`:

```json
{
    "python.analysis.diagnosticSeverityOverrides": {
        "reportMissingModuleSource": "none"
    },
    "python.analysis.extraPaths": ["lib"]
}
```

4. `lib/ssd1306.py`: copia del driver **solo para el autocompletado** del editor (de micropython-lib en GitHub). No se sube a la placa.

---

## Estructura del proyecto

```
esp32/
├── .venv/              # Entorno virtual (uno por computadora, no se comparte)
├── .vscode/            # Configuración de VS Code
├── ejercicios/         # Ejercicios numerados
├── lib/                # Drivers para el editor (autocompletado)
├── guia-esp32.md
└── requirements.txt    # Paquetes del entorno
```

- `.venv` **no se mueve ni se renombra**: si cambias la carpeta, bórralo y créalo de nuevo.
- `.ruff_cache` se crea solo; se puede borrar.

---

## Hardware

### Placa

- **Chip:** ESP32-D0WD-V3 (ESP32 clásico), 4 MB de flash.
- **USB-serial:** CH340 (en Windows requiere el driver `CH341SER` de wch-ic.com).
- **Firmware:** MicroPython `ESP32_GENERIC`, grabado en `0x1000`.
- **Voltaje de los pines:** **3.3 V** (no tolera 5 V).

### Pines en uso

| Pin | Uso |
|---|---|
| GPIO 2 | LED azul integrado |
| GPIO 4 | LED verde |
| GPIO 22 | LED rojo |
| GPIO 18 | OLED D0 (SCK) |
| GPIO 23 | OLED D1 (MOSI) |
| GPIO 17 | OLED RES |
| GPIO 16 | OLED DC |
| GPIO 5 | OLED CS |
| 3V3 / GND | Alimentación OLED (GND por el riel azul) |

### Pines

| Tipo | Pines |
|---|---|
| Seguros para salida | 4, 13, 14, 21, 22, 25, 26, 27, 32, 33 |
| Reservar para I2C (sensores) | 21 (SDA), 22 (SCL) |
| Evitar (afectan el arranque) | 0, 2, 12, 15 |
| Solo entrada | 34, 35, 36 (VP), 39 (VN) |
| No usar | 1 (TX0), 3 (RX0), 6–11 |

### Pantalla OLED

- SSD1306, 0.96", 128×64, monocromática blanca, **SPI de 7 pines**.
- Driver: `mpremote connect <puerto> mip install ssd1306` (una vez por placa).
- Fuente: 8×8 px → **16 caracteres por línea**, **8 líneas**.
- Siempre: `fill(0)` → dibujar → `show()`.

### LED externo

```
GPIO → resistencia 220–330 Ω → patita larga (+)
patita corta (−) → GND
```

### Protoboard

- Cada fila numerada tiene **dos grupos de 5 orificios**, uno a cada lado del canal central.
- Solo los orificios del **mismo grupo** están conectados.
- **Conecta y desconecta cables con el USB desconectado.**

---

## Si algo falla

| Error | Causa probable | Solución |
|---|---|---|
| `failed to access ...` / puerto ocupado | Otra REPL o programa usa el puerto | Cierra la REPL (`Ctrl + ]`); en Mac: `lsof <puerto>` |
| `command not found` / `is not recognized` | Entorno no activo | Activa el `.venv` |
| `No such file` / `E902` en ruff | Carpeta incorrecta | Revisa con `pwd` y `ls`; usa la ruta desde la raíz |
| `bad interpreter` | `.venv` movido o renombrado | `rm -r .venv` y créalo de nuevo |
| `running scripts is disabled` (Windows) | Política de PowerShell | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| `CERTIFICATE_VERIFY_FAILED` (Mac) | Python sin certificados | `open "/Applications/Python 3.14/Install Certificates.command"` |
| `Connecting....` sin avanzar (esptool) | La placa no entra en modo descarga | Mantén presionado **BOOT** |
| La pantalla no prende y no hay error | Cableado | Revisa VCC/GND y que cada cable esté en el mismo grupo de 5 que su pin |
| Subrayado en `machine` | Intérprete equivocado o faltan stubs | Selecciona `.venv` e instala `micropython-esp32-stubs` |
| Subrayado en `ssd1306` | Driver solo en la placa | Copia local en `lib/` + `extraPaths` |
| La placa no arranca | Algo conectado en un pin de arranque | Desconecta lo que esté en 0, 2, 12 o 15 |

---

## Buenas prácticas

1. `ruff format` y `ruff check` antes de correr y antes de pedir revisión.
2. Si copias y pegas código, probablemente debería ser una función.
3. Una función hace **una sola cosa**; los ciclos de afuera deciden cuántas veces.
4. Si un número tiene significado, dale nombre con una constante.
5. Antes de agregar una línea, piensa en qué estado está el sistema (pantalla, LEDs).
6. Al terminar, deja el hardware en un estado conocido (LEDs apagados, pantalla limpia).
