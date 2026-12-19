"""Nodo 2. Una fotografía hace de cámara de color a 2 Hz."""

from pathlib import Path

import numpy as np
from PIL import Image as Foto
import rclpy
from cv_bridge import CvBridge
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Image


class Camara(Node):
    def __init__(self):
        super().__init__('camara')
        ruta = self.declare_parameter('archivo', '').value
        if not Path(ruta).expanduser().is_file():
            raise ValueError('Indica un archivo válido con -p archivo:=/ruta/foto.png')

        # La foto se lee una sola vez. Cada píxel contiene rojo, verde y azul.
        with Foto.open(Path(ruta).expanduser()) as foto:
            rgb = np.array(foto.convert('RGB'))
        self.imagen = CvBridge().cv2_to_imgmsg(rgb, encoding='rgb8')
        self.imagen.header.frame_id = 'camara_de_practica'
        self.canal = self.create_publisher(Image, '/foto', 1)
        self.create_timer(0.5, self.publicar)
        self.get_logger().info(f'Publicando {ruta} en /foto cada 0,5 s')

    def publicar(self):
        self.imagen.header.stamp = self.get_clock().now().to_msg()
        self.canal.publish(self.imagen)


def main():
    rclpy.init()
    nodo = None
    try:
        nodo = Camara()
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if nodo is not None:
            nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
