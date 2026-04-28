import time
import random
import os
from collections import deque

# =============================
# CLEAR SCREEN
# =============================
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# =============================
# HEADER
# =============================
def header():
    clear()
    print("=====================================")
    print("     PROGRAM VISUALISASI QUEUE")
    print("=====================================")
    print("Nama : (ISI NAMA KAMU)")
    print("NIM  : (ISI NIM KAMU)")
    print("=====================================")
    time.sleep(2)

# =============================
# VISUAL QUEUE
# =============================
def show_queue(q, title="QUEUE", info=""):
    clear()
    print(f"=== {title} ===\n")

    print("FRONT -> ", end="")
    for i, item in enumerate(q):
        if i == 0:
            print(f"[{item}*]", end=" ")  # front
        else:
            print(f"[{item}]", end=" ")
    print("<- REAR\n")

    if info:
        print(info)

    time.sleep(1)

# =============================
# KASUS 1: PRINTER QUEUE
# =============================
def printer_queue():
    q = deque(["laporan.pdf", "tugas.docx", "foto.jpg"])

    while q:
        show_queue(q, "Printer Queue")
        print(f"Mencetak: {q[0]}")
        time.sleep(1.5)
        q.popleft()

    print("\nSemua dokumen selesai dicetak!")
    time.sleep(2)

# =============================
# KASUS 2: HOT POTATO
# =============================
def hot_potato():
    q = deque(["A", "B", "C", "D", "E"])
    num = 3

    while len(q) > 1:
        for _ in range(num):
            q.append(q.popleft())
            show_queue(q, "Hot Potato (Oper)")

        eliminated = q.popleft()
        print(f"{eliminated} tersingkir!")
        time.sleep(1.5)

    print(f"\nPemenang: {q[0]}")
    time.sleep(2)

# =============================
# KASUS 3: ANTRIAN RS (PRIORITY QUEUE)
# =============================
def hospital_queue():
    pq = [deque() for _ in range(4)]

    data = [
        ("Budi", 3),
        ("Ani", 0),
        ("Citra", 2),
        ("Dedi", 0),
        ("Eka", 1)
    ]

    # enqueue
    for name, prio in data:
        pq[prio].append(name)

    # proses
    while any(pq):
        clear()
        print("=== ANTRIAN RUMAH SAKIT ===\n")

        for i, level in enumerate(pq):
            print(f"Prioritas {i}: {list(level)}")

        for i in range(4):
            if pq[i]:
                patient = pq[i].popleft()
                print(f"\nDipanggil: {patient}")
                time.sleep(1.5)
                break

    print("\nSemua pasien telah dilayani!")
    time.sleep(2)

# =============================
# KASUS 4: BFS
# =============================
def bfs_visual():
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': [],
        'F': []
    }

    visited = set()
    q = deque(['A'])
    visited.add('A')

    while q:
        show_queue(q, "BFS Queue", f"Visited: {visited}")
        node = q.popleft()
        print(f"Memproses node: {node}")
        time.sleep(1)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                q.append(neighbor)

    print("\nBFS selesai!")
    time.sleep(2)

# =============================
# KASUS 5: SIMULASI LOKET
# =============================
def ticket_simulation():
    q = deque()
    agents = [0, 0]

    for t in range(10):
        clear()
        print(f"Waktu: {t}\n")

        # kedatangan
        if random.random() < 0.5:
            customer = f"P{t}"
            q.append(customer)
            print(f"Penumpang datang: {customer}")

        # pelayanan
        for i in range(len(agents)):
            if agents[i] == 0 and q:
                customer = q.popleft()
                agents[i] = random.randint(1, 3)
                print(f"Agen {i} melayani {customer}")

            if agents[i] > 0:
                agents[i] -= 1

        show_queue(q, "Antrian Tiket", f"Status Agen: {agents}")

    print("\nSimulasi selesai!")
    time.sleep(2)

# =============================
# MAIN MENU
# =============================
header()

while True:
    clear()
    print("=== MENU VISUALISASI QUEUE ===")
    print("1. Printer Queue")
    print("2. Hot Potato")
    print("3. Antrian Rumah Sakit")
    print("4. BFS")
    print("5. Simulasi Loket")
    print("0. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        printer_queue()
    elif pilih == "2":
        hot_potato()
    elif pilih == "3":
        hospital_queue()
    elif pilih == "4":
        bfs_visual()
    elif pilih == "5":
        ticket_simulation()
    elif pilih == "0":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!")
        time.sleep(1)