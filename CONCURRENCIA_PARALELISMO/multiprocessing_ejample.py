from multiprocessing import Process
import time

def task(name):
    print(f'starts {name}')
    time.sleep(3)
    print(f'ends {name}')
    
if __name__ == '__main__':
    p1 = Process(target=task, args=('Process 1',))
    p2 = Process(target=task, args=('Process 2',))

    p1.start()
    p2.start()
    p1.join()
    p2.join()  