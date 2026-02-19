import PyInstaller.__main__
import os
import shutil

def build_executable():
    print(">>> INICIANDO CONSTRUCCIÓN DE SENTINEL HUNTER <<<")
    
    app_name = "SentinelHunter_Community"
    script_file = "main.py"
    icon_file = "icon.ico"
    version_file = "version_info.txt"
    
    # Argumentos mejorados
    args = [
        script_file,
        f'--name={app_name}',
        '--onefile',                # Todo en un solo .exe
        '--noconsole',              # No mostrar ventana negra de consola (GUI pura)
        f'--icon={icon_file}',      # Icono de la app
        f'--version-file={version_file}', # Metadatos de versión (Autor: zPcho)
        '--clean',                  # Limpiar caché antes de construir
        '--uac-admin',              # Solicitar permisos de administrador al abrir
        '--add-data=icon.ico;.',    # Incluir icono si se usa internamente (opcional)
        '--log-level=WARN',
        '--distpath=.',             # Poner el exe directamente en la carpeta raíz
        '--workpath=build'          # Carpeta temporal de construcción
    ]
    
    print(f"Construyendo {app_name}.exe con metadatos profesionales...")
    
    # Limpiar ejecutable anterior si existe
    if os.path.exists(f"{app_name}.exe"):
        try:
            os.remove(f"{app_name}.exe")
            print("Ejecutable anterior eliminado.")
        except:
            print("No se pudo eliminar el ejecutable anterior (quizás esté en uso).")

    try:
        PyInstaller.__main__.run(args)
        print("\n>>> CONSTRUCCIÓN COMPLETADA EXITOSAMENTE <<<")
        print(f"El ejecutable final está listo: {app_name}.exe")
        
        # Limpiar carpetas temporales (opcional, para dejar todo limpio)
        if os.path.exists("build"):
            shutil.rmtree("build")
        if os.path.exists(f"{app_name}.spec"):
            os.remove(f"{app_name}.spec")
            
    except Exception as e:
        print(f"\n[ERROR] Falló la construcción: {e}")

if __name__ == "__main__":
    if not os.path.exists("icon.ico"):
        print("[ERROR] No se encontró 'icon.ico'. Ejecute primero 'create_icon.py'")
    elif not os.path.exists("version_info.txt"):
        print("[ERROR] No se encontró 'version_info.txt'.")
    else:
        build_executable()
