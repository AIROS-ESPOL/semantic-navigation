# mi_clipseg · Segmentación por texto en ROS 2 Jazzy

Este paquete identifica en una foto los píxeles que corresponden a una frase en inglés. Por ejemplo, con la misma foto puedes buscar primero la taza con `a coffee cup` y después la cuchara con `a spoon`. La salida es una máscara 2D. Para calcular una posición 3D harían falta datos de profundidad y calibración.

## Cómo trabajan los tres nodos

- `camara` lee la foto una vez y la publica cada 0,5 segundos con una nueva marca de tiempo.
- `teclado` envía una frase al pulsar Enter.
- `segmentador` conserva la última imagen y ejecuta CLIPSeg en CPU una vez por consulta válida. Publica la máscara, la foto resaltada y un informe.

`modelo.py` calcula una puntuación por píxel. `resultado.py` aplica el umbral, resalta la selección y guarda los archivos. Ambos son módulos auxiliares del segmentador.

## Preparar una instalación nueva

Se necesita Ubuntu 24.04 con ROS 2 Jazzy y el repositorio en `~/AIROS/semantic-navigation`. El entorno de Python, la foto y los pesos se guardan fuera del repositorio. Si ya tienes el entorno del taller con las dependencias instaladas y la foto, pasa a la compilación.

```bash
cd ~/AIROS/semantic-navigation
source /opt/ros/jazzy/setup.bash
sudo apt update
sudo apt install python3-venv python3-colcon-common-extensions python3-rosdep ros-jazzy-rqt-image-view curl
mkdir -p "$HOME/taller_taza"
/usr/bin/python3 -m venv --system-site-packages "$HOME/taller_taza/entorno"
source "$HOME/taller_taza/entorno/bin/activate"
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r src/mi_clipseg/requirements.txt
curl -fL https://raw.githubusercontent.com/scikit-image/scikit-image/v0.22.0/skimage/data/coffee.png -o "$HOME/taller_taza/taza.png"
```

La foto de ejemplo es [coffee.png de scikit-image](https://github.com/scikit-image/scikit-image/blob/v0.22.0/skimage/data/coffee.png), de Rachel Michetti, Pikolo Espresso Bar, CC0. La primera vez que se inicia el segmentador se necesita conexión a internet para descargar [CIDAS/clipseg-rd64-refined](https://huggingface.co/CIDAS/clipseg-rd64-refined).

## Compilar en el repositorio de AIROS

Abre una terminal sin cargar la instalación del taller. Si es la primera vez que usas rosdep en este equipo, ejecuta `sudo rosdep init` una sola vez. Actualiza el índice con `rosdep update`.

```bash
cd ~/AIROS/semantic-navigation
source /opt/ros/jazzy/setup.bash
source "$HOME/taller_taza/entorno/bin/activate"
paquete=mi_clipseg
colcon list
rosdep install --from-paths src --ignore-src
python "$(command -v colcon)" build --symlink-install --packages-up-to "$paquete"
source install/setup.bash
ros2 pkg prefix mi_clipseg
ros2 pkg executables mi_clipseg
```

El prefijo debe apuntar a `~/AIROS/semantic-navigation/install/mi_clipseg`. Comprueba que se enumeren los ejecutables `camara`, `segmentador` y `teclado`.

## Ejecutar la demostración

Abre cuatro terminales. Carga este entorno en cada una.

```bash
cd ~/AIROS/semantic-navigation
source /opt/ros/jazzy/setup.bash
source "$HOME/taller_taza/entorno/bin/activate"
source install/setup.bash
```

### Terminal 1 · Publicar la foto

```bash
ros2 run mi_clipseg camara --ros-args -p archivo:="$HOME/taller_taza/taza.png"
```

### Terminal 2 · Iniciar el segmentador

```bash
ros2 run mi_clipseg segmentador --ros-args -p umbral:=0.5
```

Espera el mensaje «Foto recibida» antes de enviar consultas. El parámetro `umbral` debe ser mayor que 0 y menor que 1.

### Terminal 3 · Abrir el visor

```bash
ros2 run rqt_image_view rqt_image_view
```

Selecciona `/vista` antes de enviar la primera frase. El visor es una herramienta externa de ROS 2.

### Terminal 4 · Escribir la consulta

```bash
ros2 run mi_clipseg teclado
```

## Verificar el resultado

1. Escribe `a coffee cup` sin comillas en la terminal 4 y pulsa Enter. Comprueba si el amarillo de `/vista` cubre la taza y revisa el informe de la terminal 2.
2. Selecciona `/mascara` en el visor y vuelve a enviar la frase. El segmentador publica una sola vez por consulta. Si abres el visor después de enviarla, tendrás que repetirla.
3. Prueba `a spoon` y compara la zona en blanco. Con `a bicycle`, un objeto ausente, examina si aparecen falsos positivos. El resultado depende de la frase y del umbral.
4. Revisa la carpeta que indica la terminal 2 dentro de `~/resultados_taza/`. Cada consulta guardada tiene sus propios archivos `foto.png`, `mascara.png`, `vista.png` y `datos.json`.

Para terminar, escribe `salir` en el teclado, cierra el visor y pulsa Ctrl+C en las terminales de cámara y segmentación.

## Interfaces de ROS 2

| Tópico | Mensaje | Contenido | QoS y profundidad |
|---|---|---|---|
| `/foto` | `sensor_msgs/msg/Image` | Entrada RGB de 8 bits por canal, `rgb8`, a 2 Hz | Publicación fiable 1, suscripción best effort 1 |
| `/buscar` | `std_msgs/msg/String` | Frase que inicia la consulta | Fiable 10 |
| `/mascara` | `sensor_msgs/msg/Image` | `mono8`, 255 si la puntuación alcanza o supera el umbral y 0 en el resto | Fiable 1 |
| `/vista` | `sensor_msgs/msg/Image` | Foto `rgb8` con la selección resaltada en amarillo | Fiable 1 |
| `/informe` | `std_msgs/msg/String` | JSON con la consulta, el umbral, las métricas y la referencia temporal | Fiable 10 |

Las imágenes de salida conservan el tamaño, la marca de tiempo y el `frame_id` de la entrada. La cámara de práctica usa `camara_de_practica`. Los tópicos usan durabilidad volátil.

En el informe, `area_pct` indica el porcentaje de píxeles seleccionados. Para evaluar la precisión haría falta compararlos con una máscara de referencia. `proceso_ms` mide en milisegundos la conversión de la imagen, la inferencia y la aplicación del umbral. El resaltado, la publicación y el guardado se hacen después de medir ese tiempo.
