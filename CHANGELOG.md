# Changelog

## 4.0.0

### Nuevo
- Interfaz completamente rediseñada con panel de estado, registro en tiempo real y temas oscuro, claro y del sistema.
- Motor de detección reescrito: suplantación de procesos de Windows, extensiones dobles, caracteres invisibles, nombres de troyanos conocidos y comandos ocultos de PowerShell, WScript, MSHTA y Rundll32.
- Auditoría completa del inicio de Windows: registro (Run y RunOnce), carpetas de inicio y tareas programadas.
- Detección de puertas traseras que esperan conexiones en puertos típicos de troyanos.
- Verificación de firmas digitales en lote, más rápida y segura.
- Cuarentena con restauración, copia de seguridad de entradas de registro y reactivación de tareas.
- Lista de elementos y editores de confianza.
- Historial de análisis y exportación de reportes en HTML y JSON.
- Instalador y desinstalador propios.

### Corregido
- Falsos positivos por coincidencias parciales de nombres como «rat», «agent» o «monitor».
- Rutas de archivo que podían inyectar comandos en la verificación de firmas.
- Acciones irreversibles: ahora todo pasa por cuarentena o copia de seguridad.

## 3.5.0
- Versión comunitaria anterior.
