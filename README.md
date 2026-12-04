
# Mi osito virtual 🧸

Mi osito virtual es un videojuego de mascota virtual desarrollado en Python con Pygame. El jugador puede interactuar con un osito, alimentarlo, acariciarlo, jugar con él y cuidar sus necesidades.

El proyecto combina programación, diseño de interfaces e ilustración digital, tanto la interfaz gráfica como las expresiones del personaje fueron diseñadas e ilustradas desde cero.

## Vista previa

![Osito virtual](screenshots/osito_normal.png)

## Características

- Sistema dinámico de energía, hambre y felicidad.
- Seis expresiones faciales según el estado del personaje.
- Interacciones mediante clics y movimientos del mouse.
- Alimentación, juego, descanso y caricias.
- Ciclo de descanso y despertar automático.
- Cambio de ambiente entre día y noche.
- Diálogos que responden a las necesidades del osito.
- Bloqueo dinámico de acciones.
- Interfaz gráfica e ilustraciones originales.

## Capturas del juego

| Feliz | Molesto | Dormido |
| --- | --- | --- |
| ![Feliz](screenshots/osito_feliz.png) | ![Molesto](screenshots/osito_molesto.png) | ![Dormido](screenshots/osito_dormido.png) |

## Tecnologías y herramientas

- **Python 3.9.6:** lenguaje de programación.
- **Pygame 2.6.1:** desarrollo del videojuego.
- **Figma:** diseño de la interfaz gráfica.
- **GoPaint:** ilustración digital del personaje.
- **Visual Studio Code:** editor de código.
- **Git y GitHub:** control de versiones.

## Conceptos de programación aplicados

- Programación orientada a objetos.
- Modularización del código.
- Manejo de eventos.
- Gestión de estados y temporizadores.
- Detección de colisiones mediante máscaras de píxeles.
- Manipulación de imágenes y transparencias.
- Control de fotogramas por segundo (60 FPS).
- Gestión de dependencias mediante entornos virtuales.

## Estructura del proyecto

```text
osito-virtual/
├── assets/
│   ├── fuentes/
│   ├── habitacion/
│   ├── interfaz/
│   └── osito/
├── screenshots/
├── config.py
├── interfaz.py
├── main.py
├── osito.py
├── recursos.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Organización del código

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Ciclo principal, eventos e integración de módulos. |
| `config.py` | Constantes y configuración del juego. |
| `osito.py` | Estado, necesidades y comportamiento del personaje. |
| `recursos.py` | Carga de imágenes, fuentes y máscaras. |
| `interfaz.py` | Funciones de dibujo de barras y diálogos. |

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/camilafernandez-source/Oso-virtual.git
cd Oso-virtual
```

### 2. Crear un entorno virtual

```bash
python3 -m venv .venv
```

### 3. Activar el entorno virtual

macOS y Linux:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 5. Ejecutar el juego

```bash
python main.py
```

## Estado del proyecto

Versión 1.0

Proyecto personal desarrollado con fines de aprendizaje.
El apartado de accesorios se encuentra reservado para futuras versiones.

## Autoría

Desarrollo, diseño de interfaz e ilustraciones originales:
Camila Alejandra Fernández Torres.

Estudiante de Tecnologías y Sistemas de la Información
en la Universidad Autónoma Metropolitana.
