# Script que solicita un número de VLAN e indica si es rango normal o extendido

def verificar_vlan(vlan):
    if 1 <= vlan <= 1005:
        return "Rango Normal"
    elif 1006 <= vlan <= 4094:
        return "Rango Extendido"
    else:
        return "VLAN fuera de rango válido (1-4094)"

vlan = int(input("Ingrese el número de VLAN: "))
resultado = verificar_vlan(vlan)
print(f"La VLAN {vlan} corresponde al: {resultado}")