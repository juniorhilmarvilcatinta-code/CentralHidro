
import numpy as np

class GeotecniaCalculator:
    def __init__(self):
        # Valores estandar (Safety Factors)
        self.fs_deslizamiento = 1.5
        self.fs_volcamiento = 1.5
    
    def capacidad_portante_terzaghi(self, c, phi, gamma, B, Df, tipo_falla='general'):
        """
        Calcula la capacidad portante admisible del suelo usando Terzaghi.
        c: Cohesión (kN/m2)
        phi: Ángulo de fricción interna (grados)
        gamma: Peso específico del suelo (kN/m3)
        B: Ancho de la cimentación (m)
        Df: Profundidad de desplante (m)
        """
        # Factores de capacidad de carga (simplificados para ilustración)
        # En una implementación real se usarían tablas o fórmulas completas de phi
        rad_phi = np.radians(phi)
        Nq = (np.exp(np.pi * np.tan(rad_phi))) * (np.tan(np.radians(45) + rad_phi/2)**2)
        Nc = (Nq - 1) / np.tan(rad_phi) if phi > 0 else 5.7
        Ny = 2 * (Nq + 1) * np.tan(rad_phi)

        # Famosa ecuación de Terzaghi para zapata corrida
        q_ult = (c * Nc) + (gamma * Df * Nq) + (0.5 * gamma * B * Ny)
        
        # Capacidad admisible (FS = 3 habitual)
        q_adm = q_ult / 3.0
        return q_adm

class PresaDesign:
    def __init__(self):
        self.rho_agua = 1000 # kg/m3
        self.g = 9.81
        
    def estabilidad_gravedad(self, altura, ancho_base, peso_propio_kN, c_suelo, phi_suelo):
        """
        Análisis simplificado de estabilidad para presa de gravedad.
        Retorna dicconario con Factores de Seguridad.
        """
        # Fuerzas
        fuerza_empuje = 0.5 * self.rho_agua * self.g * (altura**2) / 1000 # kN por metro de ancho
        fuerza_peso = peso_propio_kN # kN
        
        # Momento volcante (alrededor del pie aguas abajo)
        m_volcante = fuerza_empuje * (altura / 3)
        
        # Momento resistente (asumiendo peso en el centroide simple para este ej.)
        # Para presas triangulares el centroide está a 2/3 desde el pie aguas arriba -> 1/3 desde pie aguas abajo
        brazo_peso = ancho_base * 0.6 # Aproximación
        m_resistente = fuerza_peso * brazo_peso
        
        fs_volcamiento = m_resistente / m_volcante if m_volcante > 0 else 999
        
        # Deslizamiento
        fuerza_resistente = (fuerza_peso * np.tan(np.radians(phi_suelo))) + (c_suelo * ancho_base)
        fs_deslizamiento = fuerza_resistente / fuerza_empuje if fuerza_empuje > 0 else 999
        
        return {
            'FS_Volcamiento': round(fs_volcamiento, 2),
            'FS_Deslizamiento': round(fs_deslizamiento, 2),
            'Estable': (fs_volcamiento > 1.5) and (fs_deslizamiento > 1.5)
        }

class TuberiaDesign:
    def __init__(self):
        pass
        
    def espesor_penstock(self, presion_max_mca, diametro_mm, material_sigma_adm_mpa):
        """
        Calcula espesor de tubería según Barlow.
        presion_max_mca: Presión máxima en metros columna de agua (Estática + Ariete)
        diametro_mm: Diámetro exterior en mm
        material_sigma_adm_mpa: Esfuerzo admisible del material en MPa
        """
        # Convertir MCA a MPa
        # 1 mca aprox 9.81 kPa = 0.00981 MPa
        presion_mpa = presion_max_mca * 0.00981
        
        # Fórmula de pared delgada (Barlow): t = (P * D) / (2 * S)
        # t = espesor, P = pres, D = diam, S = stress sigma
        espesor = (presion_mpa * diametro_mm) / (2 * material_sigma_adm_mpa)
        
        # Agregar margen de corrosión/seguridad (ej. 2mm)
        espesor_total = espesor + 2.0
        return round(espesor_total, 2)
