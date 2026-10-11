<div align="center">

<img src="assets/icon.png" width="120" alt="SentinelHunter">

# SentinelHunter

**Encuentra keyloggers, troyanos y programas que se esconden en Windows. Gratis y sin conexión a internet.**

[![Última versión](https://img.shields.io/github/v/release/AlejandroMayorca/SentinelHunter?label=versi%C3%B3n&color=4CC9F0&style=for-the-badge)](https://github.com/AlejandroMayorca/SentinelHunter/releases/latest)
[![Descargas](https://img.shields.io/github/downloads/AlejandroMayorca/SentinelHunter/total?label=descargas&color=0369A1&style=for-the-badge)](https://github.com/AlejandroMayorca/SentinelHunter/releases)
![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0E131D?style=for-the-badge&logo=windows)

### [⬇️ Descargar para Windows](https://github.com/AlejandroMayorca/SentinelHunter/releases/latest)

Gratis · Sin anuncios · Sin conexión a internet · En español

**Español** · [English](README.en.md)

<img src="docs/screenshots/panel.png" width="860" alt="Panel de SentinelHunter">

</div>

---

## ¿Qué hace?

Un keylogger o un troyano de acceso remoto no se anuncia: se instala en silencio, toma el nombre de un proceso de Windows y se programa para arrancar cada vez que enciendes el PC. **SentinelHunter** revisa tu equipo buscando exactamente esas señales y te muestra, en lenguaje claro, qué encontró, por qué es sospechoso y qué puedes hacer.

No reemplaza a tu antivirus: lo complementa con una segunda opinión enfocada en software espía y persistencia, la parte que más se escapa.

## Qué revisa

| Área | Qué busca |
|---|---|
| **Procesos en ejecución** | Programas que se hacen pasar por procesos de Windows (`svchost.exe`, `lsass.exe`…) desde carpetas falsas, ejecutables en carpetas temporales o públicas, nombres de keyloggers y troyanos conocidos, extensiones dobles (`factura.pdf.exe`) y caracteres invisibles. |
| **Comandos ocultos** | PowerShell, WScript, MSHTA o Rundll32 lanzados con comandos codificados, ventanas ocultas o descargas desde internet. |
| **Conexiones de red** | Programas conectados a puertos usados por troyanos (Metasploit, DarkComet, njRAT, IRC) o esperando conexiones como puerta trasera. |
| **Inicio de Windows** | Registro (Run y RunOnce), carpetas de inicio y tareas programadas que no son de Microsoft. |
| **Firmas digitales** | Verifica la firma de cada archivo sospechoso y descarta automáticamente el software legítimo de empresas reconocidas. Detecta firmas alteradas. |

## Qué puedes hacer con cada hallazgo

- **Detener proceso** — cierra el programa sospechoso y sus procesos hijos.
- **Poner en cuarentena** — mueve el archivo a una bóveda segura donde no puede ejecutarse.
- **Quitar del inicio** — elimina la entrada de arranque guardando una copia de seguridad.
- **Desactivar tarea** — desactiva la tarea programada sin borrarla.
- **Es de confianza** — si conoces el programa, no volverá a aparecer.

**Todo es reversible.** Desde la sección *Cuarentena* puedes restaurar cualquier archivo, entrada de registro o tarea con un clic.

<div align="center">
<img src="docs/screenshots/resultados.png" width="420" alt="Resultados del análisis">
<img src="docs/screenshots/cuarentena.png" width="420" alt="Cuarentena">
</div>

### Además

- **Reportes** en HTML o JSON para guardar o compartir el resultado de un análisis.
- **Historial** de todos los análisis realizados.
- **Editores de confianza** personalizables.
- **Tema oscuro, claro o automático.**

## Instalación

1. Descarga **`SentinelHunter-Setup-4.0.0.exe`** desde [Releases](https://github.com/AlejandroMayorca/SentinelHunter/releases/latest).
2. Ábrelo y acepta el permiso de administrador.
3. Pulsa **Comenzar → Siguiente → Instalar**.

> **¿Windows muestra "Windows protegió tu PC"?**
> Es normal en programas nuevos de desarrolladores independientes sin firma digital de pago. Haz clic en **Más información → Ejecutar de todas formas**. Puedes comprobar el archivo con el código SHA-256 publicado en cada versión.

### Requisitos

- Windows 10 u 11 de 64 bits
- Permisos de administrador (necesarios para revisar todos los procesos y el inicio del sistema)

## Preguntas frecuentes

**¿Es un antivirus?**
No. Es una herramienta de análisis complementaria, enfocada en keyloggers, troyanos de acceso remoto y persistencia. Mantén tu antivirus activado.

**¿Puede marcar programas legítimos?**
Puede ocurrir con programas sin firma digital que se comportan de forma poco común. Por eso cada hallazgo explica el motivo, nada se borra sin tu confirmación y todo se puede restaurar. Si conoces el programa, márcalo como *de confianza*.

**¿Envía mis datos a algún lado?**
No. Funciona completamente sin conexión. La configuración, el historial y la cuarentena se guardan solo en tu PC, en `%APPDATA%\SentinelHunter`.

**¿Por qué pide permisos de administrador?**
Sin ellos Windows no deja ver la ruta de muchos procesos ni modificar el inicio del sistema. Puedes abrirlo sin permisos, pero el análisis será limitado.

## Comentarios y errores

¿Encontraste un problema o un falso positivo? [Abre un reporte aquí](https://github.com/AlejandroMayorca/SentinelHunter/issues/new/choose). Si te resulta útil, deja una ⭐ al repositorio.

---

<div align="center">

Creado por **zPcho** · © 2024-2026

</div>
