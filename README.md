# Aplicación GUI - Lista de Tareas

## Descripción

Este proyecto consiste en una aplicación de escritorio desarrollada en Python utilizando Tkinter. Permite al usuario gestionar una lista de tareas mediante una interfaz gráfica sencilla e intuitiva.

## Objetivo

Implementar una aplicación GUI que permita:

* Añadir tareas
* Marcar tareas como completadas
* Eliminar tareas
* Manejar eventos de teclado y mouse

## Funcionalidades

* Campo de entrada para escribir tareas
* Botón "Añadir Tarea"
* Botón "Marcar como Completada"
* Botón "Eliminar Tarea"
* Lista visual de tareas (Listbox)
* Uso de tecla Enter para añadir tareas
* Doble clic para marcar tareas como completadas

## Tecnologías Utilizadas

* Python 3
* Tkinter (interfaz gráfica)

## Manejo de Eventos

* Evento de teclado: Enter para agregar tareas
* Eventos de mouse:

  * Clic en botones
  * Doble clic en tareas

## Lógica del Sistema

Las tareas se almacenan en una lista de diccionarios con:

* texto: descripción de la tarea
* completada: estado (True o False)

La interfaz se actualiza dinámicamente según las acciones del usuario.

## Ejecución

1. Abrir el proyecto en PyCharm
2. Ejecutar el archivo `app_tareas.py`

O desde consola:

```bash
python app_tareas.py
```

## Autor

Reyes Vasquez Rosa Magdalena
