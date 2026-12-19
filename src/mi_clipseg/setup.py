from setuptools import setup

paquete = 'mi_clipseg'

setup(
    name=paquete,
    version='0.1.0',
    packages=[paquete],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + paquete]),
        ('share/' + paquete, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    description='Práctica de segmentación por texto para ROS 2 Jazzy',
    maintainer='Juan Diego Santana',
    maintainer_email='jdsantan@espol.edu.ec',
    license='TODO',
    entry_points={
        'console_scripts': [
            'teclado = mi_clipseg.teclado:main',
            'camara = mi_clipseg.camara:main',
            'segmentador = mi_clipseg.segmentador:main',
        ],
    },
)
