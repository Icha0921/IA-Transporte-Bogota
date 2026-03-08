import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

def generate_dashboard(issues):
    if not issues:
        print("[!] No hay datos para graficar.")
        return

    # Crear carpeta logs si no existe
    if not os.path.exists('logs'):
        os.makedirs('logs')

    # Preparar datos
    df = pd.DataFrame(list(issues.items()), columns=['Ubicación', 'Reportes'])
    df = df.sort_values(by='Reportes', ascending=False)

    # Estilo y Gráfica
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Reportes', y='Ubicación', data=df, palette='viridis', hue='Ubicación', legend=False)
    
    plt.title('Mapa de Calor de Demandas: Transporte Público Bogotá', fontsize=14)
    plt.tight_layout()
    
    # Guardar y mostrar
    plt.savefig('logs/dashboard_movilidad.png')
    print("[*] Dashboard guardado en 'logs/dashboard_movilidad.png'")
    plt.show()