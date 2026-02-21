import threading
import time

def task(name):
    print(f"Task {name} started")
    time.sleep(2)
    print(f"Task {name} finished")

def run_sequential():
    start = time.time()
    for i in range(5):
        task(i)
    end = time.time()
    print("Sequential time:", end - start)

def run_threading():
    threads = []
    start = time.time()

    for i in range(5):
        t = threading.Thread(target=task, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end = time.time()
    print("Threading time:", end - start)

if __name__ == "__main__":
    print("=== Sequential ===")
    run_sequential()

    print("\n=== Threading ===")
    run_threading()