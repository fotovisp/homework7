'''
Створіть управляючий потік.
Він має в циклі повторювати блок:
with condition:
 #...
Кожні 5 секунд він повинен випадково змінювати значення глобальної змінної на одну
з команд:
"load", "process", "shutdown"
і за допомогою notify() звільняти один із потоків робітників.
Запустіть декілька потоків робітників.
Вони мають в циклі повторювати блок:
condition.acquire()
#...
condition.release()
Ці потоки мають блокуватися за допомогою wait() і чекати звільнення блокування від
управляючого потоку.
Після звільнення потік має виводити свій номер і команду із глобальної змінної, яку
записав управляючий потік.
Якщо у глобальній змінній була команда "shutdown", цей потік має завершити свою
роботу. І при зупинці роботи потоку глобальна змінна має звільнятись за допомогою
condition.release().
Програма має продовжити працювати.
Після завершення всіх запущених потоків робітників програма має завершити свою
роботу (dispatcher має перевіряти чи є хоч один запущений потік worker).
'''


from threading import Condition, Thread
from time import sleep
from random import choice

condition = Condition()

commands = ["load", "process", "shutdown"]
command = None

worker_num = 3
active_workers = 3

def dispatcher():
    global command, active_workers
    while True:
        sleep(5)
        with condition:
            if active_workers == 0:
                print("dispatcher : active workers=0, exiting...")
                break
            print("Data Generation...")
            command = choice(commands)
            print(f"Data Generation Done, command : {command}")
            condition.notify()



def worker(worker_id):
    global command, active_workers
    while True:
        condition.acquire()
        print(f"worker {worker_id} : command waiting...")
        condition.wait()
        print(f"worker: {worker_id} : command reviewed! : {command}")
        if command == "shutdown":
            print(f"worker {worker_id} : Shutting down...")
            active_workers -= 1
            condition.release()
            break
        condition.release()


thread_main = Thread(target=dispatcher)

t1 = Thread(target=worker,args=(1,))
t2 = Thread(target=worker,args=(2,))
t3 = Thread(target=worker, args=(3,))

thread_main.start()
t1.start()
t2.start()
t3.start()

thread_main.join()
t1.join()
t2.join()
t3.join()

print("End main")