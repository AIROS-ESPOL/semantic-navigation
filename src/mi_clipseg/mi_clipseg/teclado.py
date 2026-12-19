"""Nodo 1. Publica una frase por cada pulsación de Enter."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def main():
    rclpy.init()
    nodo = Node('teclado')
    canal = nodo.create_publisher(String, '/buscar', 10)
    try:
        while rclpy.ok():
            frase = input('Objeto en inglés (salir para terminar) > ').strip()
            if frase == 'salir':
                break
            if not frase:
                continue
            if canal.get_subscription_count() == 0:
                print('Nadie escucha /buscar. Abre el receptor y repite la frase.')
                continue
            mensaje = String()
            mensaje.data = frase
            canal.publish(mensaje)
            print(f'Enviado a /buscar: {frase}')
    except (KeyboardInterrupt, EOFError):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
