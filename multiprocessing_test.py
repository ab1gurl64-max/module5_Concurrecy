import multiprocessing as mp
import random 
import time 
from datetime import datetime

#function for picking random time, process wait random time, then prints current time
def pick():
    wait_time = random.random()
    time.sleep(wait_time)

    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"{mp.current_process().name} | Time: {current_time}")

#createing, starting, waiting for the 3 process to run the pick function
if __name__=="__main__":
    processes = []

    for i in range(3):
        p = mp.Process(target=pick, name=f"P{i+1}")
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    
