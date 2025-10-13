# 🎯 SIMULACIÓN COMPACTA - SAN FERNANDO CENTRO
# Script completo optimizado para terminal

import sys
import os
import warnings
warnings.filterwarnings('ignore')

print("🇨🇱 SIMULACIÓN COMPACTA - SAN FERNANDO CENTRO")
print("="*60)

# === PASO 1: IMPORTAR LIBRERÍAS ===
try:
    sys.path.append('.')
    import uxsim
    print(f"✅ UXsim v{uxsim.__version__} importado")
    from uxsim import *
    
    import osmnx as ox
    import geopandas as gpd
    import networkx as nx
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import matplotlib
    import random
    from datetime import datetime
    
    matplotlib.use('Agg')
    plt.ioff()
    print("✅ Todas las librerías importadas")
    
except Exception as e:
    print(f"❌ Error importando: {e}")
    sys.exit(1)

# === PASO 2: DESCARGAR RED COMPACTA ===
print("\n🗺️ DESCARGANDO RED COMPACTA...")
try:
    ox.settings.use_cache = True
    center_point = "San Fernando, Región del Libertador General Bernardo O'Higgins, Chile"
    
    G_compact = ox.graph_from_point(
        ox.geocode(center_point),
        dist=1000,  # 1km radio
        network_type='drive',
        simplify=True
    )
    
    compact_nodes = len(G_compact.nodes())
    compact_edges = len(G_compact.edges())
    
    print(f"✅ Red compacta: {compact_nodes} nodos, {compact_edges} enlaces")
    print(f"🎬 Animación viable: {'SÍ' if compact_edges < 2000 else 'NO'}")
    
    G_compact_projected = ox.project_graph(G_compact)
    
except Exception as e:
    print(f"❌ Error descargando: {e}")
    sys.exit(1)

# === PASO 3: CONVERTIR A UXSIM ===
print("\n🔄 CONVIRTIENDO A UXSIM...")
try:
    W_compact = World(
        name="San Fernando Centro - Compact",
        deltan=5,
        tmax=600,
        print_mode=1,
        save_mode=1,
        show_mode=0
    )
    
    # Convertir nodos
    compact_node_mapping = {}
    for i, (osm_id, data) in enumerate(G_compact_projected.nodes(data=True)):
        node_name = f"center_node_{i}"
        W_compact.addNode(node_name, data['x'], data['y'])
        compact_node_mapping[osm_id] = node_name
    
    # Convertir enlaces
    for i, (u, v, data) in enumerate(G_compact_projected.edges(data=True)):
        link_name = f"center_link_{i}"
        start_node = compact_node_mapping[u]
        end_node = compact_node_mapping[v]
        
        length = data.get('length', 100)
        highway_type = data.get('highway', 'residential')
        
        if highway_type in ['motorway', 'trunk']:
            free_flow_speed = 25
        elif highway_type in ['primary', 'secondary']:
            free_flow_speed = 20
        elif highway_type in ['tertiary', 'residential']:
            free_flow_speed = 15
        else:
            free_flow_speed = 10
        
        lanes = data.get('lanes', 1)
        if isinstance(lanes, (list, str)):
            lanes = 1
        
        W_compact.addLink(
            link_name, start_node, end_node,
            length=length,
            free_flow_speed=free_flow_speed,
            capacity_in=lanes * 0.5,
            number_of_lanes=lanes
        )
    
    print(f"✅ Conversión completa: {len(W_compact.NODES)} nodos, {len(W_compact.LINKS)} enlaces")
    
except Exception as e:
    print(f"❌ Error convirtiendo: {e}")
    sys.exit(1)

# === PASO 4: GENERAR DEMANDA ===
print("\n🚗 GENERANDO DEMANDA...")
try:
    random.seed(123)
    np.random.seed(123)
    
    # Centros de actividad
    node_degrees = [(node.name, len([l for l in W_compact.LINKS if l.start_node == node or l.end_node == node])) 
                   for node in W_compact.NODES]
    node_degrees.sort(key=lambda x: x[1], reverse=True)
    
    num_centers = min(20, len(node_degrees) // 5)
    activity_centers = [node[0] for node in node_degrees[:num_centers]]
    
    # Generar demanda
    total_demand = 0
    for i in range(len(activity_centers)):
        for j in range(len(activity_centers)):
            if i != j:
                origin = activity_centers[i]
                destination = activity_centers[j]
                
                base_demand = np.random.exponential(0.4)
                if i < 5 and j < 5:
                    demand_rate = base_demand * 2.0
                elif i < 10 or j < 10:
                    demand_rate = base_demand * 1.5
                else:
                    demand_rate = base_demand
                
                demand_rate = min(demand_rate, 1.0)
                
                if demand_rate > 0.1:
                    W_compact.adddemand(origin, destination, 0, 300, demand_rate)
                    total_demand += demand_rate * 300
    
    print(f"✅ Demanda generada: {total_demand:.0f} vehículos estimados")
    
except Exception as e:
    print(f"❌ Error generando demanda: {e}")
    sys.exit(1)

# === PASO 5: EJECUTAR SIMULACIÓN ===
print("\n⚡ EJECUTANDO SIMULACIÓN...")
try:
    start_time = datetime.now()
    W_compact.exec_simulation()
    end_time = datetime.now()
    
    duration = (end_time - start_time).total_seconds()
    total_vehicles = len(W_compact.VEHICLES)
    
    print(f"✅ Simulación completada en {duration:.1f} segundos")
    print(f"🚗 Vehículos procesados: {total_vehicles:,}")
    
    # Guardar resultados
    df_compact = W_compact.analyzer.link_to_pandas()
    df_compact.to_csv("san_fernando_centro_resultados.csv", index=False)
    print(f"💾 Resultados guardados: san_fernando_centro_resultados.csv")
    
except Exception as e:
    print(f"❌ Error en simulación: {e}")
    sys.exit(1)

# === PASO 6: PREPARAR ANIMACIÓN ===
print("\n🎬 PREPARANDO ANIMACIÓN...")
try:
    # Parámetros optimizados de Chicago
    animation_params = {
        'animation_speed_inverse': 15,
        'sample_ratio': 0.2,  # 20% de vehículos visibles
        'interval': 5,
        'trace_length': 10,
        'figsize': 6,
        'antialiasing': False
    }
    
    print("🎛️ Parámetros configurados:")
    for param, value in animation_params.items():
        print(f"   {param}: {value}")
    
    # Crear animación
    W_compact.analyzer.network_fancy(**animation_params)
    
    # Verificar archivo
    animation_files = [
        'animation.gif', 
        f'out{W_compact.name}/anim_network_fancy.gif',
        'outSan Fernando Centro - Compact/anim_network_fancy.gif'
    ]
    
    animation_created = False
    for filename in animation_files:
        if os.path.exists(filename):
            file_size = os.path.getsize(filename) / 1024  # KB
            print(f"🎉 ¡ANIMACIÓN CREADA!")
            print(f"   📁 Archivo: {filename}")
            print(f"   📊 Tamaño: {file_size:.0f} KB")
            animation_created = True
            break
    
    if not animation_created:
        print("⚠️ Animación no detectada, pero datos guardados correctamente")
    
except Exception as e:
    print(f"❌ Error creando animación: {e}")
    print("💡 Los datos CSV son más valiosos que las animaciones")

print("\n" + "="*60)
print("🎯 RESUMEN FINAL:")
print(f"✅ Red compacta: {len(W_compact.LINKS)} enlaces")
print(f"✅ Simulación: {total_vehicles:,} vehículos")
print(f"✅ Duración: {duration:.1f} segundos")
print(f"✅ Datos: san_fernando_centro_resultados.csv")
print("🏆 ¡SIMULACIÓN COMPACTA EXITOSA!")
print("="*60)