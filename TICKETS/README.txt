# Sistema de Tickets de Soporte

Aplicación de consola en Python para gestionar tickets de soporte técnico: permite dar de alta nuevos tickets, consultarlos por número y persiste la información en un archivo JSON para que no se pierda entre ejecuciones.

## Características

- **Alta de tickets**: registra nombre, sector, asunto y descripción del problema.
- **Número de ticket único**: se genera automáticamente un número aleatorio de 4 dígitos (1000–9999), evitando duplicados.
- **Consulta de tickets**: permite buscar un ticket existente por su número e imprime todos sus datos.
- **Persistencia en JSON**: los tickets se guardan en `tickets.json`, por lo que se conservan al cerrar y volver a abrir el programa.
- **Menú interactivo**: navegación simple por consola con confirmación de salida.
- **Validación de entradas**: controla que el número de ticket ingresado sea válido y que las respuestas de confirmación (s/n) sean correctas.


# Uso

1. Ejecutar el script:
   ```bash
   python ticket_system.py
   ```
2. Elegir una opción del menú:
   - **1. Alta ticket**: completa los datos solicitados (nombre, sector, asunto, descripción) y se genera un número de ticket.
   - **2. Leer ticket**: ingresa el número de ticket a consultar y se muestran sus datos.
   - **3. Salir**: pide confirmación antes de cerrar el programa.

## Estructura de un ticket

Cada ticket se almacena como un diccionario con la siguiente forma:

```json
{
    "1234": {
        "nombre": "Juan Pérez",
        "sector": "Ventas",
        "asunto": "Problema de impresora",
        "problema": "La impresora no responde al enviar trabajos de impresión."
    }
}
```

## Archivo de datos

- `tickets.json`: se crea automáticamente en el mismo directorio del script al generar el primer ticket. Contiene todos los tickets registrados y se actualiza cada vez que se da de alta uno nuevo.

## Funciones principales

| Función | Descripción |
|---|---|
| `cargar_tickets()` | Carga los tickets existentes desde `tickets.json` al iniciar el programa. |
| `guardar_tickets()` | Guarda el estado actual de los tickets en `tickets.json`. |
| `alta_ticket()` | Solicita los datos de un nuevo ticket, genera su número y lo guarda. |
| `leer_ticket()` | Busca y muestra un ticket a partir de su número. |
| `salir()` | Pide confirmación antes de finalizar el programa. |
| `menu()` | Controla el flujo principal del programa mediante un menú de opciones. |

## Notas

- El código incluye una versión inicial sin persistencia (solo en memoria) y una versión mejorada que guarda los datos en JSON. Se recomienda quedarse únicamente con la versión persistente para evitar duplicación de lógica.
- Los números de ticket se generan de forma aleatoria, por lo que no siguen un orden secuencial.