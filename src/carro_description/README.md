# carro_description: carro Ackermann con cámara RGB-D y lidar (Módulo 1)

**Responsable:** Samuel Salazar. ROS 2 Jazzy + Gazebo Harmonic.

Flujo: SolidWorks → SW2URDF → `urdf/carro_description.urdf` → `urdf/carro.urdf.xacro` (+ Gazebo) → simulación.

## Uso

```bash
cd ~/Desktop/"Cámara inteligente de reconocimiento y localización"/ros2_ws
colcon build --symlink-install && source install/setup.bash

# Solo el modelo en RViz2 (con deslizadores para ruedas y dirección)
ros2 launch carro_description display.launch.py use_gui:=true

# Simulación: Gazebo + bridge (+ RViz2)
ros2 launch carro_description gazebo.launch.py rviz:=true

# Conducir (en otra terminal)
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Argumentos de `gazebo.launch.py`: `rviz` (false), `gui` (true; `false` = sin ventana de Gazebo),
`topicos` (`camera` o `isaac`), `world`, `x`, `y`, `yaw`.

## Temas publicados

| Tema ROS 2 (`topicos:=camera`) | `topicos:=isaac` | Tipo | Frecuencia | Frame |
|---|---|---|---|---|
| `/camera/image` | `/rgb` | sensor_msgs/Image (rgb8, 640×480) | 15 Hz | camera_link_optical |
| `/camera/depth_image` | `/depth` | sensor_msgs/Image (32FC1, metros) | 15 Hz | camera_link_optical |
| `/camera/camera_info` | `/camera_info` | sensor_msgs/CameraInfo | 15 Hz | camera_link_optical |
| `/camera/points` | `/depth_pcl` | sensor_msgs/PointCloud2 | 15 Hz | **camera_link** (ver nota) |
| `/scan` | `/scan` | sensor_msgs/LaserScan (360 muestras, 0.12–10 m) | 10 Hz | lidar_link_1 |
| `/odom` | `/odom` | nav_msgs/Odometry | 30 Hz | odom → base_link |
| `/tf`, `/tf_static`, `/joint_states`, `/clock` | igual | | | |
| `/cmd_vel` (entrada) | `/cmd_vel` | geometry_msgs/Twist | | |

`topicos:=isaac` usa los nombres de
[isaac-semantic-navigation](https://github.com/juanfranciscosm/isaac-semantic-navigation), para que
`clipseg_ros` y `semantic_localizer` se conecten sin cambios. En ese caso, a `semantic_localizer`
hay que pasarle `camera_tf_frame:=camera_link_optical` (allí era `Camera`), y a `clipseg_ros`
`input_topic:=/rgb`. El RViz incluido muestra los temas `/camera/...`.

**Nota sobre la nube:** el sensor de Gazebo etiqueta la nube como `camera_link_optical`, pero sus puntos
vienen con X adelante y Z arriba. El bridge la publica en `/camera/points_gz` y el nodo
`scripts/corregir_frame_nube.py` la vuelve a publicar en `/camera/points` (o `/depth_pcl`) con
`frame_id = camera_link`. Sin esto, RViz la dibuja girada 90°, como un muro vertical.

Intrínsecos de la cámara: fx = fy = 554.38, cx = 320, cy = 240 (FOV horizontal de 60°).

## Árbol TF

```
odom ─(AckermannSteering)─ base_link ─┬─ camera_link ── camera_link_optical
                                      ├─ lidar_link_1
                                      ├─ rueda_TI, rueda_TD
                                      └─ direccion_I/D ── rueda_DI/DD
```

## Archivos

| Archivo | Contenido |
|---|---|
| `urdf/carro_description.urdf` | Exportado por SW2URDF (sin tocar; lo usa `display.launch.py`) |
| `urdf/carro.urdf.xacro` | Igual al exportado, más: colisión de cilindro en las ruedas, marco óptico e include de Gazebo |
| `urdf/carro.gazebo.xacro` | Ackermann, joint states, gpu_lidar, rgbd_camera, fricción y colores |
| `config/ros_gz_bridge.yaml` / `ros_gz_bridge_isaac.yaml` | Bridge Gazebo ↔ ROS 2 |
| `worlds/interior.sdf` | Cuarto de 8×6 m con mesa, botella, silla, caja, pelota y estante |
| `scripts/corregir_frame_nube.py` | Reetiqueta la nube de puntos con el frame correcto |
| `rviz/gazebo.rviz` | Modelo, lidar, nube de puntos, RGB y profundidad |

## Verificación (10 dic 2026)

En la Quadro T1000, con factor de tiempo real 1.0: cámara a 14.7 Hz, lidar a 9.6 Hz y odometría a 28.5 Hz.
El lidar mide las paredes a 4.0 m (frente) y a 3.0 m (lados). La profundidad en el centro mide
3.83 m (pared a 4.0 m menos los 0.17 m de la cámara). La dirección Ackermann gira la rueda interior
más que la exterior (0.41 frente a 0.32 rad).
