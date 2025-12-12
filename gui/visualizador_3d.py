import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.turbina_selector import TurbinaSelector

class Visualizador3D:
    @staticmethod
    def crear_turbina_pelton_3d(ax, escala=1.0, diametro_inyector=None, angulo_giro=0, animar_flujo=False):
        """Crea visualización 3D de Turbina Pelton con etiquetas y animación"""
        ax.clear()
        ax.set_title('Turbina Pelton - Vista de Impulso', fontsize=14, fontweight='bold', pad=20)
        
        # Parámetros geométricos
        radio_rodete = 2.0 * escala
        ancho_rodete = 0.5 * escala
        radio_eje = 0.3 * escala
        largo_eje = 3.0 * escala
        
        # --- EJE (Shaft) ---
        # Cilindro horizontal (Eje X)
        x_eje = np.linspace(-largo_eje/2, largo_eje/2, 20)
        theta = np.linspace(0, 2*np.pi, 20)
        X_eje, T_eje = np.meshgrid(x_eje, theta)
        Y_eje = radio_eje * np.cos(T_eje)
        Z_eje = radio_eje * np.sin(T_eje)
        
        ax.plot_surface(X_eje, Y_eje, Z_eje, color='#7f8c8d', alpha=1.0, shade=True) # Gris acero
        
        # --- RODETE (Runner) ---
        # Disco central
        r_disco = np.linspace(radio_eje, radio_rodete*0.8, 10)
        theta_disco = np.linspace(0, 2*np.pi, 30)
        R_d, T_d = np.meshgrid(r_disco, theta_disco)
        Y_d = R_d * np.cos(T_d)
        Z_d = R_d * np.sin(T_d)
        X_d = np.zeros_like(Y_d)
        
        ax.plot_surface(X_d - ancho_rodete/4, Y_d, Z_d, color='#95a5a6', alpha=0.9)
        ax.plot_surface(X_d + ancho_rodete/4, Y_d, Z_d, color='#95a5a6', alpha=0.9)
        
        # --- CUCHARAS (Buckets) ---
        num_cucharas = 18
        for i in range(num_cucharas):
            ang = (2*np.pi / num_cucharas) * i + angulo_giro
            
            # Centro de la cuchara
            yc = radio_rodete * np.cos(ang)
            zc = radio_rodete * np.sin(ang)
            
            # Dibujar esfera deformada como cuchara
            u = np.linspace(0, 2 * np.pi, 10)
            v = np.linspace(0, np.pi, 10)
            x = 0.4 * escala * np.outer(np.cos(u), np.sin(v))
            y = 0.5 * escala * np.outer(np.sin(u), np.sin(v))
            z = 0.3 * escala * np.outer(np.ones(np.size(u)), np.cos(v))
            
            # Rotar y trasladar
            # (Simplificación visual: solo trasladamos)
            ax.plot_surface(x, y + yc, z + zc, color='#f1c40f', shade=True) # Dorado/Bronce

        # --- INYECTOR (Nozzle) ---
        # Cilindro abajo disparando hacia arriba (tangencial)
        y_iny = -radio_rodete
        z_iny = -radio_rodete - 1.5*escala
        
        # Tubo inyector
        h_iny = np.linspace(0, 1.5*escala, 10)
        theta_iny = np.linspace(0, 2*np.pi, 15)
        H_iny, T_iny = np.meshgrid(h_iny, theta_iny)
        X_iny = 0.4 * escala * np.cos(T_iny)
        Y_iny = 0.4 * escala * np.sin(T_iny) + y_iny
        Z_iny = H_iny + z_iny
        
        ax.plot_surface(X_iny, Y_iny, Z_iny, color='#34495e', alpha=1.0)
        
        # Chorro de agua
        z_chorro = np.linspace(z_iny + 1.5*escala, 0, 20) # Hasta el rodete
        Z_c, T_c = np.meshgrid(z_chorro, theta_iny)
        X_c = 0.1 * escala * np.cos(T_c)
        Y_c = 0.1 * escala * np.sin(T_c) + y_iny
        
        ax.plot_surface(X_c, Y_c, Z_c, color='#00ffff', alpha=0.6) # Cian brillante
        
        # --- SIMULACIÓN DE AGUA (Partículas) ---
        if animar_flujo:
            # Generar partículas en el chorro
            num_particulas = 200
            # Trayectoria del chorro (lineal hacia el rodete)
            t_vals = np.linspace(0, 1, num_particulas)
            
            # Variación aleatoria para efecto de spray
            jitter = (np.random.rand(num_particulas, 3) - 0.5) * 0.2 * escala
            
            # Posición base del inyector
            x_start, y_start, z_start = 0, y_iny, z_iny + 1.5*escala
            # Posición final (impacto cuchara inferior)
            x_end, y_end, z_end = 0, y_iny, -radio_rodete + 0.3*escala
            
            x_p = x_start + (x_end - x_start) * t_vals + jitter[:,0]
            y_p = y_start + (y_end - y_start) * t_vals + jitter[:,1]
            z_p = z_start + (z_end - z_start) * t_vals + jitter[:,2]
            
            ax.scatter(x_p, y_p, z_p, c='cyan', marker='o', s=50, alpha=0.9, depthshade=False)
            
            # Rebote en el rodete (splash)
            theta_splash = np.random.uniform(0, 2*np.pi, 100)
            r_splash = np.random.uniform(0.5, 2.5, 100) * escala
            
            x_s = r_splash * np.cos(theta_splash) * 0.8 # Más volumen
            y_s = r_splash * np.sin(theta_splash) + y_end
            z_s = np.random.uniform(-1.0, 1.0, 100)*escala + z_end
            
            ax.scatter(x_s, y_s, z_s, c='white', marker='.', s=30, alpha=0.95)
        
        # --- ETIQUETAS ---
        bbox_props = dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8)
        ax.text(0, radio_rodete*1.2, radio_rodete*1.2, "Rodete Pelton", color='black', fontsize=11, fontweight='bold', bbox=bbox_props)
        ax.text(0, y_iny*1.2, z_iny, "Inyector", color='black', fontsize=11, bbox=bbox_props)
        ax.text(largo_eje/2, 0, 0, "Eje Generador", color='black', fontsize=10, bbox=bbox_props)
        ax.text(0, y_iny, -radio_rodete/2, "Chorro", color='blue', fontsize=11, style='italic', bbox=bbox_props)

        # Configuración
        ax.set_box_aspect([1, 1, 1])
        ax.set_axis_off()
        ax.set_facecolor('white')

    @staticmethod
    def crear_turbina_francis_3d(ax, escala=1.0, angulo_giro=0, animar_flujo=False):
        """Crea visualización 3D de Turbina Francis con etiquetas y animación"""
        ax.clear()
        ax.set_title('Turbina Francis - Vista de Reacción', fontsize=14, fontweight='bold', pad=20)
        
        # --- CARCASA ESPIRAL (Volute) ---
        # Toroide con radio decreciente
        n_points = 100
        theta = np.linspace(0, 2*np.pi * 0.9, n_points) # No cierra completo
        
        # Radio mayor (distancia al centro)
        R_major = 2.5 * escala
        # Radio menor (grosor del tubo) - va disminuyendo
        r_minor = np.linspace(0.8, 0.2, n_points) * escala
        
        # Malla
        phi = np.linspace(0, 2*np.pi, 20)
        THETA, PHI = np.meshgrid(theta, phi)
        R_MINOR, _ = np.meshgrid(r_minor, phi)
        
        # Coordenadas toroide espiral
        X = (R_major + R_MINOR * np.cos(PHI)) * np.cos(THETA)
        Y = (R_major + R_MINOR * np.cos(PHI)) * np.sin(THETA)
        Z = R_MINOR * np.sin(PHI)
        
        ax.plot_surface(X, Y, Z, color='#3498db', alpha=0.3, edgecolor='none') # Azul transparente
        
        # --- RODETE (Runner) ---
        # Cilindro central con álabes
        z_rodete = np.linspace(-0.5*escala, 0.5*escala, 10)
        theta_rod = np.linspace(0, 2*np.pi, 30)
        Z_r, T_r = np.meshgrid(z_rodete, theta_rod)
        X_r_stat = 1.0 * escala * np.cos(T_r)
        Y_r_stat = 1.0 * escala * np.sin(T_r)
        # Rotación del cilindro
        X_r = X_r_stat * np.cos(angulo_giro) - Y_r_stat * np.sin(angulo_giro)
        Y_r = X_r_stat * np.sin(angulo_giro) + Y_r_stat * np.cos(angulo_giro)
        
        ax.plot_surface(X_r, Y_r, Z_r, color='#f39c12', alpha=1.0) # Naranja mecánico
        
        # Álabes (simulados como aletas)
        num_alabes = 12
        for i in range(num_alabes):
            ang = (2*np.pi/num_alabes) * i + angulo_giro
            x_a = np.array([0.8, 1.5]) * escala * np.cos(ang)
            y_a = np.array([0.8, 1.5]) * escala * np.sin(ang)
            z_a = np.array([-0.5, 0.5]) * escala
            
            X_a, Z_a = np.meshgrid(x_a, z_a)
            Y_a, _ = np.meshgrid(y_a, z_a)
            
            ax.plot_surface(X_a, Y_a, Z_a, color='#d35400', alpha=0.9)
            
        # --- TUBO DE ASPIRACIÓN (Draft Tube) ---
        # Cono hacia abajo
        z_tubo = np.linspace(-0.5*escala, -2.5*escala, 20)
        theta_tubo = np.linspace(0, 2*np.pi, 30)
        Z_t, T_t = np.meshgrid(z_tubo, theta_tubo)
        
        # Radio aumenta hacia abajo (difusor)
        radio_tubo = 1.0 * escala * (1 + 0.5 * ((-0.5*escala - Z_t)/2.0))
        
        X_t = radio_tubo * np.cos(T_t)
        Y_t = radio_tubo * np.sin(T_t)
        
        ax.plot_surface(X_t, Y_t, Z_t, color='#95a5a6', alpha=0.4) # Gris transparente

        # --- SIMULACIÓN DE AGUA ---
        if animar_flujo:
            # 1. Flujo en cámara espiral (puntos azules orbitando)
            theta_flow = np.linspace(0, 4*np.pi, 180) # Más puntos
            r_flow = np.linspace(R_major, 1.0*escala, 180)
            
            # Añadir offset de fase para movimiento
            phase_offset = (angulo_giro * 2) % (2*np.pi) 
            
            x_f = r_flow * np.cos(theta_flow + phase_offset)
            y_f = r_flow * np.sin(theta_flow + phase_offset)
            z_f = np.zeros_like(x_f)
            
            ax.scatter(x_f, y_f, z_f, c='dodgerblue', marker='o', s=40, alpha=0.9)
            
            # 2. Flujo descendente en tubo de aspiración
            z_down = np.linspace(-0.5*escala, -2.5*escala, 80)
            r_down = np.linspace(1.0*escala, 1.5*escala, 80)
            
            ang_spiral = np.linspace(0, 4*np.pi, 80) + angulo_giro
            
            x_d = r_down * np.cos(ang_spiral)
            y_d = r_down * np.sin(ang_spiral)
            
            ax.scatter(x_d, y_d, z_down, c='cyan', marker='o', s=40, alpha=0.8)
        
        # --- ETIQUETAS ---
        bbox_props = dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8)
        ax.text(R_major, 0, 0, "Cámara Espiral", color='blue', fontsize=11, bbox=bbox_props)
        ax.text(0, 0, 0.6*escala, "Rodete Francis", color='black', fontsize=11, fontweight='bold', bbox=bbox_props)
        ax.text(0, 0, -2.0*escala, "Tubo de Aspiración", color='gray', fontsize=10, bbox=bbox_props)
        
        ax.set_box_aspect([1, 1, 1.2])
        ax.set_axis_off()
        ax.set_facecolor('white')

    @staticmethod
    def crear_turbina_kaplan_3d(ax, escala=1.0, angulo_giro=0, animar_flujo=False):
        """Crea visualización 3D de Turbina Kaplan con etiquetas y animación"""
        ax.clear()
        ax.set_title('Turbina Kaplan - Flujo Axial', fontsize=14, fontweight='bold', pad=20)
        
        # --- CUBO (Hub) ---
        # Ogiva central
        z_hub = np.linspace(-1.0*escala, 1.0*escala, 30)
        theta = np.linspace(0, 2*np.pi, 30)
        Z_h, T_h = np.meshgrid(z_hub, theta)
        
        # Forma de bala
        radio_hub = 0.8 * escala * np.sqrt(1 - (Z_h/(1.2*escala))**2)
        radio_hub[np.isnan(radio_hub)] = 0
        
        X_h = radio_hub * np.cos(T_h)
        Y_h = radio_hub * np.sin(T_h)
        
        ax.plot_surface(X_h, Y_h, Z_h, color='#c0392b', alpha=1.0) # Rojo oscuro
        
        # --- ÁLABES (Blades) ---
        # Hélice
        num_alabes = 5
        for i in range(num_alabes):
            ang_base = (2*np.pi/num_alabes) * i + angulo_giro
            
            # Superficie del álabe
            r = np.linspace(0.8*escala, 2.5*escala, 10)
            th = np.linspace(ang_base - 0.3, ang_base + 0.3, 10)
            R, TH = np.meshgrid(r, th)
            
            X = R * np.cos(TH)
            Y = R * np.sin(TH)
            # Torsión del álabe
            Z = 0.5 * escala * (TH - ang_base)
            
            ax.plot_surface(X, Y, Z, color='#e74c3c', alpha=0.9) # Rojo claro
            
        # --- CÁMARA (Housing) ---
        # Cilindro exterior transparente
        z_cam = np.linspace(-1.5*escala, 1.5*escala, 20)
        Z_c, T_c = np.meshgrid(z_cam, theta)
        X_c = 2.6 * escala * np.cos(T_c)
        Y_c = 2.6 * escala * np.sin(T_c)
        
        ax.plot_surface(X_c, Y_c, Z_c, color='#ecf0f1', alpha=0.2, edgecolor='#bdc3c7')
        
        # --- SIMULACIÓN DE AGUA ---
        if animar_flujo:
            # Flujo axial vertical
            num_streams = 20
            pts_per_stream = 25
            
            for k in range(num_streams):
                angle_stream = (2*np.pi/num_streams) * k + angulo_giro*0.5
                r_stream = 1.8 * escala
                
                z_s = np.linspace(1.5*escala, -1.5*escala, pts_per_stream)
                
                # Torsión del flujo al pasar por la hélice
                torsion = np.zeros_like(z_s)
                mask_blade = (z_s < 0.5*escala) & (z_s > -0.5*escala)
                torsion[mask_blade] = np.linspace(0, np.pi/2, np.sum(mask_blade))
                torsion[z_s <= -0.5*escala] = np.pi/2 + (0.5*escala - z_s[z_s <= -0.5*escala]) # Girando abajo
                
                x_s = r_stream * np.cos(angle_stream + torsion)
                y_s = r_stream * np.sin(angle_stream + torsion)
                
                ax.scatter(x_s, y_s, z_s, c='aqua', marker='o', s=35, alpha=0.8)
        
        # --- ETIQUETAS ---
        bbox_props = dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8)
        ax.text(0, 0, 1.2*escala, "Cubo (Hub)", color='black', fontsize=11, bbox=bbox_props)
        ax.text(2.0*escala, 0, 0, "Álabe Móvil", color='red', fontsize=11, bbox=bbox_props)
        ax.text(2.7*escala, 0, 1.0*escala, "Anillo de Descarga", color='gray', fontsize=10, bbox=bbox_props)
        
        ax.set_box_aspect([1, 1, 1])
        ax.set_axis_off()
        ax.set_facecolor('white')
        
    @staticmethod
    def crear_presa_gravedad(ax, altura=50, ancho=100, animar_flujo=False):
        """Crea visualización 3D de presa de gravedad (Versión Limpia) con etiquetas y animación"""
        ax.clear()
        ax.set_title('Presa de Gravedad - Vista 3D', fontsize=14, fontweight='bold', pad=20)
        
        # Perfil de la presa (trapezoidal)
        ancho_corona = 5
        ancho_base = altura * 0.7
        
        # Crear malla 3D de la presa
        y = np.linspace(0, altura, 30)
        z = np.linspace(0, ancho, 30)
        Y, Z = np.meshgrid(y, z)
        
        # Cara aguas arriba (vertical)
        X_arriba = np.zeros_like(Y)
        ax.plot_surface(X_arriba, Y, Z, alpha=0.9, color='#708090', shade=True)
        
        # Cara aguas abajo (inclinada)
        X_abajo = ancho_base - (ancho_base - ancho_corona) * (Y / altura)
        ax.plot_surface(X_abajo, Y, Z, alpha=0.9, color='#A9A9A9', shade=True)
        
        # Corona
        x_corona = np.linspace(0, ancho_corona, 20)
        z_corona = np.linspace(0, ancho, 20)
        X_corona, Z_corona = np.meshgrid(x_corona, z_corona)
        Y_corona = np.full_like(X_corona, altura)
        ax.plot_surface(X_corona, Y_corona, Z_corona, alpha=1.0, color='#D3D3D3')
        
        # Agua
        nivel_agua = altura * 0.85
        x_agua = np.linspace(-20, 0, 20)
        z_agua = np.linspace(0, ancho, 20)
        X_agua, Z_agua = np.meshgrid(x_agua, z_agua)
        Y_agua = np.full_like(X_agua, nivel_agua)
        ax.plot_surface(X_agua, Y_agua, Z_agua, alpha=0.6, color='#00BFFF')
        
        # --- ETIQUETAS ---
        ax.text(ancho_corona/2, altura + 2, ancho/2, "Coronación", color='black', fontsize=10, fontweight='bold')
        ax.text(ancho_base/2, altura/2, ancho, "Paramento Aguas Abajo", color='black', fontsize=10)
        ax.text(-10, nivel_agua, ancho/2, "Embalse", color='blue', fontsize=10, fontweight='bold')

        # --- SIMULACIÓN DE AGUA (Aliviadero y Embalse) ---
        if animar_flujo:
            # 1. Agua cayendo por el paramento (Aliviadero simulado)
            num_drops = 80
            t_drop = np.random.rand(num_drops)
            
            # Posición en el paramento inclinado
            # Y va de altura a 0
            y_d = altura * (1 - t_drop)
            # X sigue la pendiente: de ancho_corona a ancho_base
            x_d = ancho_base - (ancho_base - ancho_corona) * (y_d / altura)
            # Z aleatorio en el ancho central (simulando compuertas abiertas)
            z_d = np.random.uniform(ancho*0.3, ancho*0.7, num_drops)
            
            # Ajuste ligero para que flote sobre la superficie
            x_d += 1.0 
            
            ax.scatter(x_d, y_d, z_d, c='cyan', marker='o', s=35, alpha=0.85)
            
            # Espuma en la base
            mask_base = y_d < 5
            if np.any(mask_base):
                x_b = x_d[mask_base] + np.random.uniform(0, 5, np.sum(mask_base))
                y_b = np.random.uniform(0, 3, np.sum(mask_base))
                z_b = z_d[mask_base] + np.random.uniform(-2, 2, np.sum(mask_base))
                ax.scatter(x_b, y_b, z_b, c='white', marker='.', s=20, alpha=0.9)
                
            # 2. Ondas en el embalse
            num_ripples = 80
            x_r = np.random.uniform(-18, -1, num_ripples)
            z_r = np.random.uniform(0, ancho, num_ripples)
            y_r = np.full_like(x_r, nivel_agua) + np.random.uniform(0, 0.5, num_ripples)
            
            ax.scatter(x_r, y_r, z_r, c='deepskyblue', marker='_', s=60, alpha=0.8)
        
        # Configuración
        ax.set_xlabel('X (m)')
        ax.set_ylabel('Altura (m)')
        ax.set_zlabel('Ancho (m)')
        ax.set_box_aspect([1, 1, 0.8])
        ax.view_init(elev=25, azim=135)
        ax.grid(True, alpha=0.3)
        ax.set_facecolor('white')

    @staticmethod
    def crear_sistema_integral(ax, tipo_turbina, escala=1.0, salto=50, angulo_giro=0, animar_flujo=False):
        """Crea una vista integral del sistema: Presa + Tubería + Turbina con Animación"""
        ax.clear()
        ax.set_title(f'Sistema Integral - {tipo_turbina}', fontsize=14, fontweight='bold', pad=20)
        
        # Coordenadas relativas
        # Turbina en el origen (0,0,0)
        # Presa atrás y arriba
        
        distancia_presa = 15 * escala
        altura_visual = 10 * escala # Altura visual escalada (no real para que quepa)
        
        # --- 1. DIBUJAR TURBINA EN PRIMER PLANO ---
        if tipo_turbina == 'Pelton':
            # Rueda vertical
            radio = 1.0 * escala
            # Rueda vertical
            radio = 1.0 * escala
            theta = np.linspace(0, 2*np.pi, 20) + angulo_giro # Rotación
            r = np.linspace(0, radio, 5)
            T, R = np.meshgrid(theta, r)
            Y = R * np.cos(T)
            Z = R * np.sin(T)
            X = np.zeros_like(Y)
            ax.plot_surface(X, Y, Z, color='#DAA520', alpha=1.0) # Oro
            
            # Carcasa
            ax.plot_wireframe(X-0.5*escala, Y*1.2, Z*1.2, color='gray', alpha=0.3)
            
            # Inyector llegando desde atrás
            ax.plot([-5*escala, 0], [-radio, -radio], [-radio, -radio], color='cyan', linewidth=3)
            
        elif tipo_turbina == 'Francis':
            # Voluta horizontal
            theta = np.linspace(0, 2*np.pi, 30)
            r = np.linspace(0.5*escala, 1.5*escala, 10)
            T, R = np.meshgrid(theta, r)
            X = R * np.cos(T)
            Y = R * np.sin(T)
            Z = np.zeros_like(X)
            ax.plot_surface(X, Y, Z, color='#4169E1', alpha=0.6)
            
            # Tubo aspiración hacia abajo
            z_dt = np.linspace(0, -3*escala, 10)
            Z_dt, T_dt = np.meshgrid(z_dt, theta)
            R_dt = 0.8 * escala
            X_dt = R_dt * np.cos(T_dt)
            Y_dt = R_dt * np.sin(T_dt)
            ax.plot_surface(X_dt, Y_dt, Z_dt, color='gray', alpha=0.4)
            
        elif tipo_turbina == 'Kaplan':
            # Hélice vertical (flujo axial)
            theta = np.linspace(0, 2*np.pi, 30)
            r = np.linspace(0, 1.2*escala, 10)
            T, R = np.meshgrid(theta, r)
            X = R * np.cos(T)
            Y = R * np.sin(T)
            Z = np.zeros_like(X)
            ax.plot_surface(X, Y, Z, color='#32CD32', alpha=0.8)
            
            # Tubo vertical
            z_t = np.linspace(-2*escala, 2*escala, 10)
            Z_t, T_t = np.meshgrid(z_t, theta)
            R_t = 1.3 * escala
            X_t = R_t * np.cos(T_t)
            Y_t = R_t * np.sin(T_t)
            ax.plot_surface(X_t, Y_t, Z_t, color='gray', alpha=0.2)

        # --- 2. TUBERÍA DE PRESIÓN (Penstock) ---
        # Conecta la presa (arriba/atrás) con la turbina (abajo/frente)
        
        # Puntos de la tubería
        x_start = -distancia_presa # En la presa
        z_start = altura_visual    # Arriba
        y_start = 0
        
        x_end = -2 * escala        # Cerca de la turbina
        z_end = 0                  # Nivel turbina
        y_end = 0
        
        # Dibujar tubo
        t = np.linspace(0, 1, 20)
        theta = np.linspace(0, 2*np.pi, 10)
        T_grid, Theta_grid = np.meshgrid(t, theta)
        
        # Trayectoria lineal
        X_path = x_start + (x_end - x_start) * T_grid
        Z_path = z_start + (z_end - z_start) * T_grid
        Y_path = np.zeros_like(X_path)
        
        # Añadir grosor
        radio_tubo = 0.5 * escala
        X_tubo = X_path
        Y_tubo = Y_path + radio_tubo * np.cos(Theta_grid)
        Z_tubo = Z_path + radio_tubo * np.sin(Theta_grid)
        
        ax.plot_surface(X_tubo, Y_tubo, Z_tubo, color='#8B4513', alpha=0.8) # SaddleBrown
        
        # --- 3. PRESA AL FONDO ---
        # Dibujar una pared de presa en x = -distancia_presa
        
        ancho_presa = 20 * escala
        alto_presa = altura_visual + 2*escala
        z_agua = altura_visual # Nivel del agua tras la presa
        
        y_p = np.linspace(-ancho_presa/2, ancho_presa/2, 20)
        z_p = np.linspace(0, alto_presa, 20)
        Y_p, Z_p = np.meshgrid(y_p, z_p)
        X_p = np.full_like(Y_p, -distancia_presa)
        
        # Cara presa
        ax.plot_surface(X_p, Y_p, Z_p, color='gray', alpha=0.8, shade=True)
        
        # Agua tras la presa (superficie estática)
        y_a = np.linspace(-ancho_presa/2, ancho_presa/2, 20)
        x_a = np.linspace(-distancia_presa - 5*escala, -distancia_presa, 10)
        X_a, Y_a = np.meshgrid(x_a, y_a)
        Z_a = np.full_like(X_a, z_agua)
        
        ax.plot_surface(X_a, Y_a, Z_a, color='cyan', alpha=0.6)
        
        # --- 4. ANIMACIÓN INTEGRAL (Flujo de Agua) ---
        if animar_flujo:
            # A. Ondas en el embalse
            x_r = np.random.uniform(x_start-5*escala, x_start+2*escala, 40)
            y_r = np.random.uniform(-ancho_presa/2, ancho_presa/2, 40)
            z_r = np.full_like(x_r, z_agua) + np.random.uniform(0, 0.2*escala, 40)
            ax.scatter(x_r, y_r, z_r, c='dodgerblue', marker='_', s=20, alpha=0.6)

            # B. Flujo bajando por la tubería (Penstock)
            num_flow = 60
            t_flow = np.linspace(0, 1, num_flow)
            
            # Movimiento cíclico
            offset = (angulo_giro * 2) % 1.0 # Usar angulo como tiempo
            t_anim = (t_flow + offset) % 1.0
            
            # Posiciones interpoladas
            x_f = x_start + (x_end - x_start) * t_anim
            z_f = z_start + (z_end - z_start) * t_anim
            y_f = np.zeros_like(x_f)
            
            ax.scatter(x_f, y_f, z_f, c='cyan', marker='>', s=15, alpha=0.8)
            
            # C. Salida / Desfogue (Tailrace) según tipo
            if tipo_turbina == 'Pelton':
                # Salida inferior
                z_out = np.random.uniform(-1.0, 0, 30) * escala
                x_out = np.random.uniform(-0.5, 0.5, 30) * escala
                y_out = np.random.uniform(-0.5, 0.5, 30) * escala
                ax.scatter(x_out, y_out, z_out, c='white', marker='.', s=10, alpha=0.7)
            else:
                # Salida por tubo de aspiración (hacia canal de salida)
                y_out_ch = np.linspace(0, 5*escala, 30)
                x_out_ch = np.random.uniform(-0.5, 0.5, 30) * escala
                z_out_ch = np.full_like(y_out_ch, -2.0*escala)
                
                # Animación flujo salida
                phase_out = (t_flow * 5 + angulo_giro) % (2*np.pi)
                x_out_ch += 0.2 * np.sin(phase_out[:30])
                
                ax.scatter(x_out_ch, y_out_ch, z_out_ch, c='cyan', marker='o', s=15, alpha=0.5)

        # --- 5. ENTORNO Y TERRENO ---
        # Terreno inclinado bajo la tubería
        x_terr = np.linspace(-distancia_presa, 2*escala, 10)
        y_terr = np.linspace(-10*escala, 10*escala, 10)
        X_terr, Y_terr = np.meshgrid(x_terr, y_terr)
        
        # Pendiente suave que sigue la tubería pero más abajo
        Z_terr = (z_start - 2*escala) + ((z_end - 4*escala - (z_start - 2*escala)) / (x_end - x_start)) * (X_terr - x_start)
        
        # Aplanar cerca de casa de máquinas
        Z_terr[X_terr > -5*escala] = -3*escala
        
        ax.plot_surface(X_terr, Y_terr, Z_terr, color='#2ecc71', alpha=0.2) # Verde pasto
        
        # --- 4. CASA DE MÁQUINAS (Esquemática) ---
        # Caja transparente alrededor de la turbina
        # Definir vértices de un cubo
        r = 3 * escala
        # Piso
        xx, yy = np.meshgrid([-r, r], [-r, r])
        ax.plot_surface(xx, yy, np.full_like(xx, -2*escala), color='#D3D3D3', alpha=0.5)
        
        # Configuración
        ax.set_xlabel('Distancia (m)')
        ax.set_zlabel('Altura (m)')
        ax.set_yticks([]) # Ocultar eje Y para limpieza
        
        ax.set_box_aspect([2, 1, 1]) # Alargado en X
        ax.view_init(elev=20, azim=-60) # Vista lateral
        ax.set_facecolor('white')
        
        # Etiquetas
        bbox_props = dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8)
        ax.text(0, 0, 3*escala, "Casa de\nMáquinas", color='black', ha='center', bbox=bbox_props)
        ax.text(-distancia_presa, 0, alto_presa+1, "Presa", color='black', ha='center', bbox=bbox_props)
        ax.text(-distancia_presa/2, 0, altura_visual/2 + 2, "Tubería Forzada", color='brown', ha='center', bbox=bbox_props)
        
        info = f"Sistema Integral\nSalto Neto: {salto} m\n(Escala Visual Ajustada)"
        ax.text2D(0.05, 0.95, info, transform=ax.transAxes, 
                 bbox=dict(boxstyle='round', facecolor='#f0f0f0', alpha=0.9))


class VentanaVisualizador3D:
    """Ventana para visualizar turbinas y presas en 3D"""
    
    def __init__(self, parent=None, tipo=None, salto=50, caudal=10):
        self.selector = TurbinaSelector()
        self.tipo_inicial = tipo
        self.salto = salto
        self.caudal = caudal
        self.animando = False
        self.angulo_giro = 0.0
        self.timer_animacion = None
        
        self.ventana = tk.Toplevel(parent) if parent else tk.Tk()
        self.ventana.title("Visualizador 3D - Turbinas y Presas")
        self.ventana.geometry("1200x800")
        
        self.setup_ui()
        
        # Protocolo de cierre
        self.ventana.protocol("WM_DELETE_WINDOW", self.on_close)
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame superior - Controles
        control_frame = ttk.Frame(self.ventana, padding=10)
        control_frame.pack(side='top', fill='x')
        
        ttk.Label(control_frame, text="Seleccionar Visualización:", 
                 font=('Arial', 11, 'bold')).pack(side='left', padx=5)
        
        # Botones de selección
        ttk.Button(control_frame, text="🔧 Turbina Pelton", 
                  command=self.mostrar_pelton).pack(side='left', padx=5)
        
        ttk.Button(control_frame, text="⚙️ Turbina Francis", 
                  command=self.mostrar_francis).pack(side='left', padx=5)
        
        ttk.Button(control_frame, text="🌀 Turbina Kaplan", 
                  command=self.mostrar_kaplan).pack(side='left', padx=5)
        
        ttk.Button(control_frame, text="🏗️ Presa de Gravedad", 
                  command=self.mostrar_presa).pack(side='left', padx=5)
        
        ttk.Separator(control_frame, orient='vertical').pack(side='left', fill='y', padx=5)

        ttk.Button(control_frame, text="🏞️ Sistema Completo", 
                  command=self.mostrar_sistema_integral).pack(side='left', padx=5)
        
        ttk.Separator(control_frame, orient='vertical').pack(side='left', fill='y', padx=10)
        
        self.btn_animar = ttk.Button(control_frame, text="▶ Simular Funcionamiento", command=self.toggle_animacion)
        self.btn_animar.pack(side='left', padx=5)
        
        ttk.Button(control_frame, text="💾 Guardar Imagen", 
                  command=self.guardar_imagen, 
                  style='Success.TButton').pack(side='left', padx=5)
        
        ttk.Button(control_frame, text="🔄 Rotar", 
                  command=self.rotar_vista).pack(side='left', padx=5)
        
        # Frame para la figura
        self.fig = Figure(figsize=(12, 8), dpi=100)
        self.ax = self.fig.add_subplot(111, projection='3d')
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.ventana)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        
        # Mostrar visualización inicial
        self.tipo_actual = 'pelton'
        self.angulo_rotacion = 45
        
        if self.tipo_inicial:
            if self.tipo_inicial == 'Pelton':
                self.mostrar_pelton()
            elif self.tipo_inicial == 'Francis':
                self.mostrar_francis()
            elif self.tipo_inicial == 'Kaplan':
                self.mostrar_kaplan()
            else:
                self.mostrar_pelton()
        else:
            self.mostrar_pelton()

    def calcular_escala(self, tipo_turbina):
        """Calcula escala basada en dimensiones reales"""
        if self.salto and self.caudal:
            try:
                dims = self.selector.calcular_dimensiones_rodete(
                    tipo_turbina, self.salto, self.caudal
                )
                if 'diametro_rodete' in dims:
                    # Escala base: 1.0 = 1 metro de diámetro
                    return max(0.5, dims['diametro_rodete'])
            except:
                pass
        return 1.0

    def mostrar_pelton(self):
        self.tipo_actual = 'pelton'
        escala = self.calcular_escala('Pelton')
        Visualizador3D.crear_turbina_pelton_3d(self.ax, escala, angulo_giro=self.angulo_giro, animar_flujo=self.animando)
        self.canvas.draw()
        
    def mostrar_francis(self):
        self.tipo_actual = 'francis'
        escala = self.calcular_escala('Francis')
        Visualizador3D.crear_turbina_francis_3d(self.ax, escala, angulo_giro=self.angulo_giro, animar_flujo=self.animando)
        self.canvas.draw()
        
    def mostrar_kaplan(self):
        self.tipo_actual = 'kaplan'
        escala = self.calcular_escala('Kaplan')
        Visualizador3D.crear_turbina_kaplan_3d(self.ax, escala, angulo_giro=self.angulo_giro, animar_flujo=self.animando)
        self.canvas.draw()
        
    def mostrar_presa(self):
        self.tipo_actual = 'presa'
        Visualizador3D.crear_presa_gravedad(self.ax, self.salto, animar_flujo=self.animando)
        self.canvas.draw()
        
    def mostrar_sistema_integral(self):
        self.tipo_actual = 'sistema'
        # Determinar tipo de turbina: usar la inicial si existe, sino lógica simple
        if self.tipo_inicial:
            tipo = self.tipo_inicial
        else:
            tipo = 'Francis'
            if self.salto > 300: tipo = 'Pelton'
            elif self.salto < 50: tipo = 'Kaplan'
        
        Visualizador3D.crear_sistema_integral(self.ax, tipo, 1.0, self.salto, 
                                            angulo_giro=self.angulo_giro, 
                                            animar_flujo=self.animando)
        self.canvas.draw()
        
    def rotar_vista(self):
        self.angulo_rotacion += 45
        self.ax.view_init(elev=30, azim=self.angulo_rotacion)
        self.canvas.draw()
        
    def guardar_imagen(self):
        from tkinter import filedialog
        filename = filedialog.asksaveasfilename(defaultextension=".png")
        if filename:
            self.fig.savefig(filename)
            
    def toggle_animacion(self):
        if self.animando:
            self.animando = False
            self.btn_animar.config(text="▶ Simular Funcionamiento")
            if self.timer_animacion:
                self.ventana.after_cancel(self.timer_animacion)
                self.timer_animacion = None
        else:
            self.animando = True
            self.btn_animar.config(text="⏹ Detener")
            self.animar_simulacion()
            
    def animar_simulacion(self):
        if self.animando:
            # Incrementar ángulo de giro
            self.angulo_giro += 0.2  # Radianes por frame
            if self.angulo_giro > 2*np.pi:
                self.angulo_giro -= 2*np.pi
            
            # Redibujar según el tipo actual
            if self.tipo_actual == 'pelton':
                self.mostrar_pelton()
            elif self.tipo_actual == 'francis':
                self.mostrar_francis()
            elif self.tipo_actual == 'kaplan':
                self.mostrar_kaplan()
            elif self.tipo_actual == 'presa':
                self.mostrar_presa()
            elif self.tipo_actual == 'sistema':
                 self.mostrar_sistema_integral()
            
            # Programar siguiente frame (50ms = 20 FPS aproximadamente)
            self.timer_animacion = self.ventana.after(50, self.animar_simulacion)
            
    def on_close(self):
        self.animando = False
        self.ventana.destroy()

def abrir_visualizador_3d(parent, tipo=None, salto=50, caudal=10):
    app = VentanaVisualizador3D(parent, tipo, salto, caudal)
    return app
