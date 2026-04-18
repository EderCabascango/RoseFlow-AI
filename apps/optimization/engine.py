import os
import sys
from sqlalchemy import func
from ortools.constraint_solver import pywrapcp
from ortools.constraint_solver import routing_enums_pb2

# Asegurar que encuentre la carpeta 'core'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from core.database import SessionLocal
from core.schemas import Invoice

def get_demands_from_db():
    """Extrae las demandas reales de la base de datos PostgreSQL."""
    db = SessionLocal()
    try:
        # Consultamos el total de tallos agrupados por finca
        results = db.query(Invoice.vendor_name, func.sum(Invoice.total_stems)).group_by(Invoice.vendor_name).all()
        
        # Mapeo simple: Finca A (1) y Finca B (2)
        # En un sistema real, mapearíamos por nombres de fincas
        demands = [0, 0, 0, 0] # [Depósito, Finca A, Finca B, Aeropuerto]
        
        for name, total in results:
            if not name: continue
            name_up = name.upper()
            if "ROSAS" in name_up or name_up.endswith(" A"):
                demands[1] += int(total)
            elif "SOL" in name_up or name_up.endswith(" B"):
                demands[2] += int(total)
        
        return demands
    except Exception as e:
        try:
            print(f"[ERROR DB] No se pudo leer la base de datos: {repr(e)}")
        except:
            print("[ERROR DB] No se pudo leer la base de datos (Error de codificación al mostrar el mensaje)")
        return [0, 0, 0, 0]
    finally:
        db.close()

def create_data_model():
    """Define los datos del problema: distancias, demandas y flota."""
    data = {}
    # Matriz de tiempos en minutos: [0:Depósito, 1:Finca A, 2:Finca B, 3:Aeropuerto]
    data['distance_matrix'] = [
        [0, 30, 45, 90],   # Desde Depósito (0)
        [30, 0, 15, 75],   # Desde Finca 1 (1)
        [45, 15, 0, 60],   # Desde Finca 2 (2)
        [90, 75, 60, 0],   # Desde Aeropuerto (3)
    ]
    
    # Demandas de rosas en cada punto (en tallos)
    # [Depósito, Finca A, Finca B, Aeropuerto]
    data['demands'] = [0, 700, 600, 0] 
    
    # Capacidades de los camiones (un valor por cada camión en la flota)
    data['vehicle_capacities'] = [1000, 1000] 
    
    data['num_vehicles'] = 2
    data['depot'] = 0
    return data

def main():
    # 1. Cargar datos
    data = create_data_model()

    # --- EL TORNILLO DINÁMICO ---
    # Reemplazamos las demandas estáticas por las de la DB
    db_demands = get_demands_from_db()
    if sum(db_demands) > 0:
        data['demands'] = db_demands
        print(f"[DB] Cargadas demandas reales: {data['demands']}")
    else:
        print("[AVISO] No hay datos en la DB o son cero, usando datos de prueba.")
    # ----------------------------

    # 2. Crear el administrador de índices y el modelo
    manager = pywrapcp.RoutingIndexManager(len(data['distance_matrix']),
                                           data['num_vehicles'], data['depot'])
    routing = pywrapcp.RoutingModel(manager)

    # 3. Función de costo (Distancia/Tiempo)
    def distance_callback(from_index, to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return data['distance_matrix'][from_node][to_node]

    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

    # 4. Función de demanda (Carga de rosas)
    def demand_callback(from_index):
        from_node = manager.IndexToNode(from_index)
        return data['demands'][from_node]

    demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)

    # 5. Añadir restricción de Capacidad
    routing.AddDimensionWithVehicleCapacity(
        demand_callback_index,
        0,  # null capacity slack
        data['vehicle_capacities'],  # capacidad máxima de cada camión
        True,  # start_cumul_to_zero
        'Capacity'
    )

    # 6. Parámetros de búsqueda
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.Value.PATH_CHEAPEST_ARC)
    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.Value.GUIDED_LOCAL_SEARCH)
    search_parameters.time_limit.seconds = 5

    # 7. Resolver
    solution = routing.SolveWithParameters(search_parameters)

    # 8. Imprimir resultados por vehículo
    if solution:
        print("\n[RoseFlow AI] Rutas de flota encontradas!")
        total_time = 0
        total_load = 0
        
        for vehicle_id in range(data['num_vehicles']):
            index = routing.Start(vehicle_id)
            plan_output = f"Camion {vehicle_id + 1}: "
            route_time = 0
            route_load = 0
            
            while not routing.IsEnd(index):
                node_index = manager.IndexToNode(index)
                route_load += data['demands'][node_index]
                plan_output += f"[{node_index}] (Carga: {route_load}) -> "
                
                previous_index = index
                index = solution.Value(routing.NextVar(index))
                route_time += routing.GetArcCostForVehicle(previous_index, index, vehicle_id)
            
            plan_output += f"[{manager.IndexToNode(index)}]"
            print(plan_output)
            print(f"   Tiempo de ruta: {route_time} min | Carga transportada: {route_load}")
            total_time += route_time
            total_load += route_load
            
        print(f"\n[RESUMEN] Tiempo total de flota: {total_time} min")
        print(f"[RESUMEN] Carga total entregada: {total_load} tallos")
    else:
        print("[ERROR] No se pudo encontrar una solución válida para esta carga.")

if __name__ == '__main__':
    main()