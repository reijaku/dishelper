from setuptools import setup, find_packages

setup(
    name='dishelper',
    version='0.1.11',
    author='reijaku',
    description="Вспомогательная библиотека для использования disnake",
    url="https://github.com/username/dishelper",
    packages=find_packages(),
    install_requires=[
        "disnake>=2.11.0",
        "PyYAML>=6.0"
    ],
    python_requires='>=3.8',
)
