"""Nodo 3. Cada frase válida procesa la última foto recibida una vez."""

import json
from pathlib import Path
from time import perf_counter

import rclpy
from cv_bridge import CvBridge, CvBridgeError
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image
from std_msgs.msg import String

from .modelo import Modelo
from .resultado import binarizar, guardar, resaltar


class Segmentador(Node):
    def __init__(self):
        super().__init__('segmentador')
        self.declare_parameter('umbral', 0.5)
        self.puente = CvBridge()
        self.foto = None
        self.get_logger().info('Preparando CLIPSeg en CPU...')
        self.modelo = Modelo()

        # Dos entradas. Solo interesa el último cuadro de la cámara.
        reciente = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.create_subscription(Image, '/foto', self.recordar, reciente)
        self.create_subscription(String, '/buscar', self.buscar, 10)
        # Tres salidas que otros nodos pueden leer.
        self.mascaras = self.create_publisher(Image, '/mascara', 1)
        self.vistas = self.create_publisher(Image, '/vista', 1)
        self.informes = self.create_publisher(String, '/informe', 10)
        self.get_logger().info('Modelo listo. Esperando la primera foto.')

    def recordar(self, imagen):
        if self.foto is None:
            self.get_logger().info('Foto recibida. Ya puedes escribir en el teclado.')
        self.foto = imagen

    def buscar(self, mensaje):
        frase = mensaje.data.strip()
        if self.foto is None or not frase:
            self.get_logger().warning('Falta la foto o el texto. Repite la consulta.')
            return
        foto = self.foto
        umbral = self.get_parameter('umbral').value
        if not 0 < umbral < 1:
            self.get_logger().warning('Elige un umbral mayor que 0 y menor que 1.')
            return

        inicio = perf_counter()
        try:
            rgb = self.puente.imgmsg_to_cv2(foto, desired_encoding='rgb8')
            puntos = self.modelo.puntuar(rgb, frase)
            mascara = binarizar(puntos, umbral)
            milisegundos = (perf_counter() - inicio) * 1000
            vista = resaltar(rgb, mascara)
            binaria = self.puente.cv2_to_imgmsg(mascara, encoding='mono8')
            color = self.puente.cv2_to_imgmsg(vista, encoding='rgb8')
        except (CvBridgeError, ValueError, RuntimeError, OSError) as error:
            self.get_logger().error(str(error))
            return

        # Ambas salidas corresponden al mismo instante de la cámara.
        binaria.header = foto.header
        color.header = foto.header
        self.mascaras.publish(binaria)
        self.vistas.publish(color)
        datos = {
            'texto': frase,
            'umbral': umbral,
            'area_pct': round(100 * float((mascara == 255).mean()), 3),
            'proceso_ms': round(milisegundos, 1),
            'marco': foto.header.frame_id,
            'segundos': foto.header.stamp.sec,
            'nanosegundos': foto.header.stamp.nanosec,
        }
        informe = json.dumps(datos, ensure_ascii=False)
        self.informes.publish(String(data=informe))
        self.get_logger().info(informe)
        try:
            carpeta = guardar(Path.home() / 'resultados_taza', rgb, mascara, vista, datos)
            self.get_logger().info(f'Archivos en {carpeta}')
        except OSError as error:
            self.get_logger().warning(f'Se publicó el resultado, pero falló el guardado: {error}')


def main():
    rclpy.init()
    nodo = None
    try:
        nodo = Segmentador()
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if nodo is not None:
            nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
