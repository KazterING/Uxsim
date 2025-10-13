# 🔍 DIAGNÓSTICO DEL PROBLEMA DE LA ANIMACIÓN
print("🔍 DIAGNÓSTICO COMPLETO DEL PROBLEMA")
print("="*50)

# 1. Verificar variables actuales
try:
    print(f"📊 VARIABLES ACTUALES:")
    print(f"   🌐 RADIO_DESCARGA: {RADIO_DESCARGA}m")
    print(f"   🛣️ Enlaces en G_compact: {len(G_compact.edges())}")
    print(f"   📍 Nodos en G_compact: {len(G_compact.nodes())}")
    print(f"   🔢 Enlaces en W_centro: {len(W_centro.LINKS)}")
    print(f"   🚗 Vehículos en W_centro: {len(W_centro.VEHICLES)}")
    print(f"   🎬 Porcentaje vehículos visibles: {PORCENTAJE_VEHICULOS_VISIBLES}%")
except Exception as e:
    print(f"❌ Error verificando variables: {e}")

# 2. Verificar archivos de salida existentes
import os
import glob

print(f"\n📁 ARCHIVOS DE SALIDA:")
output_dirs = glob.glob("out*")
for output_dir in output_dirs:
    if os.path.exists(output_dir):
        files = os.listdir(output_dir)
        print(f"   📂 {output_dir}: {len(files)} archivos")
        for file in files:
            if file.endswith('.gif'):
                filepath = os.path.join(output_dir, file)
                size_mb = os.path.getsize(filepath) / (1024*1024)
                print(f"      🎬 {file}: {size_mb:.1f} MB")

# 3. Verificar configuración de animación
print(f"\n🎛️ CONFIGURACIÓN DE ANIMACIÓN:")
print(f"   📊 Sample ratio: {PORCENTAJE_VEHICULOS_VISIBLES/100}")
print(f"   ⚡ Velocidad animación: {VELOCIDAD_ANIMACION}")
print(f"   🎯 Longitud estelas: {LONGITUD_ESTELAS}")

# 4. Intentar crear animación con parámetros muy restrictivos
print(f"\n🧪 PRUEBA CON PARÁMETROS RESTRICTIVOS:")
print(f"   🔹 Configurando para red muy pequeña...")

try:
    # Usar solo 5% de vehículos visibles
    sample_ratio_test = 0.05
    vehiculos_visibles_test = int(len(W_centro.VEHICLES) * sample_ratio_test)
    print(f"   🚗 Vehículos para test: {vehiculos_visibles_test} de {len(W_centro.VEHICLES)}")
    
    if len(W_centro.LINKS) > 2000:
        print(f"   ⚠️ PROBLEMA DETECTADO: Red tiene {len(W_centro.LINKS)} enlaces")
        print(f"   💡 Recomendación: Reducir radio a 500m o menos")
    elif len(W_centro.VEHICLES) > 50000:
        print(f"   ⚠️ PROBLEMA DETECTADO: Demasiados vehículos ({len(W_centro.VEHICLES)})")
        print(f"   💡 Recomendación: Reducir intensidad de demanda")
    else:
        print(f"   ✅ Tamaños dentro de rango aceptable")
        
except Exception as e:
    print(f"   ❌ Error en diagnóstico: {e}")

print("="*50)