import multiprocessing
import time

def task_parallel():
    print(f'[{multiprocessing.current_process().name}] Starts CPU calculation')
    # Simulate a calculate-intensive
    _ = sum(i * i for i in range(20_000_000))
    print(f'[{multiprocessing.current_process().name}] CPU calculation completed')
    
if __name__ == '__main__':
    process_1 = multiprocessing.Process(target=task_parallel, name='Process-1')
    process_2 = multiprocessing.Process(target=task_parallel, name='Process-2')
    
    
    process_1.start()
    process_2.start()
    
    print('The main program continues its executing.')   