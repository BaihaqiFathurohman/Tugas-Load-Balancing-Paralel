import multiprocessing
import time
import random

def worker(worker_id, task_queue):
    while not task_queue.empty():
        try:
            task_id, task_duration = task_queue.get_nowait()
            print(f"[Worker {worker_id}] Mulai Task {task_id} ({task_duration}s)")
            
            time.sleep(task_duration) 
            
            print(f"[Worker {worker_id}] Selesai Task {task_id}")
        except multiprocessing.queues.Empty:
            break
    print(f"[Worker {worker_id}] Berhenti.")

if __name__ == '__main__':
    num_workers = 3
    num_tasks = 10

    # Generate tugas dengan durasi acak 1-4 detik
    tasks = [(i, random.randint(1, 4)) for i in range(num_tasks)]
    
    total_work_time = sum(duration for _, duration in tasks)
    expected_optimal_time = total_work_time / num_workers

    print("=== DYNAMIC DISTRIBUTION ===")
    print(f"Total waktu 1 worker : {total_work_time} detik")
    print(f"Jumlah worker        : {num_workers}")
    print(f"Expected optimal time: {expected_optimal_time:.2f} detik\n")

    task_queue = multiprocessing.Queue()
    
    for task in tasks:
        task_queue.put(task)

    start_time = time.time()
    processes = []

    # Mulai eksekusi
    for i in range(num_workers):
        p = multiprocessing.Process(target=worker, args=(i, task_queue))
        processes.append(p)
        p.start()

    # Tunggu selesai
    for p in processes:
        p.join()

    actual_time = time.time() - start_time
    
    print("\n=== HASIL ===")
    print(f"Waktu eksekusi aktual: {actual_time:.2f} detik")