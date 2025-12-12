import PyInstaller.__main__
import os
import shutil

# Limpiar builds anteriores
if os.path.exists('build'):
    shutil.rmtree('build')
if os.path.exists('dist'):
    shutil.rmtree('dist')

print("🚀 Iniciando construcción del ejecutable...")

PyInstaller.__main__.run([
    'main.py',
    '--name=CentralHidro_Profesional_v5',
    '--onedir',          # Carpeta (más rápido que un solo archivo para apps grandes)
    '--windowed',        # No mostrar consola
    '--icon=logColor.ico',
    '--add-data=assets;assets',
    # Incluir paquetes importantes explícitamente si fallan
    '--hidden-import=tkintermapview',
    '--hidden-import=PIL._tkinter_finder',
    '--hidden-import=babel.numbers',
    '--clean',
    '--noconfirm'
])

print("\n✅ Construcción completada.")
print("📁 El ejecutable se encuentra en: dist/CentralHidro_Profesional_v5/CentralHidro_Profesional_v5.exe")
