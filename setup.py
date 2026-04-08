from setuptools import find_packages, setup

package_name = 'my_qos_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hsc',
    maintainer_email='hsc@todo.todo',
    description='ROS 2 QoS Camera Study',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = my_qos_pkg.my_talker:main',
            'listener = my_qos_pkg.my_listener:main',
            'cam_pub = my_qos_pkg.cam_pub:main',
            'cam_sub = my_qos_pkg.cam_sub:main',
        ],
    },
)