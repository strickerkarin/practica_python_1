from rest_framework.decorators import api_view
from rest_framework.response import Response

# --- TU LÓGICA DE NEGOCIO (Tal cual la hiciste) ---
def calcular_bono_logica(consultor):
    bono = 0
    if consultor["rol"] == "Senior" and consultor["ventas"] > 6000:
        bono += 1000
    if consultor["horas_trabajadas"] > 150:
        bono += 500
    # Tu nueva regla de proyectos
    if consultor.get("proyectos_cerrados", 0) > 3:
        bono *= 1.10
    return bono

# --- LA CAPA DE WEB (El "Controller" o "View") ---
@api_view(['GET'])
def vista_bonos(request):
    # 1. LEER EL PARÁMETRO QUE VIENE DEL FRONT
    # request.GET es como un diccionario con todo lo que viene en la URL
    # .get('parametro', valor_por_defecto)
    minimo_horas = request.GET.get('minimo_horas', 0) 

    # IMPORTANTE: Todo lo que viene de la URL es TEXTO (String).
    # Tenemos que convertirlo a número para comparar.
    minimo_horas = int(minimo_horas) # <--- Conversión de tipo

    consultores = [
        {"id": 1, "nombre": "Ana", "horas_trabajadas": 160, "rol": "Senior", "ventas": 5000, "proyectos_cerrados": 3},
        {"id": 2, "nombre": "Beto", "horas_trabajadas": 140, "rol": "Junior", "ventas": 2000, "proyectos_cerrados": 1},
        {"id": 3, "nombre": "Carla", "horas_trabajadas": 170, "rol": "Senior", "ventas": 7000, "proyectos_cerrados": 4},
    ]

    resultado = []
    for persona in consultores:
        # 2. APLICAR EL FILTRO
        # Si la persona trabajó menos de lo que pedimos, la saltamos (continue)
        if persona["horas_trabajadas"] < minimo_horas: # <--- Filtro nuevo
            continue

        monto = calcular_bono_logica(persona)
        if monto > 0:
            resultado.append({
                "nombre": persona["nombre"],
                "bono_final": monto,
                "horas": persona["horas_trabajadas"] # Agreguemos esto para ver que funcione
            })
    
    return Response(resultado)

@api_view(['POST']) # <--- OJO: Ahora es POST
def simular_bono(request):
    # 1. RECIBIR EL JSON (El body)
    # Django ya te lo da masticado en request.data (es un diccionario)
    datos_consultor = request.data
    
    # Validamos que nos manden lo mínimo necesario para no romper
    if "rol" not in datos_consultor or "ventas" not in datos_consultor:
        return Response({"error": "Faltan datos (rol o ventas)"}, status=400)

    # 2. USAR TU LÓGICA (Reutilizamos la función que ya tenías)
    # Como request.data es un diccionario igual al que usábamos antes, entra directo.
    bono_calculado = calcular_bono_logica(datos_consultor)
    
    # 3. RESPONDER
    return Response({
        "mensaje": "Cálculo exitoso",
        "consultor": datos_consultor["nombre"],
        "bono_estimado": bono_calculado
    })