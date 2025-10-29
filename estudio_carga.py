# Crear un diccionario con cargas de electrodomesicos y sumar su total en Kw, clacular la corriente y numero de conductor.

cargas = {
    "Nevera": 750,
    "Freezer": 600,
    "Microondas": 1000,
    "Ventiladoeres (3)": 400,
    "Lamparas": 1000,
    "Wifi": 300,
    "TV": 500,
    "A/C": 1100,
}
# Para integrar los nombres y las cargas se usan dos variables "i". y luego el diccionario se acompaña de .items()

for nombre, vatios in cargas.items():
    print(f"El consumo de {nombre} es, {vatios}W")

print("\tLa carga total es de: ")
suma_cargas = sum(cargas.values())
print(f"\t{suma_cargas}W, o de {suma_cargas/1000}KW")

voltaje = float(input("Ingrese el voltaje nominal de su casa: "))
corriente = suma_cargas/voltaje
print(f"\tLa corriente total calculada es de {corriente:.2f}A") 
# Eleccion del conductor principal de acometida
print("\t--Eleccion de conducor de acometida--")
if corriente < 20 or corriente <= 23:
    print("La acometida sera de 12 AWG THW Cu.")
elif corriente < 24 or corriente <= 33:
    print("La acometida sera de 10 AWG THW Cu.")
elif corriente < 34 or corriente <= 47:
    print("La acometida sera de 8 AWG THW Cu.")
elif corriente < 48 or corriente <= 61:
    print("La acometida sera de 6 AWG THW Cu.")
elif corriente < 62 or corriente <= 80:
    print("La acometida sera de 4 AWG THW Cu.")
else:
    print("La corriente es muy alta para consumo residencial.")
