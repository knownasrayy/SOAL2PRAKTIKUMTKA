# Panduan Rekaman Video Demo - Soal 2 CloudSim (Task Allocation and Scheduling)

Dokumen ini berisi panduan *step-by-step* (langkah demi langkah) untuk merekam video demonstrasi penyelesaian **Soal 2: CloudSim**. 

---

## Persiapan Sebelum Merekam
1. **Buka Project:** Pastikan project `Soal2_CloudSim` sudah terbuka di IDE (seperti IntelliJ IDEA atau Eclipse).
2. **Cek Library (Dependencies):** Pastikan library yang ada di folder `jars` (`cloudsim-3.0.3.jar` dan `jswarm-pso_2_08.jar`) sudah ter-load dengan baik oleh IDE agar tidak ada error merah pada kode. (Biasanya otomatis jika menggunakan IntelliJ IDEA karena ada file `.iml`).
3. **Bersihkan Console:** Clear terminal / console output di IDE Anda supaya bersih.
4. **Siapkan Script / Poin Bicara:** Pahami poin-poin yang akan dijelaskan di bawah ini.

---

## Cara Menjalankan Kode (Run)

Anda memiliki 2 opsi untuk me-run (menjalankan) kode pada saat demo:

**Opsi 1: Menggunakan IDE (Disarankan)**
Buka file `SJF_Scheduler.java` (atau yang lain) di IntelliJ/Eclipse, kemudian **Klik Kanan** di area kodenya -> pilih **Run**. Cara ini lebih visual untuk video.

**Opsi 2: Menggunakan Terminal (Command Prompt / PowerShell)**
Jika Anda merekam melalui terminal/CLI, pastikan Anda berada di dalam folder project `Soal2_CloudSim` dan jalankan perintah berikut (untuk Windows):

- **FCFS:** `java -cp "bin;jars\cloudsim-3.0.3.jar;jars\jswarm-pso_2_08.jar" FCFS.FCFS_Scheduler`
- **SJF:** `java -cp "bin;jars\cloudsim-3.0.3.jar;jars\jswarm-pso_2_08.jar" SJF.SJF_Scheduler`
- **Round Robin:** `java -cp "bin;jars\cloudsim-3.0.3.jar;jars\jswarm-pso_2_08.jar" RoundRobin.RoundRobinScheduler`
- **PSO:** `java -cp "bin;jars\cloudsim-3.0.3.jar;jars\jswarm-pso_2_08.jar" PSO.PSO_Scheduler`

---

## Skenario & Langkah-langkah Rekaman (Step-by-Step)

### 1. Pembukaan (00:00 - 00:30)
*   **Action:** Tampilkan layar IDE yang menunjukkan struktur folder `src`.
*   **Narasi:** 
    *   Ucapkan salam dan perkenalan diri.
    *   Jelaskan tujuan video: *"Pada video ini, saya akan mendemonstrasikan penyelesaian Soal 2 Praktikum Teknologi Komputasi Awan, yaitu simulasi Task Allocation dan Scheduling menggunakan CloudSim."*
    *   Sebutkan bahwa terdapat 4 algoritma penjadwalan yang dibandingkan, yaitu: **FCFS** (First Come First Serve), **SJF** (Shortest Job First), **Round Robin**, dan **PSO** (Particle Swarm Optimization).

### 2. Penjelasan Singkat Struktur Project (00:30 - 01:00)
*   **Action:** Buka-buka sedikit package yang ada di dalam folder `src`.
*   **Narasi:**
    *   Tunjukkan package `utils` (seperti `Constants.java` atau `GenerateMatrices.java`) dan jelaskan secara singkat bahwa ini digunakan untuk setup parameter Datacenter, VM, dan Cloudlet (Task).
    *   Tunjukkan bahwa masing-masing algoritma memiliki package dan *Main Class*-nya tersendiri.

### 3. Eksekusi & Demo Algoritma (01:00 - 03:00)
Sekarang, jalankan masing-masing algoritma secara berurutan dan tunjukkan hasilnya.

*   **A. FCFS (First Come First Serve)**
    *   **Action:** Buka file `src/FCFS/FCFS_Scheduler.java`. Klik kanan -> **Run 'FCFS_Scheduler.main()'**.
    *   **Narasi:** *"Pertama, kita jalankan algoritma FCFS. Algoritma ini memproses task berdasarkan urutan kedatangan."*
    *   **Action:** Scroll output console ke bagian paling bawah. 
    *   **Narasi:** Tunjukkan dan bacakan nilai **Makespan** yang dihasilkan. *"Bisa dilihat di sini, Makespan menggunakan FCFS adalah sekitar 6031.64."*

*   **B. SJF (Shortest Job First)**
    *   **Action:** Buka file `src/SJF/SJF_Scheduler.java`. Klik kanan -> **Run 'SJF_Scheduler.main()'**.
    *   **Narasi:** *"Kedua, kita coba algoritma SJF. Task dengan ukuran terkecil akan dieksekusi lebih dulu."*
    *   **Action:** Scroll output console ke bawah.
    *   **Narasi:** Tunjukkan nilai **Makespan**-nya. *"Makespan menggunakan SJF adalah sekitar 4308.80."*

*   **C. Round Robin**
    *   **Action:** Buka file `src/RoundRobin/RoundRobinScheduler.java`. Klik kanan -> **Run**.
    *   **Narasi:** *"Ketiga, penjadwalan Round Robin yang memberikan jatah waktu (time quantum) secara bergilir."*
    *   **Action:** Scroll output console.
    *   **Narasi:** Tunjukkan **Makespan**. *"Hasil Makespan menggunakan Round Robin adalah sekitar 4932.59."*

*   **D. PSO (Particle Swarm Optimization)**
    *   **Action:** Buka file `src/PSO/PSO_Scheduler.java`. Klik kanan -> **Run**.
    *   **Narasi:** *"Terakhir, kita gunakan metode meta-heuristik yaitu PSO."*
    *   **Action:** Scroll output console ke bawah (mungkin akan ada proses iterasi yang sedikit memakan waktu, jelaskan bahwa ini adalah proses optimasi).
    *   **Narasi:** Tunjukkan **Makespan**. *"Makespan terbaik yang ditemukan oleh PSO adalah sekitar 3223.03 (hasil ini bisa sedikit berubah setiap di-run karena sifat heuristiknya)."*

### 4. Kesimpulan & Perbandingan (03:00 - 03:30)
*   **Action:** Tampilkan *Notepad* atau layar presentasi (opsional) yang berisi rangkuman keempat Makespan tadi, atau cukup sampaikan secara lisan.
*   **Narasi:** 
    *   Bandingkan keempat hasil tersebut (FCFS: 6031.64, SJF: 4308.80, RR: 4932.59, PSO: ~3223.03).
    *   *"Dari simulasi yang telah dijalankan, kita dapat melihat bahwa algoritma PSO menghasilkan Makespan yang paling kecil dan optimal (sekitar 3223) dibandingkan yang lainnya. Sedangkan algoritma FCFS memiliki Makespan paling besar (6031)."*
    *   Jelaskan secara singkat bahwa Makespan yang lebih kecil berarti waktu penyelesaian keseluruhan task lebih cepat dan efisien.

### 5. Penutup (03:30 - Selesai)
*   **Action:** Kembali ke tampilan layar awal IDE.
*   **Narasi:** *"Sekian demonstrasi simulasi penjadwalan CloudSim untuk Soal 2. Terima kasih."*
*   **Action:** Hentikan rekaman (Stop Record).

---
*Catatan: Durasi waktu di atas hanyalah estimasi, sesuaikan dengan kecepatan bicara dan proses loading/run di komputer Anda.*
