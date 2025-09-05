import threading
import time

def task_concurrent():
    print(f'[{threading.current_thread().name}] Starts task of E/S...')
    time.sleep(2)
    print(f'[{threading.current_thread().name}] Ends task of E/S.')
    
thread1 = threading.Thread(target=task_concurrent, name='Thread-1')
thread2 = threading.Thread(target=task_concurrent, name='Thread-2')

thread1.start()
thread2.start()

print('The main program continues its execution.')
