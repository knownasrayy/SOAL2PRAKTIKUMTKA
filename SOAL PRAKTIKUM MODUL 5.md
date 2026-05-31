**Soal Praktikum Modul 5**  
**Cloudsim dan Load Balancing**

1. Waktu pengerjaan praktikum sesuai dengan timeline yang diberikan (**Senin, 25 May 2026  jam 20.00 WIB sampai Minggu, 31 Mei 2026 jam 23.59 WIB**).  
2. Hasil pengerjaan praktikum dalam bentuk video demonstrasi diupload ke Youtube dalam 1 playlist berjudul **\[Kelompok\] \- TKA 2026** (Contoh: E03 \- TKA 2026\) dengan status **unlisted** dan format judul video **TKA\_\[Kelompok\]\_Modul X \[Judul Modul\]** (Contoh: TKA\_E03\_Modul 5 Cloudsim dan Load Balancing)  
3. Praktikan tidak diperbolehkan menanyakan jawaban dari soal yang diberikan kepada asisten maupun praktikan dari kelompok lainnya.  
4. Pengerjaan soal sesuai dengan modul yang telah diajarkan.  
5. Jika ditemukan indikasi kecurangan dalam bentuk apapun di pengerjaan soal shift, maka nilai dianggap 0\.  
6. Pengumpulan video demonstrasi dikumpulkan melalui Google Form pada link berikut: [its.id/m/PengumpulanTKA2026](http://its.id/m/PengumpulanTKA2026)  
7. Harap mengumpulkan tepat waktu karena apabila lebih dari waktu yang ditentukan akan mendapat **pengurangan nilai sebanyak 5% per jam** dari hasil nilai yang diperoleh.

1. # **Implementasi Load Balancer Sederhana**

Sebuah startup e-commerce bernama **"TokoKita"** ingin mendeploy aplikasi backend mereka menggunakan arsitektur load balancing. Mereka memiliki **2 buah server backend** yang menjalankan API sederhana untuk menampilkan katalog produk. Untuk menjaga ketersediaan dan membagi traffic secara merata, mereka memutuskan menggunakan **NGINX** sebagai load balancer dengan algoritma **Weighted Round Robin**.

### **Ketentuan**

Buatlah sistem load balancer dengan spesifikasi berikut:

#### **1\. Struktur Folder**

TokoKita/

├── backend1/

│   ├── Dockerfile

│   ├── main.py

│   └── requirements.txt

├── backend2/

│   ├── Dockerfile

│   ├── main.py

│   └── requirements.txt

├── nginx/

│   ├── Dockerfile

│   └── nginx.conf

└── docker-compose.yml

#### **2\. Aplikasi Backend (Flask)**

Buat API sederhana menggunakan **Flask** yang memiliki endpoint berikut:

| Endpoint | Method | Deskripsi |
| ----- | ----- | ----- |
| / | GET | Menampilkan identitas server (misal: "Server 1") |
| /products | GET | Menampilkan daftar produk dalam format JSON |

**Ketentuan untuk daftar produk (/products):**

Setiap server harus mengembalikan **data produk yang sama** (hardcode), minimal 3 produk dengan format:

\[

    {"id": 1, "name": "Laptop", "price": 12000000},

    {"id": 2, "name": "Mouse", "price": 150000},

    {"id": 3, "name": "Keyboard", "price": 350000}

\]

**Ketentuan tambahan:**

* Setiap server harus menampilkan hostname (gunakan socket.gethostname()) pada endpoint / agar terlihat perbedaan ketika di-load balance  
* Ubah identitas tiap server, misalnya: "Server 1 \- TokoKita" dan "Server 2 \- TokoKita"

**Contoh requirements.txt:**

flask

**Contoh Dockerfile:**

FROM python:3.9-slim

WORKDIR /app

COPY . /app

RUN pip install \-r requirements.txt

CMD \["python", "main.py"\]

#### **3\. Konfigurasi NGINX (Weighted Round Robin)**

Konfigurasikan NGINX agar menggunakan Weighted Round Robin dengan ketentuan:

* backend1 mendapatkan weight \= 3 (menerima 3x lebih banyak request)  
* backend2 mendapatkan weight \= 1  
  upstream app {  
      server backend1:5000 weight=3;  
      server backend2:5000 weight=1;  
  }

#### **4\. Docker Compose**

Pastikan docker-compose.yml mencakup:

* 2 service backend (backend1 & backend2) yang di-build dari folder masing-masing  
* 1 service NGINX yang berjalan di port 80 pada host  
* Setiap backend berjalan pada port 5000 di dalam container  
* Backend dipetakan ke port host 5001 dan 5002 secara berturut-turut

#### **5\. Pengujian**

Setelah menjalankan docker-compose up \--build:

1. Buka browser dan akses localhost beberapa kali  
   2. Perhatikan pergantian identitas server — apakah pola distribusi request sudah sesuai dengan konfigurasi weighted round robin (3:1)?  
   3. Akses localhost/products dan pastikan data produk muncul dengan benar

2. # **Implementasi Task Scheduling dengan CloudSim**

Sebuah perusahaan cloud computing ingin mengevaluasi performa algoritma penjadwalan tugas di pusat data mereka. Mereka memiliki 3 buah Datacenter dan perlu memproses 20 Cloudlet (tugas komputasi). Tim DevOps diminta untuk menjalankan simulasi menggunakan CloudSim dengan algoritma FCFS (First Come First Serve) dan membandingkan hasilnya.

### **Ketentuan**

#### **1\. Setup Lingkungan**

Pastikan sudah menginstall tools berikut (sesuai panduan modul):

* Eclipse IDE  
* CloudSim 4  
* commons-math 3.6.1

Kemudian download repository task scheduling:

https://github.com/michaelfahmy/cloudsim-task-scheduling

Masukkan isi folder src ke dalam folder example pada project CloudSim di Eclipse.

#### **2\. Modifikasi Parameter**

Buka file utils/Constants.java dan ubah parameter menjadi:

public class Constants {

    public static final int NO\_OF\_TASKS \= 20;          // dari 30 menjadi 20

    public static final int NO\_OF\_DATA\_CENTERS \= 3;    // dari 5 menjadi 3

    public static final int POPULATION\_SIZE \= 25;      // tetap

}

#### **3\. Menjalankan Simulasi**

Jalankan 2 algoritma berikut secara bergantian:

1. FCFS → Jalankan FCFS/FCFS\_Scheduler.java  
2. Round Robin → Jalankan RoundRobin/RoundRobinScheduler.java

#### **4\. Catat Hasil Output**

Untuk masing-masing algoritma, catat informasi berikut dari output simulasi:

| Informasi | FCFS | Round Robin |
| ----- | ----- | ----- |
| Makespan | ... | ... |
| Jumlah Cloudlet | ... | ... |
| Status Cloudlet | ... | ... |

#### **5\. Modifikasi Spesifikasi VM (Opsional — Nilai Bonus)**

Buka file scheduler dari salah satu algoritma (misal FCFS\_Scheduler.java) dan ubah spesifikasi VM pada method createVM:  
// SEBELUM (default)  
long size \= 10000;     // image size (MB)  
int ram \= 512;         // vm memory (MB)  
int mips \= 250;  
long bw \= 1000;

// SESUDAH (modifikasi)  
long size \= 20000;     // image size (MB)  
int ram \= 1024;        // vm memory (MB)  
int mips \= 500;  
long bw \= 2000;

Jalankan ulang simulasi dan bandingkan makespan sebelum dan sesudah modifikasi.

3. # **Stress Testing, Chaos Engineering, & Optimasi Load Balancer (Skenario Flash Sale)**

Startup "TokoKita" dari Soal 1 bersiap menghadapi event *Flash Sale 11.11*. Tim arsitek curiga bahwa NGINX dengan algoritma Round Robin (baik biasa maupun weighted) adalah pilihan yang bodoh untuk sistem e-commerce di mana beban setiap *request* sangat tidak seimbang (melihat katalog itu ringan, tetapi memproses pembayaran/checkout itu sangat berat).

Kamu ditugaskan sebagai *Site Reliability Engineer (SRE)* untuk melakukan *Stress Testing* menggunakan **Locust**, membuktikan bahwa *Round Robin* akan membuat sistem kolaps saat *Flash Sale*, dan merancang konfigurasi *Load Balancer* dinamis untuk menyelamatkan sistem.

### **Ketentuan**

#### **1\. Modifikasi Aplikasi Backend**

Ubah main.py pada seluruh *backend* agar memiliki 2 endpoint baru untuk mensimulasikan beban yang tidak seimbang. Jangan gunakan time.sleep() biasa, melainkan simulasi beban CPU/Memory yang nyata.

| Endpoint | Method | Deskripsi |
| ----- | ----- | ----- |
| /catalogue | GET | Ringan. Hanya mengembalikan JSON data produk (seperti Soal 1). |
| /checkout | POST | Sangat Berat. Lakukan perulangan komputasi matematika kompleks (misal: mencari bilangan prima hingga ke-10.000 atau hash iteratif) selama kurang lebih 1-2 detik sebelum mengembalikan JSON sukses. |

#### **2\. Restriksi Resource pada Docker Compose**

Beri batasan agar *backend* mudah kehabisan napas saat di-hajar traffic. Tambahkan konfigurasi deploy.resources pada docker-compose.yml untuk setiap *service backend* agar maksimal hanya bisa menggunakan **0.5 CPU** dan **128M Memory**.

#### **3\. Pembuatan Locust Script**

Buat file locustfile.py. Implementasikan User Behavior menggunakan HttpUser dan @task dengan *weighting*:

* **80%** aktivitas user adalah melihat-lihat barang (hit endpoint /catalogue).  
* **20%** aktivitas user adalah melakukan pembelian (hit endpoint /checkout).  
* Set wait\_time secara dinamis antara 1 sampai 3 detik.

#### **4\. Eksekusi Pengujian: Tahap 1**

1. Pastikan NGINX menggunakan algoritma **Round Robin** biasa (tanpa weight).  
2. Jalankan Locust di localhost:8089.  
3. Lakukan pengujian dengan parameter ekstrem:  
   * **Number of users:** 500  
   * **Spawn rate:** 20 users/second  
   * **Durasi:** Biarkan berjalan tepat 3 menit.  
4. **Download** laporan CSV dari Locust (Requests, Failures, dan Exceptions).

#### **5\. Eksekusi Pengujian: Tahap 2**

1. Matikan sistem. Ubah konfigurasi NGINX agar menggunakan algoritma dinamis **Least Connection** (least\_conn;).  
2. Jalankan ulang *Docker Compose*.  
3. Lakukan pengujian Locust dengan parameter yang sama persis seperti Tahap 1 selama 3 menit.  
4. **Download** kembali laporan CSV-nya.

# **Ketentuan Pengumpulan**

1. **Soal 1:** Screenshot tampilan browser saat mengakses localhost (minimal 4 kali refresh untuk menunjukkan pola weighted round robin) dan localhost/products. Sertakan juga seluruh source code.  
2. **Soal 2:** Screenshot output simulasi FCFS dan Round Robin, tabel perbandingan hasil, serta jawaban pertanyaan analisis.  
3. **Soal 3:**  
   * Tabel perbandingan metrik (RPS, Median, P95, Max Response Time, % Failures) dari kedua algoritma.  
   * Tampilan/*screenshoot* grafik Locust (Total Requests per Second, Response Times, dan Number of Users) dari kedua pengujian (Round Robin dan Least Connection) sebagai bukti simulasi benar-benar dijalankan.

**\- Selamat Mengerjakan \-**

