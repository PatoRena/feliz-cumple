# lluvia_cumple.py
import tkinter as tk
import random

# Crear ventana
root = tk.Tk()
root.title("Feliz Cumpleaños 🎂")
root.configure(bg="black")

# Canvas donde cae el texto
WIDTH, HEIGHT = 800, 600
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black", highlightthickness=0)
canvas.pack()

# Colores festivos
colors = ["#FF4C4C", "#FFD93D", "#6BCB77", "#4D96FF", "#C77DFF", "#FF9F1C"]

# Lista para almacenar los textos cayendo
texts = []

def create_text():
    """Crea un nuevo 'Feliz Cumpleaños' en una posición aleatoria arriba"""
    x = random.randint(50, WIDTH - 50)
    color = random.choice(colors)
    text_id = canvas.create_text(x, 0, text="¡Feliz Cumpleaños!", 
                                 fill=color, font=("Arial", 20, "bold"))
    texts.append((text_id, random.randint(2, 6)))  # (objeto, velocidad)

def animate():
    """Hace caer los textos en cascada"""
    for text, speed in texts[:]:
        canvas.move(text, 0, speed)
        x, y = canvas.coords(text)
        if y > HEIGHT + 30:  # si sale de pantalla, eliminar
            canvas.delete(text)
            texts.remove((text, speed))
    root.after(50, animate)

def spawn():
    """Genera nuevos textos cada cierto tiempo"""
    create_text()
    root.after(500, spawn)  # cada 0.5 segundos

# Iniciar animación
animate()
spawn()

root.mainloop()
