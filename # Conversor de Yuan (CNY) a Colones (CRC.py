# Conversor de Yuan (CNY) a Colones (CRC)
# Tipo de cambio aproximado (esto cambia todos los días, podrías actualizarlo)

def convertir_yuan_a_colones(cny):
    # Tipo de cambio: 1 CNY ≈ 80 CRC (aproximado, revisa el real)
    tasa_cambio = 80
    return cny * tasa_cambio

def convertir_colones_a_yuan(crc):
    tasa_cambio = 80
    return crc / tasa_cambio

# Programa principal
print("=" * 40)
print("🪙 Conversor CNY - CRC (China - Costa Rica)")
print("=" * 40)
print("1 - Yuan a Colones")
print("2 - Colones a Yuan")
print("3 - Salir")

while True:
    opcion = input("\nElegí una opción: ")
    
    if opcion == "1":
        try:
            yuan = float(input("💰 Cantidad en Yuan (CNY): "))
            colones = convertir_yuan_a_colones(yuan)
            print(f"✅ {yuan} CNY = {colones:,.2f} CRC")
        except ValueError:
            print("❌ Ingresá un número válido.")
    
    elif opcion == "2":
        try:
            colones = float(input("💰 Cantidad en Colones (CRC): "))
            yuan = convertir_colones_a_yuan(colones)
            print(f"✅ {colones:,.2f} CRC = {yuan:.2f} CNY")
        except ValueError:
            print("❌ Ingresá un número válido.")
    
    elif opcion == "3":
        print("👋 ¡Chao! Que tengas buen día.")
        break
    
   
        print("❌ Opción inválida. Elegí 1, 2 o 3.")