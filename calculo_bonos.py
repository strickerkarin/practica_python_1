# En JS esto sería un array de objetos JSON
# En Python se llama: Lista de Diccionarios
consultores = [
    {"id": 1, "nombre": "Ana", "horas_trabajadas": 160, "rol": "Senior", "ventas": 5000, "proyectos_cerrados": 3},
    {"id": 2, "nombre": "Beto", "horas_trabajadas": 140, "rol": "Junior", "ventas": 2000, "proyectos_cerrados": 1},
    {"id": 3, "nombre": "Carla", "horas_trabajadas": 170, "rol": "Senior", "ventas": 7000, "proyectos_cerrados": 4},
    {"id": 4, "nombre": "Daniel", "horas_trabajadas": 100, "rol": "Junior", "ventas": 500, "proyectos_cerrados": 0},
]

# Esta es nuestra "Lógica de Negocio"
# En JS: function calcular_bono(consultor) { ... }
def calcular_bono(consultor):
    bono = 0
    
    # Regla 1: Si es Senior y vendió más de 6000, bono de 1000
    if consultor["rol"] == "Senior" and consultor["ventas"] > 6000:
        bono += 1000
    
    # Regla 2: Si trabajó más de 150 horas (sin importar el rol), bono extra de 500
    if consultor["horas_trabajadas"] > 150:
        bono += 500
    
    # Regla 3: "Si el consultor cerró más de 3 proyectos, el bono acumulado hasta el momento se multiplica por un 10% extra."
    if consultor["proyectos_cerrados"] > 3:
        bono *= 1.10
        
    return bono

print("--- Iniciando Cálculo de Bonos ---")

# Vamos a procesar la lista. 
# En JS usarías un map() o un forEach(). En Python el "for" es muy común.
consultores_con_bono = []

for persona in consultores:
    monto_bono = calcular_bono(persona)
    
    # Solo nos interesan los que ganaron algo
    if monto_bono > 0:
        # Creamos un nuevo diccionario con el resultado
        resultado = {
            "nombre": persona["nombre"],
            "total_bono": monto_bono,
            "motivo": "Cumplió objetivos"
        }
        # En JS: array.push(resultado)
        consultores_con_bono.append(resultado)

# Mostramos el resultado final
print(consultores_con_bono)