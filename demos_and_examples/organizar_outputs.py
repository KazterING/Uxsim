# 📁 SCRIPT PARA ORGANIZAR OUTPUTS DE SIMULACIONES DE SAN FERNANDO
print("📁 ORGANIZANDO OUTPUTS DE SIMULACIONES")
print("="*50)

import os
import shutil
from datetime import datetime
import glob

def create_organized_structure():
    """Crear estructura de carpetas organizada"""
    
    # Timestamps para organización
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Estructura para simulación completa
    base_completo = "resultados_san_fernando_completo"
    session_completo = f"{base_completo}/sesion_{timestamp}"
    
    # Estructura para simulación compacta
    base_compacto = "resultados_san_fernando_centro"  
    session_compacto = f"{base_compacto}/sesion_{timestamp}"
    
    # Carpetas para cada tipo de simulación
    folders_completo = {
        'datos': f"{session_completo}/datos",
        'visualizaciones': f"{session_completo}/visualizaciones",
        'animaciones': f"{session_completo}/animaciones", 
        'mapas': f"{session_completo}/mapas",
        'reportes': f"{session_completo}/reportes",
        'analisis': f"{session_completo}/analisis"
    }
    
    folders_compacto = {
        'datos': f"{session_compacto}/datos",
        'visualizaciones': f"{session_compacto}/visualizaciones",
        'animaciones': f"{session_compacto}/animaciones",
        'mapas': f"{session_compacto}/mapas", 
        'reportes': f"{session_compacto}/reportes",
        'analisis': f"{session_compacto}/analisis"
    }
    
    # Crear carpetas
    all_folders = {**folders_completo, **folders_compacto}
    for folder_name, folder_path in all_folders.items():
        os.makedirs(folder_path, exist_ok=True)
        
    print(f"✅ Estructura creada:")
    print(f"   🌐 Simulación completa: {base_completo}")
    print(f"   🎯 Simulación compacta: {base_compacto}")
    
    return folders_completo, folders_compacto

def move_existing_files(folders_completo, folders_compacto):
    """Mover archivos existentes a las carpetas organizadas"""
    
    # Mapeo de archivos a carpetas - SIMULACIÓN COMPLETA
    file_mappings_completo = {
        # Datos
        'san_fernando_resultados_detallados.csv': folders_completo['datos'],
        'san_fernando_vehiculos.csv': folders_completo['datos'],
        
        # Mapas
        'san_fernando_osm_network.graphml': folders_completo['mapas'],
        
        # Visualizaciones  
        'san_fernando_analisis_completo.png': folders_completo['visualizaciones'],
        'san_fernando_mapa_red.png': folders_completo['visualizaciones'],
        
        # Animaciones
        'outSan Fernando Traffic Simulation/anim_network_fancy.gif': folders_completo['animaciones']
    }
    
    # Mapeo de archivos - SIMULACIÓN COMPACTA
    file_mappings_compacto = {
        # Datos
        'san_fernando_centro_resultados.csv': folders_compacto['datos'],
        'san_fernando_centro_1km_resultados.csv': folders_compacto['datos'],
        
        # Mapas
        'san_fernando_centro_compact.graphml': folders_compacto['mapas'],
        'san_fernando_centro_1km.graphml': folders_compacto['mapas'],
        
        # Visualizaciones
        'san_fernando_centro_analisis.png': folders_compacto['visualizaciones'],
        
        # Animaciones
        'outSan Fernando Centro - Compact/anim_network_fancy.gif': folders_compacto['animaciones'],
        'outSan Fernando Centro 1km/anim_network_fancy.gif': folders_compacto['animaciones']
    }
    
    # Mover archivos
    moved_count = 0
    
    for file_pattern, dest_folder in {**file_mappings_completo, **file_mappings_compacto}.items():
        # Buscar archivos que coincidan con el patrón
        matching_files = glob.glob(file_pattern)
        
        if matching_files:
            for file_path in matching_files:
                if os.path.exists(file_path):
                    filename = os.path.basename(file_path)
                    dest_path = os.path.join(dest_folder, filename)
                    
                    try:
                        shutil.move(file_path, dest_path)
                        print(f"   📁 Movido: {filename} → {dest_folder}")
                        moved_count += 1
                    except Exception as e:
                        print(f"   ⚠️ Error moviendo {filename}: {e}")
        else:
            # Buscar sin wildcards
            if os.path.exists(file_pattern):
                filename = os.path.basename(file_pattern)
                dest_path = os.path.join(dest_folder, filename)
                
                try:
                    shutil.move(file_pattern, dest_path)
                    print(f"   📁 Movido: {filename} → {dest_folder}")
                    moved_count += 1
                except Exception as e:
                    print(f"   ⚠️ Error moviendo {filename}: {e}")
    
    print(f"\n✅ Archivos movidos: {moved_count}")
    return moved_count

def create_readme_files(folders_completo, folders_compacto):
    """Crear archivos README explicativos"""
    
    # README para simulación completa
    readme_completo = f"""# 🌐 Resultados Simulación Completa - San Fernando, Chile

## 📊 Descripción
Simulación completa de tráfico urbano de San Fernando con:
- **7,564 enlaces** viales (red completa)
- **226,975 vehículos** procesados
- **Cobertura**: Toda la ciudad (3km radio)

## 📁 Estructura de Carpetas

### 📊 /datos
- `san_fernando_resultados_detallados.csv` - Estadísticas detalladas por enlace (780 KB)
- `san_fernando_vehiculos.csv` - Datos de vehículos individuales

### 🗺️ /mapas  
- `san_fernando_osm_network.graphml` - Red vial completa de OpenStreetMap

### 📈 /visualizaciones
- `san_fernando_analisis_completo.png` - Gráficos de análisis estadístico
- `san_fernando_mapa_red.png` - Mapa de la red vial completa

### 🎬 /animaciones
- `anim_network_fancy.gif` - Animación panorámica (45 vehículos visibles)

### 📋 /reportes
- Reportes adicionales de la simulación

### 🔍 /analisis
- Análisis específicos y estudios derivados

## 🎯 Uso Recomendado
- **Planificación urbana** a escala metropolitana
- **Análisis de impacto** de proyectos viales
- **Estudios académicos** de tráfico urbano
- **Datos para investigación** en ingeniería de transporte
"""

    # README para simulación compacta
    readme_compacto = f"""# 🎯 Resultados Simulación Compacta - Centro San Fernando

## 📊 Descripción  
Simulación optimizada del centro urbano de San Fernando con:
- **~1,200 enlaces** viales (centro urbano)
- **~30,000 vehículos** procesados
- **Cobertura**: Centro comercial (1km radio)

## 📁 Estructura de Carpetas

### 📊 /datos
- `san_fernando_centro_1km_resultados.csv` - Estadísticas del centro urbano
- Datos adicionales de la simulación compacta

### 🗺️ /mapas
- `san_fernando_centro_1km.graphml` - Red del centro urbano

### 📈 /visualizaciones  
- `san_fernando_centro_analisis.png` - Análisis específico del centro

### 🎬 /animaciones
- `anim_network_fancy.gif` - Animación detallada (20-30% vehículos visibles)

### 📋 /reportes
- Reportes específicos del centro urbano

### 🔍 /analisis
- Análisis detallados del núcleo comercial

## 🎯 Uso Recomendado
- **Animaciones para presentaciones** (alta calidad visual)
- **Análisis del centro comercial** 
- **Desarrollo rápido** y pruebas
- **Demostraciones** de conceptos de tráfico
"""

    # Escribir archivos README
    with open(f"{folders_completo['..'].split('/')[0]}/README.md", 'w', encoding='utf-8') as f:
        f.write(readme_completo)
        
    with open(f"{folders_compacto['..'].split('/')[0]}/README.md", 'w', encoding='utf-8') as f:
        f.write(readme_compacto)
    
    print(f"📋 Archivos README creados")

if __name__ == "__main__":
    try:
        # Crear estructura
        folders_completo, folders_compacto = create_organized_structure()
        
        # Mover archivos existentes
        moved_count = move_existing_files(folders_completo, folders_compacto)
        
        # Crear archivos README
        create_readme_files(folders_completo, folders_compacto)
        
        print(f"\n🎉 ORGANIZACIÓN COMPLETADA")
        print(f"✅ Carpetas creadas: 12")
        print(f"✅ Archivos movidos: {moved_count}")
        print(f"✅ READMEs creados: 2")
        
        print(f"\n📂 ESTRUCTURA FINAL:")
        print(f"   🌐 resultados_san_fernando_completo/")
        print(f"   🎯 resultados_san_fernando_centro/")
        print(f"   📋 Cada uno con 6 subcarpetas organizadas")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()