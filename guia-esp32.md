# Guía rápida: ESP32 con MicroPython

Repositorio: `https://github.com/Diegovlz13/esp32-aprendizaje`

---

## 1. Empezar a trabajar

### Mac

```bash
cd ~/Documents/esp32
source .venv/bin/activate
git pull
code .
```

### Windows (PowerShell)

```powershell
cd $HOME\Desktop\esp32
.venv\Scripts\Activate.ps1
git pull
code .
```

> **Siempre `git pull` antes de empezar**, para traer lo que hiciste en la otra computadora.

---

## 2. Correr un ejercicio

Desde la raíz del proyecto (`esp32`), con el entorno activo:

```bash
ruff format ejercicios/archivo.py
ruff check --fix ejercicios/archivo.py
mpremote run ejercicios/archivo.py
```

- `mpremote run` detecta la placa sola (con una sola placa conectada).
- Ver en qué puerto está: `mpremote devs`
- Detener el programa: `Ctrl + C`
- En Windows las rutas usan `\`: `ejercicios\archivo.py`

---

## 3. Terminar de trabajar (guardar en GitHub)

```bash
git status
git add .
git commit -m "tipo: descripción corta"
git push
```

> **Siempre `git push` al terminar**, para tenerlo en la otra computadora.

### Mensajes de commit (Conventional Commits)

Formato: `tipo: descripción en imperativo, sin punto final`

| Tipo | Cuándo | Ejemplo |
|---|---|---|
| `feat` | Algo nuevo | `feat: agrega ejercicio 3 de figuras` |
| `fix` | Corriges un error | `fix: corrige ciclo infinito en desplazar_derecha` |
| `docs` | Documentación | `docs: actualiza guía con flujo de Git` |
| `refactor` | Mejor código, mismo resultado | `refactor: extrae limpiar_pantalla como función` |
| `style` | Solo formato | `style: aplica ruff format a ejercicios` |
| `chore` | Dependencias o configuración | `chore: actualiza requirements.txt` |

- Tipo en minúsculas, seguido de `: `.
- Un commit por cada cambio lógico. Si hiciste dos cosas distintas, haz dos commits (`git add archivo` para agregar solo uno).
- Ver el historial: `git log --oneline`

---

## 4. Comandos útiles

| Acción | Comando o tecla |
|---|---|
| Abrir la REPL | `mpremote repl` |
| Salir de la REPL | `Ctrl + ]` |
| Ver archivos en la placa | `mpremote ls :` |
| Instalar paquete en la placa | `mpremote mip install <paquete>` |
| Revisar todos los ejercicios | `ruff check --fix ejercicios/` |
| Salir del entorno virtual | `deactivate` |
| Vista previa de Markdown | `Cmd/Ctrl + Shift + V` |
| Reiniciar la placa | Botón **EN** |

---

## 5. Configurar el proyecto en una computadora nueva

```bash
git clone https://github.com/Diegovlz13/esp32-aprendizaje.git esp32
cd esp32
```

Crear y activar el entorno:

```bash
# Mac
python3 -m venv .venv --prompt esp32
source .venv/bin/activate

# Windows
python -m venv .venv --prompt esp32
.venv\Scripts\Activate.ps1
```

Instalar paquetes:

```bash
python -m pip install -r requirements.txt
```

En VS Code: `Cmd/Ctrl + Shift + P` → **Python: Select Interpreter** → `.venv`.

Si instalas un paquete nuevo, actualiza la lista y súbela:

```bash
python -m pip freeze > requirements.txt
git add requirements.txt
git commit -m "chore: actualiza requirements.txt"
git push
```

---

## 6. Hardware

### Pines en uso

| Pin | Uso |
|---|---|
| GPIO 2 | LED azul integrado |
| GPIO 4 | LED verde |
| GPIO 22 | LED rojo |
| GPIO 18 / 23 | OLED D0 / D1 |
| GPIO 17 / 16 / 5 | OLED RES / DC / CS |
| 3V3 / GND | Alimentación OLED |

### Pines

- **Seguros:** 4, 13, 14, 21, 22, 25, 26, 27, 32, 33
- **Evitar:** 0, 2, 12, 15 (arranque) · 34–39 (solo entrada) · 1, 3 (serial)

### Recordatorios

- Pines a **3.3 V**. LED siempre con resistencia de **220–330 Ω**.
- Protoboard: solo están conectados los 5 orificios del **mismo lado** del canal central.
- Conecta cables **con el USB desconectado**.
- OLED: `fill(0)` → dibujar → `show()`. Caben 16 caracteres × 8 líneas.

---

## 7. Si algo falla

| Error | Solución |
|---|---|
| Puerto ocupado (`failed to access`) | Cierra la REPL u otra terminal que lo use |
| `command not found` / `not recognized` | Activa el `.venv` |
| `No such file` / `E902` | Revisa la carpeta (`pwd`) y la ruta del archivo |
| `bad interpreter` | El `.venv` se movió: bórralo y créalo de nuevo |
| `running scripts is disabled` (Windows) | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| `CERTIFICATE_VERIFY_FAILED` (Mac) | Ejecuta `Install Certificates.command` de Python |
| `git push` rechazado | Haz `git pull` primero y luego `git push` |
| La pantalla no prende | Revisa VCC, GND y que cada cable esté del mismo lado que su pin |
| Subrayado en `machine` o `ssd1306` | Selecciona el intérprete `.venv` en VS Code |
| La placa no arranca | Desconecta lo que esté en los pines 0, 2, 12 o 15 |
