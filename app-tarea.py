import tkinter as tk
from tkinter import messagebox

# Clase principal de la aplicación
class ListaTareasApp:
    def __init__(self, root):
        # Configuración inicial de la ventana
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("400x400")

        # Lista donde se almacenan las tareas
        # Cada tarea es un diccionario con texto y estado
        self.tareas = []

        # ========================
        # COMPONENTES DE LA GUI
        # ========================

        # Campo de entrada para escribir tareas
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)

        # Evento: presionar Enter agrega tarea
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Botón para añadir tarea
        self.btn_agregar = tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea)
        self.btn_agregar.pack(pady=5)

        # Botón para marcar tarea como completada
        self.btn_completar = tk.Button(root, text="Marcar como Completada", command=self.marcar_completada)
        self.btn_completar.pack(pady=5)

        # Botón para eliminar tarea
        self.btn_eliminar = tk.Button(root, text="Eliminar Tarea", command=self.eliminar_tarea)
        self.btn_eliminar.pack(pady=5)

        # Lista visual donde se muestran las tareas
        self.listbox = tk.Listbox(root, width=40, height=10)
        self.listbox.pack(pady=10)

        # Evento opcional: doble clic para completar tarea
        self.listbox.bind("<Double-Button-1>", self.marcar_completada_evento)

    # ========================
    # FUNCIONES PRINCIPALES
    # ========================

    def agregar_tarea(self):
        """
        Añade una nueva tarea a la lista.
        Valida que no esté vacía antes de agregar.
        """
        tarea = self.entry.get()

        if tarea.strip() == "":
            messagebox.showwarning("Advertencia", "No puedes agregar una tarea vacía")
            return

        # Se guarda la tarea con estado 'no completada'
        self.tareas.append({"texto": tarea, "completada": False})

        # Se actualiza la interfaz
        self.actualizar_lista()

        # Limpiar campo de entrada
        self.entry.delete(0, tk.END)

    def agregar_tarea_evento(self, event):
        """
        Permite agregar tarea usando la tecla Enter.
        """
        self.agregar_tarea()

    def marcar_completada(self):
        """
        Marca una tarea seleccionada como completada.
        """
        seleccion = self.listbox.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una tarea")
            return

        index = seleccion[0]

        # Cambiar estado de la tarea
        self.tareas[index]["completada"] = True

        # Actualizar visualización
        self.actualizar_lista()

    def marcar_completada_evento(self, event):
        """
        Permite marcar tarea con doble clic.
        """
        self.marcar_completada()

    def eliminar_tarea(self):
        """
        Elimina la tarea seleccionada.
        """
        seleccion = self.listbox.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una tarea")
            return

        index = seleccion[0]

        # Eliminar tarea de la lista
        del self.tareas[index]

        # Actualizar interfaz
        self.actualizar_lista()

    def actualizar_lista(self):
        """
        Refresca la lista visual mostrando el estado de cada tarea.
        """
        self.listbox.delete(0, tk.END)

        for tarea in self.tareas:
            # Si está completada, se muestra con un check
            if tarea["completada"]:
                texto = "✔ " + tarea["texto"]
            else:
                texto = tarea["texto"]

            self.listbox.insert(tk.END, texto)


# ========================
# EJECUCIÓN DEL PROGRAMA
# ========================

if __name__ == "__main__":
    root = tk.Tk()
    app = ListaTareasApp(root)
    root.mainloop()