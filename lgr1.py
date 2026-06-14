from manim import *
import numpy as np

class SimulacionLGR(Scene):
    def construct(self):
        # 1. Configuración del plano complejo
        plano = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.5
            }
        )
        plano.add_coordinates()
        
        # Título principal (arriba al centro)
        titulo = Text("Lugar Geométrico de las Raíces (LGR)", font_size=24)
        titulo.to_edge(UP, buff=0.3)
        
        # --- CAMBIO DE POSICIÓN DE LA ECUACIÓN ---
        ecuacion = Text("G(s) = K / [s(s² + s + 1)(s+2)]", font_size=16, color=YELLOW)
        
        # La movemos a la esquina superior derecha (Upper Right)
        ecuacion.to_corner(UR, buff=0.5)
        
        # Creamos un rectángulo de fondo para que la rejilla no moleste la visibilidad
        fondo_ecuacion = SurroundingRectangle(ecuacion, color=BLACK, fill_opacity=0.8, stroke_width=0, buff=0.2)
        
        # Agrupamos el fondo y el texto para que aparezcan juntos
        info_tf = VGroup(fondo_ecuacion, ecuacion)
        # -----------------------------------------

        self.play(FadeIn(plano))
        self.play(Write(titulo), FadeIn(info_tf))
        self.wait(1)

        # 2. Dibujar los Polos (2 reales y 2 complejos)
        posiciones_polos = [
            plano.c2p(0, 0),
            plano.c2p(-2, 0),
            plano.c2p(-0.5, np.sqrt(3)/2),
            plano.c2p(-0.5, -np.sqrt(3)/2)
        ]
        
        polos_mobjects = VGroup()
        for pos in posiciones_polos:
            cross = Cross(scale_factor=0.15, stroke_width=3, color=RED)
            cross.move_to(pos)
            polos_mobjects.add(cross)
            
        self.play(FadeIn(polos_mobjects, scale=1.5))
        self.wait(1)

        # 3. Trayectoria en el eje real
        eje_real = Line(plano.c2p(-2, 0), plano.c2p(0, 0), color=PURPLE, stroke_width=4)
        self.play(Create(eje_real))

        # 4. Cálculo de las 4 ramas
        r1_pts, r2_pts, r3_pts, r4_pts = [], [], [], []
        valores_k = np.linspace(0.001, 12, 300)
        
        for k in valores_k:
            raices = np.roots([1, 3, 3, 2, k])
            raices = sorted(raices, key=lambda r: (r.real, r.imag))
            r1_pts.append(plano.c2p(raices[0].real, raices[0].imag))
            r2_pts.append(plano.c2p(raices[1].real, raices[1].imag))
            r3_pts.append(plano.c2p(raices[2].real, raices[2].imag))
            r4_pts.append(plano.c2p(raices[3].real, raices[3].imag))

        ramas = VGroup()
        for pts_lista in [r1_pts, r2_pts, r3_pts, r4_pts]:
            rama_curva = VMobject(color=PURPLE, stroke_width=4)
            rama_curva.set_points_as_corners(pts_lista)
            ramas.add(rama_curva)

        self.play(Create(ramas), run_time=4)
        self.wait(2)