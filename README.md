# Sistema de Inventario CRUD en Python (JSON + CSV)

Este proyecto implementa un sistema de inventario con un menú interactivo, CRUD completo, persistencia en JSON y exportación a CSV.

## Características
- Crear productos
- Mostrar productos
- Buscar productos
- Actualizar productos
- Eliminar productos
- Estadísticas automáticas del inventario
- Exportación a CSV funcional
- ⚠️ *Función de Cargar CSV aún en proceso de creación*

## Archivos principales
- `app.py` → Controla el menú
- `servicio.py` → Lógica del CRUD y manejo de archivos
- `productos.json` → Base de datos local
- `inventario.csv` → Exportación del inventario (si se genera)

## Ejecución
```
python app.py
```

## Estado
Proyecto en desarrollo activo. Próximo objetivo: implementar `cargarCSV()`.
