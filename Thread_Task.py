import time
import threading

def studying():
    for i in range(3):
        print("I'm studying")
        time.sleep(1)
def exercising():
    for i in range(3):
        print("I'm exercising")
        time.sleep(1)
def playing():
    for i in range(3):
        print("I'm playing")
        time.sleep(1)

t1 = threading.Thread(target=studying)
t2 = threading.Thread(target=exercising)
t3 = threading.Thread(target=playing)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

# ----------------------------------------------------------------------------------------

import time
import threading

def download_file(file_name):
    print(f"Download starting {file_name}")
    time.sleep(1)
    print(f"Download finished {file_name}")

t1 = threading.Thread(target=download_file, args=("file1.mp3",))
t2 = threading.Thread(target=download_file, args=("file2.mp4",))
t3 = threading.Thread(target=download_file, args=("file3.mkv",))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
