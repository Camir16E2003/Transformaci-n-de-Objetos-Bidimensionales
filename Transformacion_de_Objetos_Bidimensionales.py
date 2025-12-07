import tkinter as tk
import math
import random

class Figura:
    def __init__(self, tipo, vertices, color_relleno):
        self.tipo = tipo
        self.vertices_originales = vertices
        self.color = color_relleno
        
        self.tx = 0.0
        self.ty = 0.0
        self.angulo = 0.0
        self.escala = 1.0

class EditorGrafico:
    def __init__(self, root):
        self.root = root
        self.root.title("Práctica 2: Editor con Multiples Objetos")
        self.root.geometry("1000x700")

        self.objetos = []
        self.indice_seleccionado = -1  

        frame_izq = tk.Frame(root, bg="#222", width=200)
        frame_izq.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(frame_izq, text="AGREGAR", fg="white", bg="#222", font=("Arial", 10, "bold")).pack(pady=10)
        
        btn_cuadro = tk.Button(frame_izq, text="Cuadrado", command=self.add_cuadrado, bg="#444", fg="white", width=15)
        btn_cuadro.pack(pady=5)
        
        btn_triangulo = tk.Button(frame_izq, text="Triangulo", command=self.add_triangulo, bg="#444", fg="white", width=15)
        btn_triangulo.pack(pady=5)
        
        btn_circulo = tk.Button(frame_izq, text="Círculo", command=self.add_circulo, bg="#444", fg="white", width=15)
        btn_circulo.pack(pady=5)

        tk.Label(frame_izq, text="CONTROLES", fg="white", bg="#222", font=("Arial", 10, "bold")).pack(pady=20)
        tk.Label(frame_izq, text="Selecciona una figura\ncon clic izquierdo", fg="#aaa", bg="#222").pack()
        tk.Label(frame_izq, text="-----------------", fg="#555", bg="#222").pack()
        tk.Label(frame_izq, text="Mover: Clic en vacío\nRotar: ◀ ▶\nEscalar: ▲ ▼", fg="#aaa", bg="#222", justify=tk.LEFT).pack(pady=10)

        btn_borrar = tk.Button(frame_izq, text="Borrar Todo", command=self.borrar_todo, bg="#aa0000", fg="white", width=15)
        btn_borrar.pack(side=tk.BOTTOM, pady=20)

        self.canvas = tk.Canvas(root, bg="black", cursor="cross")
        self.canvas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.cx = 400
        self.cy = 350
        self.actualizar_centro_canvas()

        root.bind('<Left>', self.rotar_izquierda)
        root.bind('<Right>', self.rotar_derecha)
        root.bind('<Up>', self.escalar_mas)
        root.bind('<Down>', self.escalar_menos)
        self.canvas.bind('<Button-1>', self.manejar_clic)
        self.canvas.bind('<Configure>', self.al_redimensionar)

        self.dibujar_escena()

    def al_redimensionar(self, event):
        self.actualizar_centro_canvas()
        self.dibujar_escena()

    def actualizar_centro_canvas(self):
        self.root.update_idletasks()
        self.cx = self.canvas.winfo_width() // 2
        self.cy = self.canvas.winfo_height() // 2

    def generar_color(self):
        colores = ["#FF5733", "#33FF57", "#3357FF", "#F333FF", "#33FFF5", "#F5FF33"]
        return random.choice(colores)

    def add_cuadrado(self):
        v = [[-30, -30, 1], [30, -30, 1], [30, 30, 1], [-30, 30, 1]]
        f = Figura("Cuadrado", v, self.generar_color())
        self.objetos.append(f)
        self.indice_seleccionado = len(self.objetos) - 1
        self.dibujar_escena()

    def add_triangulo(self):
        v = [[0, 40, 1], [-35, -30, 1], [35, -30, 1]]
        f = Figura("Triángulo", v, self.generar_color())
        self.objetos.append(f)
        self.indice_seleccionado = len(self.objetos) - 1
        self.dibujar_escena()

    def add_circulo(self):
        v = []
        lados = 30
        radio = 35
        for i in range(lados):
            angulo = (2 * math.pi * i) / lados
            x = radio * math.cos(angulo)
            y = radio * math.sin(angulo)
            v.append([x, y, 1])
        f = Figura("Círculo", v, self.generar_color())
        self.objetos.append(f)
        self.indice_seleccionado = len(self.objetos) - 1
        self.dibujar_escena()

    def borrar_todo(self):
        self.objetos = []
        self.indice_seleccionado = -1
        self.dibujar_escena()

    def obtener_matriz(self, figura):
        rad = math.radians(figura.angulo)
        s = figura.escala
        tx, ty = figura.tx, figura.ty
        
        m00 = s * math.cos(rad)
        m01 = -s * math.sin(rad)
        m02 = tx
        
        m10 = s * math.sin(rad)
        m11 = s * math.cos(rad)
        m12 = ty
        
        return [[m00, m01, m02], [m10, m11, m12], [0, 0, 1]]

    def multiplicar(self, matriz, punto):
        res = [0, 0, 0]
        for i in range(3):
            res[i] = (matriz[i][0]*punto[0] + matriz[i][1]*punto[1] + matriz[i][2]*punto[2])
        return res

    def dibujar_escena(self):
        self.canvas.delete("all")
        
        self.canvas.create_line(0, self.cy, self.canvas.winfo_width(), self.cy, fill="#444", dash=(2, 2))
        self.canvas.create_line(self.cx, 0, self.cx, self.canvas.winfo_height(), fill="#444", dash=(2, 2))

        for i, obj in enumerate(self.objetos):
            matriz = self.obtener_matriz(obj)
            puntos_pantalla = []
            
            for v in obj.vertices_originales:
                pt = self.multiplicar(matriz, v)
                screen_x = self.cx + pt[0]
                screen_y = self.cy - pt[1]
                puntos_pantalla.append(screen_x)
                puntos_pantalla.append(screen_y)
            
            if i == self.indice_seleccionado:
                borde = "white"
                grosor = 3
                cx_obj = self.cx + obj.tx
                cy_obj = self.cy - obj.ty
                self.canvas.create_oval(cx_obj-3, cy_obj-3, cx_obj+3, cy_obj+3, fill="white")
            else:
                borde = "black"
                grosor = 1

            self.canvas.create_polygon(puntos_pantalla, fill=obj.color, outline=borde, width=grosor)

        if self.indice_seleccionado != -1:
            obj = self.objetos[self.indice_seleccionado]
            txt = f"Seleccionado: {obj.tipo} | Pos: ({int(obj.tx)},{int(obj.ty)})"
            self.canvas.create_text(10, 10, anchor="nw", text=txt, fill="yellow", font=("Arial", 12, "bold"))
        else:
            self.canvas.create_text(10, 10, anchor="nw", text="Ningún elemento seleccionado", fill="white")

    def manejar_clic(self, event):
        clic_x = event.x - self.cx
        clic_y = self.cy - event.y 
        
        nuevo_seleccionado = -1
        distancia_minima = 50 
        
        for i, obj in enumerate(self.objetos):
            dist = math.sqrt((clic_x - obj.tx)**2 + (clic_y - obj.ty)**2)
            if dist < distancia_minima:
                nuevo_seleccionado = i

        if nuevo_seleccionado != -1:
            self.indice_seleccionado = nuevo_seleccionado
            self.dibujar_escena()
        else:
            if self.indice_seleccionado != -1:
                obj = self.objetos[self.indice_seleccionado]
                obj.tx = clic_x
                obj.ty = clic_y
                self.dibujar_escena()

    def rotar_izquierda(self, event):
        if self.indice_seleccionado != -1:
            self.objetos[self.indice_seleccionado].angulo += 10
            self.dibujar_escena()

    def rotar_derecha(self, event):
        if self.indice_seleccionado != -1:
            self.objetos[self.indice_seleccionado].angulo -= 10
            self.dibujar_escena()

    def escalar_mas(self, event):
        if self.indice_seleccionado != -1:
            self.objetos[self.indice_seleccionado].escala += 0.1
            self.dibujar_escena()

    def escalar_menos(self, event):
        if self.indice_seleccionado != -1:
            obj = self.objetos[self.indice_seleccionado]
            if obj.escala > 0.2:
                obj.escala -= 0.1
                self.dibujar_escena()

if __name__ == "__main__":
    root = tk.Tk()
    app = EditorGrafico(root)
    root.mainloop()