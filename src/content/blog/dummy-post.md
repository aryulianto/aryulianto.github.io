---
title: "Install Proxmox VE di VM VirtualBox"
date: 2015-02-22T20:44:04+07:00
tags:
  - Linux
  - OpenSource
  - Proxmox
  - Virtualisasi
categories:
  - Linux
description: "Proxmox VE merupakan sebuah distro Linux turunan dari Debian (64 bit) berbasis CLI (Command line Interface) . Proses installasi dan administrasi Proxm"
---

Proxmox VE merupakan sebuah distro Linux turunan dari Debian (64 bit)
berbasis _CLI (Command line Interface)_. Proses installasi dan administrasi Proxmox VE ini cukup keren karena berbasis Web. Proxmox VE ini sendiri juga dimanfaatkan untuk membuat cloud computing.

Berikut ini saya akan membagikan sedikit cara untuk menginstall Proxmox di Virtual Box.

1. Buka virtual mesin VM VirtualBox yang telah terinstall, karena kita akan menginstall virtual mesin yang baru maka pilih _New_ pada menu.

2. Pada Kotak dialog _Create Virtual Machine_, isi nama sesuai keinginan anda,Untuk _Type_ dan _Version_. Kemudian klik Next untuk melanjutkan ke proses selanjutnya

![VB_01](/images/VB_01-1024x576.png)


3. Kemudian atur kapasitas memori yang dibutuhkan. Sebenarnya sudah direkomendsikan oleh si Virtual Mesin, namun disarankan untuk mengisi 1024 MB keatas. Setelah itu klik Next.

![VB_02](/images/VB_02-1024x576.png)


4. Pada Kotak dialog _Hard Drive_ pilih Create a virtual Hard drive now. Kemudian klik _Create._

![VB_03](/images/VB_03-1024x576.png)


5. Pada Kotak Dialog _Hard drive_ file type pilih _VDI (VirtualBox Disk Image)_ Kemudian klik Next.

6. Pada Kotak dialog _Storage_ on physical hard drive pilih _Dynamically allocated_. Kemudian klik Next.

7. Pada Kotak Dialog _File location and Size_ tentukan lokasi penyimpanan data Jika partisi telah siap, dan ukuran memori penyimpanan _hard disk_. Kemudain klik _Create._

![VB_04](/images/VB_04-1024x576.png)

8. Kemudian masukan file ISO Proxmox kedalam virtual box, lalu klik _Start_.

![VB_05](/images/VB_05-1024x576.png)


9. Yap proses intallasi pun dimulai, di layar _boot loader_ tekan saja enter untuk melanjutkan.

![1](/images/1.jpeg)


10. Kemudian pilih _Agree_ di layar lisensi.

![2](/images/2-1024x768.jpeg)


11. Pada tahap ini pastikan kembali target _harddisk_ yang akan digunakan. Klik Next untuk melanjutkan instalasi Proxmox VE.

![3](/images/3-1024x768.jpeg)


12. Di layar pengaruran _Location and Time Zone_, pilih Indonesia dan zona waktu yang sesuai. Klik Next untuk melanjutkan instalasi Proxmox VE.

![4](/images/4-1024x768.jpeg)


13. Selanjutnya tentukan kata sandi dan surel untuk pengguna root yang nantinya akan digunakan untuk mengatur server virtualisasi Proxmox VE ini.

![5](/images/5-1024x768.jpeg)


14. Kemudian lakukan pengaturan nama _host, alamat IP, default gateway, dan DNS_ untuk server Proxmox VE.

15. Tunggu hingga proses Instalasi Proxmox VE selesai. Di akhir instalasi instalasi klik _Reboot_ untuk masuk ke sistem Proxmox VE yang baru saja diinstall.

* * *

**Refrensi: **http://erela19.blogspot.com | http://ilmukomputer.com
