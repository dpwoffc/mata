import requests
import time
import random
import threading

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1"
]

lock = threading.Lock()

def visit(url, stats):
    headers = {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "id-ID,id;q=0.9,en-US;q=0.8",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1"
    }

    try:
        r = requests.get(url, headers=headers, timeout=10)
        with lock:
            stats["count"] += 1
            if r.status_code == 403:
                stats["forbidden"] += 1
            print(f"[{stats['count']}] Status: {r.status_code}")
    except:
        with lock:
            stats["count"] += 1
            print(f"[{stats['count']}] ERROR")

def main():
    url = input("Masukkan URL target: ").strip()
    total = input("Jumlah request (kosongkan = infinite): ").strip()
    max_driver = int(input("Maksimal driver: ").strip())

    total = int(total) if total else None

    stats = {
        "count": 0,
        "forbidden": 0
    }

    current_driver = 1

    print("\n🚀 Adaptive driver mode aktif\n")

    try:
        while True:
            if total and stats["count"] >= total:
                break

            threads = []

            for _ in range(current_driver):
                t = threading.Thread(target=visit, args=(url, stats))
                t.start()
                threads.append(t)

            for t in threads:
                t.join()

            # === ADAPTIVE LOGIC ===
            if stats["forbidden"] > 3 and current_driver > 1:
                current_driver -= 1
                stats["forbidden"] = 0
                print(f"⚠️ Banyak 403 → driver turun jadi {current_driver}")

            elif stats["forbidden"] == 0 and current_driver < max_driver:
                current_driver += 1
                print(f"⬆️ Stabil → driver naik jadi {current_driver}")

            delay = random.uniform(2, 5)
            time.sleep(delay)

    except KeyboardInterrupt:
        print("\n🛑 Dihentikan manual")

    print("✔️ Selesai")

if __name__ == "__main__":
    main()
