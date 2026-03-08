import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.scraper import collect_data
from src.analyzer import analyze_data
from src.optimizer import propose_optimizations
from src.visualizer import generate_dashboard

def main():
    print("====================================================")
    print("   SISTEMA DE GESTIÓN IA - MOVILIDAD BOGOTÁ (KPIs)  ")
    print("====================================================\n")
    
    # 1. FUENTE DE DATOS (20 Estaciones / Reportes)
    raw_data = [
        "Portal Norte está colapsado por la lluvia, no salen buses.",
        "Mucha demora en el Portal Américas, la fila llega hasta la calle.",
        "En Banderas hay problemas con el alimentador de Castilla.",
        "Portal Sur presenta retrasos por accidente en la Autopista Sur.",
        "La estación Calle 100 está peligrosamente llena en la plataforma B.",
        "Portal Dorado reporta normalidad, pero faltan servicios zonales.",
        "Caos en el Portal 80 por falla técnica en un bus articulado.",
        "El Portal 20 de Julio no tiene buses para el centro.",
        "Estación Universidades con mucha afluencia de estudiantes.",
        "Madelena reporta bloqueos intermitentes en la vía.",
        "Portal Tunal necesita más frecuencias para el TransMiCable.",
        "Héroes está intransitable por la cantidad de gente haciendo trasbordo.",
        "Calle 170 presenta gran congestión vehicular en la entrada.",
        "General Santander reporta retrasos en la ruta hacia el Sur.",
        "Toberín con retrasos de 15 minutos en servicios expresos.",
        "Avenida Caracas con Calle 26 presenta manifestaciones.",
        "Granja - Carrera 77 reporta saturación en horas pico.",
        "Venecia con alta demanda de pasajeros hacia el centro.",
        "Avenida Rojas presenta fallas en las puertas de la estación.",
        "Portal Norte sigue reportando falta de buses vacíos."
    ]

    print(f"[*] Procesando {len(raw_data)} reportes ciudadanos...")

    # 2. PROCESAMIENTO NLP
    incidencias = analyze_data(raw_data)
    total_incidencias = sum(incidencias.values())

    # 3. GENERACIÓN DE DASHBOARD VISUAL (Fase 1)
    print("[*] Generando visualizaciones y mapa de calor...")
    generate_dashboard(incidencias)

    # 4. REPORTE DE KPIs Y OPTIMIZACIÓN
    print("\n" + "="*55)
    print(f"{'UBICACIÓN CRÍTICA':<22} | {'REPORTES':<8} | {'KPI SATURACIÓN %'}")
    print("="*55)
    
    for loc, count in incidencias.items():
        # Cálculo del KPI porcentual
        kpi_pct = (count / total_incidencias) * 100
        print(f"{loc:<22} | {count:<8} | {kpi_pct:>14.2f}%")
    
    print("="*55)

    # 5. PROPUESTAS DE ACCIÓN
    propuestas = propose_optimizations(incidencias, threshold=2)
    print("\n[!] ACCIONES PRESCRIPTIVAS SUGERIDAS POR IA:")
    for p in propuestas:
        print(f"-> {p}")

    print("\n[*] El sistema está listo para ser desplegado en Web App (Fase 2).")

if __name__ == "__main__":
    main()