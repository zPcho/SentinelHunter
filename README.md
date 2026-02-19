# SentinelHunter - Community Security Tool

![SentinelHunter](icon.ico) <!-- Reemplazar con URL de imagen real en GitHub -->

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6)](https://www.microsoft.com/windows)
[![Security](https://img.shields.io/badge/Security-Authenticode%20Check-green)]()

**Contribución a la comunidad por zPcho**

SentinelHunter es una herramienta de defensa activa ("Active Defense") diseñada para empoderar a usuarios y analistas de seguridad. Permite la detección heurística y neutralización de keyloggers, spyware y mecanismos de persistencia maliciosos con un enfoque profesional, transparente y libre de falsos positivos gracias a su verificación de firmas digitales.

---

## 🚀 Características Principales (v3.5)

- **🛡️ Sentinel Process Monitor**: Motor de análisis en tiempo real que identifica procesos ocultos o anómalos.
- **📡 Network Watchdog**: Vigilancia continua de conexiones salientes a puertos sospechosos (C2 servers).
- **📝 Registry Shield**: Protección contra malware que intenta iniciarse con Windows.
- **✅ Verificación Authenticode**: Integración con PowerShell para validar firmas digitales y descartar software legítimo (Microsoft, Acer, Intel, etc.).
- **⚡ Neutralización Inmediata**: Capacidad para detener amenazas y eliminar archivos maliciosos con un solo clic.
- **🎨 Interfaz Cyber-Ops**: Diseño moderno (Dark Mode) optimizado para analistas.

## 🛠️ Requisitos del Sistema

- **SO**: Windows 10 / 11 (64-bit recomendado)
- **Permisos**: Requiere privilegios de Administrador para realizar limpiezas profundas.

## 📥 Instalación y Uso

### Opción A: Ejecutable Portable (Recomendado)
Descarga la última versión desde la sección [Releases](https://github.com/zPcho/SentinelHunter/releases) (Próximamente).
Solo necesitas el archivo `SentinelHunter_Community.exe`.

### Opción B: Ejecutar desde el Código Fuente

1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/zPcho/SentinelHunter.git
   cd SentinelHunter
   ```

2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```
   *Nota: Se requiere `pillow` para generar iconos y `pyinstaller` si deseas compilar.*

3. **Iniciar la aplicación**:
   Ejecuta el script de arranque seguro:
   - Doble clic en **`Iniciar_Sentinel.bat`**

## 🏗️ Compilación (Build)

Si deseas generar tu propio ejecutable `.exe`:

1. Asegúrate de tener las dependencias instaladas.
2. Genera el icono:
   ```bash
   python create_icon.py
   ```
3. Ejecuta el script de construcción:
   ```bash
   python build_app.py
   ```
   El ejecutable final aparecerá como `SentinelHunter_Community.exe`.

## 🤝 Contribución

Este proyecto es de código abierto. Si encuentras un bug o quieres mejorar la heurística de detección:
1. Haz un Fork del proyecto.
2. Crea una rama (`git checkout -b feature/AmazingFeature`).
3. Haz Commit de tus cambios (`git commit -m 'Add some AmazingFeature'`).
4. Haz Push a la rama (`git push origin feature/AmazingFeature`).
5. Abre un Pull Request.

## 📄 Licencia

Distribuido bajo la licencia MIT. Ver `LICENSE` para más información.

---
**"La seguridad es un proceso, no un producto."** - Desarrollado con ❤️ por zPcho.
