# MATA - Adaptive Request Driver

MATA adalah script Python sederhana untuk melakukan HTTP request ke sebuah URL menggunakan sistem adaptive driver (threading) yang otomatis menyesuaikan jumlah thread berdasarkan respons server (khususnya status 403 Forbidden).

Repository: https://github.com/dpwoffc/mata

## Informasi

- Fitur:
  - Multi-threaded request
  - Adaptive driver otomatis naik/turun
  - Random User-Agent
  - Header menyerupai browser
  - Statistik request real-time
  - Mode infinite request
  - Stop manual dengan CTRL + C

- Requirements:
  - Python 3.8+
  - requests module  
  Install:
  ```bash
  pip install requests
## Cara Menjalankan

- Main:
  - python main.py

-Input
 - Masukkan URL target
   Jumlah request (kosongkan = infinite)
   Maksimal driver

## Cara kerja:

Script memulai dari 1 driver (thread)
Jika tidak ada status 403, driver akan naik perlahan hingga batas maksimal
Jika terjadi lebih dari 3 status 403, driver akan turun otomatis
Setiap siklus memiliki delay random 2–5 detik
Program berhenti saat jumlah request tercapai atau dihentikan manual

- Konfigurasi:
  User-Agent dapat ditambah di bagian USER_AGENTS
  Delay dapat diubah pada random.uniform(2, 5)
  Timeout dan adaptive logic bisa disesuaikan di kode

- Disclaimer:
  Script ini dibuat untuk testing server pribadi, load simulation ringan, dan keperluan edukasi. Dilarang menggunakan script ini untuk menyerang server orang lain, aktivitas ilegal, atau mengganggu layanan publik. Gunakan dengan tanggung jawab.

## Author:
   https://github.com/dpwoffc

@dpwoffc | Dwi Putra Wibowo | Mata Web Traffics Injects
