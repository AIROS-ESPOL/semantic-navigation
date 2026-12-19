#!/usr/bin/env python3
"""Corrige el frame de la nube de puntos de la cámara RGB-D de Gazebo.

Problema: el sensor rgbd_camera de Gazebo Harmonic pone gz_frame_id
(camera_link_optical) en TODAS sus salidas. La imagen, la profundidad y
camera_info sí usan la convención óptica (Z adelante), pero la nube de puntos
viene en la convención del robot (X adelante, Y izquierda, Z arriba). RViz2 la
interpreta como óptica y la dibuja girada 90 grados.

Solución: este nodo recibe la nube del bridge y la vuelve a publicar con
frame_id = camera_link, que tiene el mismo origen (el lente) y la orientación
X adelante / Z arriba. Los puntos no se modifican, solo la etiqueta.

Parámetros:
  entrada (str): tema de la nube que viene del bridge   [/camera/points_gz]
  salida  (str): tema de la nube corregida               [/camera/points]
  frame   (str): frame correcto de la nube              [camera_link]
"""

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
from sensor_msgs.msg import PointCloud2


class CorregirFrameNube(Node):

    def __init__(self):
        super().__init__('corregir_frame_nube')
        entrada = self.declare_parameter('entrada', '/camera/points_gz').value
        salida = self.declare_parameter('salida', '/camera/points').value
        self.frame = self.declare_parameter('frame', 'camera_link').value

        # Publicador "reliable": lo pueden leer suscriptores reliable y best effort.
        self.pub = self.create_publisher(
            PointCloud2, salida, QoSProfile(depth=2, reliability=ReliabilityPolicy.RELIABLE))
        self.create_subscription(PointCloud2, entrada, self.callback, qos_profile_sensor_data)
        self.get_logger().info(f'{entrada} -> {salida} con frame_id = {self.frame}')

    def callback(self, msg):
        msg.header.frame_id = self.frame
        self.pub.publish(msg)


def main():
    rclpy.init()
    nodo = CorregirFrameNube()
    try:
        rclpy.spin(nodo)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
