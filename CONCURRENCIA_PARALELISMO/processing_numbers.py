import multiprocessing

def calcular_sum(rango):
    '''Realiza un cálculo intensivo de suma en un rango dado'''
    process_name = multiprocessing.current_process().name
    print(f"[{process_name}] Starting calculation for the range {rango}...")
    
    total = sum(i * i for i in range(rango[0], rango[1]))
    
    print(f'[{process_name}] Calculation completed. Result: {total}')
    return total
    

if __name__ == "__main__":
    
    # Rango total a procesar
    total_range = 100_000_000
    process_numbers = 4
    
    # Dividimos el trabajo en rangos para cada proceso
    range_size = total_range // process_numbers
    ranges = [(i * range_size, (i + 1) * range_size) for i in range(process_numbers)]
    
    # Crea un Pool de procesos para gestionar el trabajo
    with multiprocessing.Pool(processes=process_numbers) as pool:
        # Mapea los rangos a la función y ejecuta en paralelo
        results = pool.map(calcular_sum, ranges)
        
    # Suma los resultados de todos los procesos
    final_total = sum(results)
    
    print(f"\nSuma final de todos los rangos: {final_total}")
    print(f'Cálculo total completado usando {process_numbers} procesos')