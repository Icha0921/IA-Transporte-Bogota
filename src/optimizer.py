def propose_optimizations(issues, threshold=2):
    """
    Sugiere acciones basadas en el volumen de incidencias.
    """
    optimizations = []
    # Ordenar por importancia
    sorted_issues = sorted(issues.items(), key=lambda x: x[1], reverse=True)
    
    for location, count in sorted_issues:
        if count >= threshold:
            optimizations.append(f"ALERTA CRÍTICA en **{location}**: Se sugiere despacho inmediato de flota de refuerzo.")
        elif count == 1:
            optimizations.append(f"MONITOREO en **{location}**: Flujo bajo observación preventiva.")
            
    return optimizations if optimizations else ["No se requieren acciones inmediatas. Sistema estable."]