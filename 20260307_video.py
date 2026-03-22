from manim import *
import numpy as np

class demo(Scene):
    
    def construct(self):
        ### --- Parameter ---
        hoch = 1.2           # wie weit es nach oben soll
        eps = 1e-6
        center = hoch*UP

        R = 2                      # Radius des großen Kreises
        kreis_abstand = -4         # Abstand Kreismittelpunkt von der Mitte am Anfang
        kreis_center = kreis_abstand * RIGHT + hoch * UP
        loops_red  = 4             # wie oft der rote Punkt den Kreis durchläuft
        loops_red_extra = 1

        r = 1                      # Radius der Schleifen der Acht
        oben_center  = (r+hoch) * UP
        unten_center = (r-hoch) * DOWN
        acht_abstand = 4           # Abstand Achtmittelpunkt von der Mitte am Anfang
        oben_acht_center  = acht_abstand * RIGHT + oben_center
        unten_acht_center = acht_abstand * RIGHT + unten_center
        loops_blue = 4             # wie oft der blaue Punkt die Acht durchläuft
        loops_blue_extra = 1

        r1 = 1*R/15
        r2 = 2*R/15
        r3 = 3*R/15
        r4 = 4*R/15
        r5 = 5*R/15
        loops_green = 2
        loops_green_extra = 1

        ### --- Hilfsfunktionen ---
        def make_grow_line(center, radius):
            def _grow(mob, alpha) :
                a = max(alpha, eps)
                mob.put_start_and_end_on(
                    center + (center + LEFT * radius - center) * a,
                    center + (center + RIGHT * radius - center) * a
                )
            return _grow

        ### --- Kreis ---
        def circle_param(t):
            theta = PI/2 + t # Start oben 
            return kreis_center + R * (np.cos(theta) * RIGHT + np.sin(theta) * UP)

        kreis_path = ParametricFunction(
            circle_param,
            t_range=[0, loops_red * TAU],
        ).set_stroke(WHITE, 10)

        kreis_extra_path = ParametricFunction(
            circle_param,
            t_range=[0, loops_red_extra * TAU],
        ).set_stroke(opacity=0)

        # --- Durchmesser des Kreises ---
        diameter = Line(center + eps*LEFT, center + eps*RIGHT).set_stroke(WHITE, 8)
        grow_diameter = make_grow_line(center, R)
        D_label = MathTex("d").scale(0.8).next_to(diameter, DOWN, buff=0.25)
        
        # --- Formel unter dem Kreis ---
        formel_kreis = MathTex("U_{Kreis}", "=", r"\pi", r"\cdot", "d").scale(1.2)
        formel_kreis.next_to(center, DOWN, buff=3.0)  # unterhalb des Kreises
        formel_kreis.align_to(center, ORIGIN)         # horizontal mittig zum Kreismittelpunkt
        

        ### --- Acht (zwei Kreise, Berührung in der Mitte) ---
        oben_kreis  = Circle(radius=r).shift(oben_acht_center).set_stroke(WHITE, 10)
        unten_kreis = Circle(radius=r).shift(unten_acht_center).set_stroke(WHITE, 10)

        # Ein durchgehender Pfad für die Acht (ohne Sprung):
        # Pfad-Segmentlängen:
        #   S1: PI   (oberer Kreis, rechter Halbkreis, CW)
        #   S2: TAU  (unterer Kreis, volle Runde, CCW)
        #   S3: PI   (oberer Kreis, linker Halbkreis, CW)
        # Gesamt: 4PI
        L1 = PI
        L2 = TAU
        L3 = PI
        L  = L1 + L2 + L3  # = 4PI

        def acht(t):
            # Wiederholungen ohne Sprung: t auf eine Periode zurückfalten
            u = t % L

            # S1: oberer Kreis, rechter Halbkreis im Uhrzeigersinn
            # Start: oben (angle = PI/2), Ende: Berührpunkt (angle = -PI/2)
            if u < L1:
                angle = PI/2 - u
                return oben_acht_center + r * (np.cos(angle) * RIGHT + np.sin(angle) * UP)

            u -= L1

            # S2: unterer Kreis, volle Runde gegen den Uhrzeigersinn
            # Start/Ende: Berührpunkt (oben am unteren Kreis, angle = PI/2)
            if u < L2:
                angle = PI/2 + u
                return unten_acht_center + r * (np.cos(angle) * RIGHT + np.sin(angle) * UP)

            u -= L2

            # S3: oberer Kreis, linker Halbkreis im Uhrzeigersinn
            # Start: Berührpunkt (angle = -PI/2), Ende: oben (angle = -3PI/2 == PI/2)
            angle = -PI/2 - u
            return oben_acht_center + r * (np.cos(angle) * RIGHT + np.sin(angle) * UP)

        pfad = ParametricFunction(
            acht,
            t_range=[0, loops_blue * L],
        ).set_stroke(opacity=0)

        extra_pfad = ParametricFunction(
            acht,
            t_range=[0, loops_blue_extra * L],
        ).set_stroke(opacity=0)

        # --- Durchmesser der Kreise ---
        diameter_oben = Line(oben_center + eps*LEFT, oben_center + eps*RIGHT).set_stroke(WHITE, 8)
        diameter_unten = Line(unten_center + eps*LEFT, unten_center + eps*RIGHT).set_stroke(WHITE, 8)
        grow_diameter_oben = make_grow_line(oben_center, r)
        grow_diameter_unten = make_grow_line(unten_center, r)
        D1_label = MathTex("d_1").scale(0.8).next_to(diameter_oben, DOWN, buff=0.2)
        D2_label = MathTex("d_2").scale(0.8).next_to(diameter_unten, DOWN, buff=0.2)

        # --- Formel unter der Acht ---
        formel_acht = MathTex("U_{Acht}", "=", r"\pi", r"\cdot", "d_1", "+", r"\pi", r"\cdot", "d_2").scale(1.2)
        formel_acht.next_to(unten_center, DOWN, buff=2.0)  
        formel_acht.align_to(unten_center, ORIGIN)         

        formel_acht2 = MathTex("U_{Acht}", "=", r"\pi", r"\left(", "d_1", "+", "d_2", r"\right)").scale(1.2)
        formel_acht2.next_to(unten_acht_center, DOWN, buff=2.0)
        formel_acht2.align_to(unten_acht_center, ORIGIN)

        ### --- Finale Formel ---
        formel_final = MathTex("U_{Kreis}", "=", r"\pi", r"\cdot", "d",
                               "=", r"\pi", r"\left(", "d_1", "+", "d_2", r"\right)", "=", "U_{Acht}").scale(1.2)
        formel_final.next_to(kreis_center-kreis_abstand * RIGHT, DOWN, buff=3.0)  
        formel_final.align_to(kreis_center-kreis_abstand * RIGHT, ORIGIN)   
        
        ### --- Schneemann mit 5 Kugel --- 
        radien = np.array([r1,r2,r3,r4,r5], dtype=float)
        centers = [center + R*UP + r1*DOWN]

        for i in range(1, len(radien)):
            centers.append(centers[-1] + (radien[i-1] + radien[i])*DOWN)

        kreise = VGroup(*[Circle(radius=radien[i]).shift(centers[i]).set_stroke(WHITE, 10) for i in range(5)]) 
        
        rechte_halbkreise = []
        for rr, c in zip(radien, centers):
            rechts = Arc(
                radius=rr,
                start_angle=PI/2,
                angle=-PI,
            ).shift(c).set_stroke(WHITE, 10)

            rechte_halbkreise.append(rechts)
        rechte_halbkreise = VGroup(*rechte_halbkreise)

        halbkreis_laengen = [PI * rr for rr in radien]
        L_rechts = sum(halbkreis_laengen)
        L_links = sum(halbkreis_laengen)
        L_total = L_rechts + L_links

        def stapel_pfad(t):
            u = t % L_total

            # Rechte Hälften: von oben nach unten (im Uhrzeigersinn)
            for i in range(5):
                seg_len = PI * radien[i]
                if u < seg_len:
                    angle = PI/2 - u / radien[i]
                    return centers[i] + radien[i] * (
                        np.cos(angle) * RIGHT + np.sin(angle) * UP
                    )
                u -= seg_len

            # Linke Hälften: von unten nach oben (im Uhrzeigersinn)
            for i in range(4, -1, -1):
                seg_len = PI * radien[i]
                if u < seg_len:
                    angle = -PI/2 - u / radien[i]
                    return centers[i] + radien[i] * (
                        np.cos(angle) * RIGHT + np.sin(angle) * UP
                    )
                u -= seg_len

            # sollte nie erreicht werden
            return centers[0] + radien[0] * UP
        
        pfad_kreise = ParametricFunction(
            stapel_pfad,
            t_range=[0, loops_green * L_total],
        ).set_stroke(opacity=0)

        pfad_kreise_extra = ParametricFunction(
            stapel_pfad,
            t_range=[0, loops_green_extra * L_total],
        ).set_stroke(opacity=0)

        def make_spiral_path(arcs, start_point):
            path = VMobject()
            current = np.array(start_point)

            first = True
            for arc in arcs:
                a = arc.copy()

                # Prüfen, welches Ende näher am aktuellen Punkt liegt
                if np.linalg.norm(a.get_end() - current) < np.linalg.norm(a.get_start() - current):
                     a.reverse_points()

                pts = a.get_points()

                if first:
                    path.set_points(pts)
                    first = False
                else:
                    path.append_points(pts[1:])

                current = a.get_end()

            return path
        
        # --- Formel unter dem Schneemann ---
        formel_spirale = MathTex("U_{5Kreise}", "=", r"\pi", r"\cdot", "d_1", "+", r"\pi", r"\cdot", "d_2"
                                 "+", r"\pi", r"\cdot", "d_3""+", r"\pi", r"\cdot", "d_4""+", r"\pi", r"\cdot", "d_5").scale(1.2)
        formel_spirale.next_to(unten_center, DOWN, buff=2.0)  
        formel_spirale.align_to(unten_center, ORIGIN)         

        formel_spirale2 = MathTex("U_{5Kreise}", "=", r"\pi", r"\left(", "d_1", "+", "d_2","+", "d_3","+", "d_4","+", "d_5", r"\right)").scale(1.2)
        formel_spirale2.next_to(unten_center, DOWN, buff=2.0)
        formel_spirale2.align_to(unten_center, ORIGIN)

        formel_spirale_zusatz = MathTex("=", r"\pi", r"\cdot", "d").scale(1.2)
        formel_spirale_zusatz.next_to(formel_spirale2, RIGHT, buff=0.1)

        formel_spirale3 = MathTex("U_{Spirale}", "=", "U_{5Kreise}", "=", "U_{Kreis}").scale(1.2)
        formel_spirale3.next_to(unten_center, DOWN, buff=2.0)
        formel_spirale3.align_to(unten_center, ORIGIN)

        ### --- End Formel ---
        formel_ende = MathTex("U_{Kreis}", "=", "U_{Spirale}", "=", "U_{Acht}").scale(1.2)
        formel_ende.next_to(unten_center, DOWN, buff=2.0)  
        formel_ende.align_to(unten_center, ORIGIN)  

        ### --- Punkte ---
        rot = Dot(radius=0.15, color=RED).move_to(kreis_path.get_start())
        blau = Dot(radius=0.15, color=BLUE).move_to(pfad.get_start()) 
        gruen = Dot(radius=0.15, color=GREEN, point=stapel_pfad(0)) 


        ### --- Animation ---
        self.play(FadeIn(kreis_path, oben_kreis, unten_kreis), run_time=2)
        self.play(FadeIn(blau, rot), run_time = 2)
        # 3 Sekunden
        self.play(
            MoveAlongPath(rot, kreis_path, rate_func=linear),
            MoveAlongPath(blau, pfad, rate_func=linear),
            run_time=32
        )
        # 36 Sekunden
        self.add(diameter)
        g_kreis = VGroup(kreis_path, rot, diameter)
        g_acht = VGroup(oben_kreis, unten_kreis, blau)

        self.play(
            AnimationGroup(
                FadeOut(g_acht, run_time=2), 
                Succession(
                    g_kreis.animate(run_time = 4).shift(-kreis_abstand * RIGHT),
                    Wait(4),
                    UpdateFromAlphaFunc(diameter, grow_diameter, run_time=2),
                    FadeIn(D_label, run_time=0.4),
                    FadeIn(formel_kreis, run_time=0.6)
                ),
                lag_ratio=0
            )
        )
        g_kreis.add(diameter, D_label, formel_kreis)
        # 47 Sekunden
        self.wait(2)
        self.play(
            g_kreis.animate(run_time=4).shift(kreis_abstand*RIGHT)
        )
        # 53 Sekunden
        self.play(
            AnimationGroup(
                FadeOut(g_kreis, run_time=2),
                FadeIn(g_acht, run_time=2)
            )
        )
        # 55 Sekunden
        self.add(diameter_oben, diameter_unten)
        self.play(
            Succession(
                g_acht.animate(run_time=4).shift(-acht_abstand  * RIGHT),
                Wait(3),
                AnimationGroup(
                    UpdateFromAlphaFunc(diameter_oben, grow_diameter_oben, run_time = 2),
                    UpdateFromAlphaFunc(diameter_unten, grow_diameter_unten, run_time = 2),
                    lag_ratio=0,
                ),
                FadeIn(D1_label, D2_label, run_time=0.4),
                FadeIn(formel_acht, run_time=0.6), 
            ),
            lag_ratio = 0
        )
        g_acht.add(diameter_oben, diameter_unten, D1_label, D2_label, formel_acht)
        # 66 Sekunden
        self.play(
            g_acht.animate(run_time=4).shift(acht_abstand  * RIGHT)
        )
        # hier kam es später beim Verschieben zu Problemen mit formel_kreis, deshalb wird es hier schon rausgenommen
        g_kreis.remove(formel_kreis)
        self.play(
            FadeIn(g_kreis, formel_kreis, run_time = 2), 
        )
        # 72 Sekunden
        g_acht.remove(formel_acht)
        self.add(kreis_extra_path, extra_pfad)
        g_kreis.add(kreis_extra_path)
        g_acht.add(extra_pfad)
        self.play(
            AnimationGroup(
                g_kreis.animate.shift(-kreis_abstand * RIGHT),
                g_acht.animate.shift(-acht_abstand  * RIGHT),
                run_time = 4
            )
        )
        # 76 Sekunden
        self.add_foreground_mobject(rot)
        self.add_foreground_mobject(blau)
        phi = 90 * DEGREES
        self.play(
            AnimationGroup(
                Rotate(diameter, phi, about_point=diameter.get_center(), run_time=6),
                Rotate(diameter_oben,phi, about_point=diameter_oben.get_center(), run_time=6),
                Rotate(diameter_unten,phi, about_point=diameter_unten.get_center(), run_time=6),
                D_label.animate.next_to(diameter, LEFT, buff=-1),
                D1_label.animate.next_to(diameter_oben, RIGHT, buff=-0.7),
                D2_label.animate.next_to(diameter_unten, RIGHT, buff=-0.7),
            )
        )
        # 82 Sekunden
        self.wait(16)
        # 98 Sekunden
        self.play(
            TransformMatchingTex(formel_acht, formel_acht2),
            run_time = 4
        )
        # 102 Sekunden
        self.wait(4)
        self.play(
            FadeOut(formel_acht2, formel_kreis, run_time = 2),
            FadeIn(formel_final, run_time = 2)
        )
        # 108 Sekunden 
        self.play(
            MoveAlongPath(rot, kreis_extra_path, rate_func = linear),
            MoveAlongPath(blau, extra_pfad, rate_func = linear),
            run_time = 8
        )
        # 116 Sekunden
        self.wait(2)
        # 118 Sekunden
        self.remove_foreground_mobjects(rot, blau)
        self.play(
            FadeOut(formel_final, g_kreis, g_acht),
            run_time=2
        )
        self.wait(2)
        # 122 Sekunden
        self.play(
            FadeIn(kreise, run_time = 2),
        )
        # 124 Sekunden
        self.play(
            FadeIn(gruen, run_time = 2)
        )
        # 126 Sekunden
        self.play(
            AnimationGroup(
                MoveAlongPath(gruen, pfad_kreise, rate_func=linear, run_time = 16),
                Succession(
                    Wait(12),
                    FadeIn(formel_spirale, run_time=2)
                )
            )
        )
        # 142 Sekunden
        self.wait(12)
        # 156 Sekunden
        self.play(
            TransformMatchingTex(formel_spirale, formel_spirale2),
            run_time = 4
        )
        # 160 Sekunden
        g_kreis.remove(D_label)
        self.add_foreground_mobject(rot)
        self.add_foreground_mobject(gruen)
        self.play(
            FadeIn(g_kreis),
            run_time = 2
        )
        # 162 Sekunden
        self.wait(10)
        # 172 Sekunden
        self.play(
            FadeIn(formel_spirale_zusatz, run_time=2)
        )
        # 174 Sekunden
        self.play(
            AnimationGroup(
                MoveAlongPath(gruen, pfad_kreise_extra, rate_func=linear, run_time = 8),
                MoveAlongPath(rot, kreis_extra_path, rate_func = linear, run_time = 8),
            )
        )
        # 182 Sekunden
        self.play(
            FadeOut(g_kreis, formel_spirale2, formel_spirale_zusatz),
            run_time = 2
        )
        self.remove_foreground_mobject(rot)
        self.remove(rot)
        # 184 Sekunden
        self.wait(4)
        # 188 Sekunden 
        self.add(rechte_halbkreise)

        self.play(
            FadeOut(gruen, kreise, run_time=2)
        )
        self.remove_foreground_mobject(gruen)
        self.remove(gruen)
        # 190 Sekunden
        self.wait(2)
        for i in range(4):
            self.play(
                Rotate(VGroup(*rechte_halbkreise[:i+1]), PI, about_point=centers[i] + radien[i]*DOWN), 
                run_time=0.5
            )
        # 196 Sekunden
        self.add(gruen)
        gruen.move_to(centers[4] + radien[4]*DOWN)
        self.play(
            FadeIn(gruen, run_time = 2)
            )
        # 198 Sekunden
        spiral_in = make_spiral_path(
            [rechte_halbkreise[4], rechte_halbkreise[3], rechte_halbkreise[2], rechte_halbkreise[1], rechte_halbkreise[0]],
            gruen.get_center()
        )
        spiral_out = spiral_in.copy().reverse_points()

        self.play(
            AnimationGroup(
                Succession(
                    MoveAlongPath(gruen, spiral_in, rate_func=linear),
                    MoveAlongPath(gruen, spiral_out, rate_func=linear),
                    run_time = 8
                ),
                Succession(
                    Wait(4),
                    FadeIn(formel_spirale3, run_time = 2)
                )
            )
        )
        # 206 Sekunden
        g_kreis.remove(diameter)
        g_acht.remove(D1_label, D2_label, diameter_oben, diameter_unten)
        rot.shift(kreis_abstand * RIGHT)
        g_kreis.shift(kreis_abstand * RIGHT)
        g_acht.shift(acht_abstand  * RIGHT)
        self.play(
            FadeOut(formel_spirale3, run_time=2),
            FadeIn(rot, g_kreis, g_acht, formel_ende, run_time=2)
        )
        self.play(
            Succession(
                MoveAlongPath(gruen, spiral_in, rate_func=linear),
                MoveAlongPath(gruen, spiral_out, rate_func=linear),
            ),
            MoveAlongPath(rot, kreis_extra_path, rate_func = linear),
            MoveAlongPath(blau, extra_pfad, rate_func = linear),
        run_time = 8
        )
        # 214 Sekunden
        self.play(
            Succession(
                MoveAlongPath(gruen, spiral_in, rate_func=linear),
                MoveAlongPath(gruen, spiral_out, rate_func=linear),
            ),
            MoveAlongPath(rot, kreis_extra_path, rate_func = linear),
            MoveAlongPath(blau, extra_pfad, rate_func = linear),
        run_time = 8
        )
        # 222 Sekunden
        self.play(
            Succession(
                MoveAlongPath(gruen, spiral_in, rate_func=linear),
                MoveAlongPath(gruen, spiral_out, rate_func=linear),
            ),
            MoveAlongPath(rot, kreis_extra_path, rate_func = linear),
            MoveAlongPath(blau, extra_pfad, rate_func = linear),
        run_time = 8
        )
        # 230 Sekunden
        self.wait(5)
