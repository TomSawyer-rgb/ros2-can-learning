from setuptools import find_packages, setup

package_name = 'my_chassis_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tomsawyer',
    maintainer_email='2830888132@qq.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'chassis_pub = my_chassis_pkg.chassis_pub:main',
            'chassis_sub = my_chassis_pkg.chassis_sub:main',
        ],
    },
)
