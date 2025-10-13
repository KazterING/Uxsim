#!/usr/bin/env python3
"""
🗺️ EDITOR INTERACTIVO DE NODOS OSM
Visualiza los nodos en tiempo real y permite eliminarlos clickeando
"""

import json
import folium
import streamlit as st
import pandas as pd
from streamlit_folium import st_folium
import os

def cargar_datos_osm(archivo):
    """Cargar datos OSM desde JSON"""
    with open(archivo, 'r', encoding='utf-8') as f:
        return json.load(f)

def extraer_nodos_importantes(data_osm, max_nodos=1000):
    """Extraer solo nodos importantes para visualización"""
    elements = data_osm['elements']
    nodos = [e for e in elements if e.get('type') == 'node']
    ways = [e for e in elements if e.get('type') == 'way']
    
    # Solo ways de vehículos
    ways_vehiculos = []
    for way in ways:
        tags = way.get('tags', {})
        if 'highway' in tags and tags['highway'] in [
            'motorway', 'trunk', 'primary', 'secondary', 
            'tertiary', 'residential', 'service', 'unclassified'
        ]:
            ways_vehiculos.append(way)
    
    # Nodos usados por ways importantes
    nodos_usados = set()
    for way in ways_vehiculos:
        if 'nodes' in way:
            nodos_usados.update(way['nodes'])
    
    # Filtrar nodos
    nodos_dict = {n['id']: n for n in nodos}
    nodos_importantes = []
    
    for node_id in list(nodos_usados)[:max_nodos]:  # Limitar cantidad
        if node_id in nodos_dict:
            nodo = nodos_dict[node_id]
            # Contar ways que usan este nodo
            ways_count = sum(1 for way in ways_vehiculos 
                           if 'nodes' in way and node_id in way['nodes'])
            
            nodos_importantes.append({
                'id': node_id,
                'lat': nodo.get('lat'),
                'lon': nodo.get('lon'),
                'tags': nodo.get('tags', {}),
                'ways_count': ways_count,
                'tipo': 'intersección' if ways_count > 2 else 'terminal'
            })
    
    return nodos_importantes, ways_vehiculos

def crear_mapa_interactivo(nodos, centro_lat=-33.03, centro_lon=-71.53):
    """Crear mapa interactivo con nodos"""
    mapa = folium.Map(
        location=[centro_lat, centro_lon],
        zoom_start=14,
        tiles='OpenStreetMap'
    )
    
    # Agregar nodos con colores según importancia
    for nodo in nodos:
        color = 'red' if nodo['ways_count'] > 2 else 'blue'
        popup_text = f"ID: {nodo['id']}<br>Ways: {nodo['ways_count']}<br>Tipo: {nodo['tipo']}"
        
        folium.CircleMarker(
            location=[nodo['lat'], nodo['lon']],
            radius=5,
            popup=popup_text,
            color=color,
            fillColor=color,
            fillOpacity=0.7
        ).add_to(mapa)
    
    return mapa

def main():
    st.set_page_config(page_title="Editor Nodos OSM", layout="wide")
    
    st.title("🗺️ Editor Interactivo de Nodos OSM")
    st.write("Visualiza y elimina nodos en tiempo real")
    
    # Archivo de datos
    archivo_json = "mapas_san_fernando/san_fernando_2km_original.json"
    
    if not os.path.exists(archivo_json):
        st.error(f"❌ Archivo no encontrado: {archivo_json}")
        return
    
    # Cargar datos
    if 'data_osm' not in st.session_state:
        with st.spinner("Cargando datos OSM..."):
            st.session_state.data_osm = cargar_datos_osm(archivo_json)
            st.session_state.nodos_eliminados = set()
    
    # Sidebar con controles
    st.sidebar.header("🔧 Controles")
    max_nodos = st.sidebar.slider("Máximo nodos a mostrar", 100, 2000, 1000)
    
    # Extraer nodos
    nodos, ways = extraer_nodos_importantes(st.session_state.data_osm, max_nodos)
    
    # Filtrar nodos no eliminados
    nodos_activos = [n for n in nodos if n['id'] not in st.session_state.nodos_eliminados]
    
    # Mostrar estadísticas
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Nodos totales", len(nodos))
    with col2:
        st.metric("Nodos activos", len(nodos_activos))
    with col3:
        st.metric("Nodos eliminados", len(st.session_state.nodos_eliminados))
    
    # Crear y mostrar mapa
    mapa = crear_mapa_interactivo(nodos_activos)
    
    # Mapa interactivo
    map_data = st_folium(mapa, width=1200, height=600)
    
    # Panel de eliminación
    if map_data['last_object_clicked']:
        clicked_popup = map_data['last_object_clicked'].get('popup')
        if clicked_popup:
            # Extraer ID del popup
            import re
            match = re.search(r'ID: (\d+)', clicked_popup)
            if match:
                node_id = int(match.group(1))
                
                st.sidebar.write(f"**Nodo seleccionado:** {node_id}")
                
                if st.sidebar.button("❌ Eliminar nodo"):
                    st.session_state.nodos_eliminados.add(node_id)
                    st.rerun()
                
                if st.sidebar.button("✅ Mantener nodo"):
                    st.sidebar.success("Nodo mantenido")
    
    # Botón para guardar
    if st.sidebar.button("💾 Guardar versión limpia"):
        # Crear nueva estructura sin nodos eliminados
        nueva_data = st.session_state.data_osm.copy()
        elementos_filtrados = []
        
        for elemento in nueva_data['elements']:
            if elemento.get('type') == 'node':
                if elemento['id'] not in st.session_state.nodos_eliminados:
                    elementos_filtrados.append(elemento)
            else:
                elementos_filtrados.append(elemento)
        
        nueva_data['elements'] = elementos_filtrados
        
        # Guardar archivo limpio
        archivo_limpio = "mapas_san_fernando/san_fernando_2km_limpio.json"
        with open(archivo_limpio, 'w', encoding='utf-8') as f:
            json.dump(nueva_data, f, indent=2)
        
        st.success(f"✅ Archivo guardado: {archivo_limpio}")
        st.write(f"Nodos eliminados: {len(st.session_state.nodos_eliminados)}")

if __name__ == "__main__":
    main()