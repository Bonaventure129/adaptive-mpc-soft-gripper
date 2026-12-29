from setuptools import find_packages, setup

name = "soft_gripper_control"

setup(
    name=name,
    version="0.1.0",
    packages=find_packages(),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + name]),
        ("share/" + name, ["package.xml"]),
        ("share/" + name + "/launch", ["launch/sync.launch.py"]),
    ],
    install_requires=["setuptools"],
    entry_points={
        "console_scripts": [
            f"sofa_bridge = {name}.sofa_bridge:main",
            f"pressure_controller = {name}.pressure_controller:main",
            f"dashboard = {name}.dashboard:main",
        ],
    },
)
