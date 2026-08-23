---
title: "Membuat Container di Proxmox VE"
date: 2015-02-23T22:30:27+07:00
tags:
  - Linux
  - OpenSource
  - Proxmox
  - Virtualisasi
categories:
  - Linux
description: "Pastikan kita sudah punya template container OpenVZ, jika belum punya bisa dicari dan unduh di 2. Jika sudah unduh atau memiliki template OpenVZ si"
---

1. Pastikan kita sudah punya _template_ container OpenVZ, jika belum punya bisa dicari dan unduh di <http://openvz.org/Download/template/precreated>

2. Jika sudah unduh atau memiliki _template_ OpenVZ simpan filenya di folder

```
/var/lib/vz/template/cache
```

3. Sekarang masuk ke webpanel proxmox, masukan <https://ip_proxmox:8006> pada browser kesayangan anda. port 8006 merupakan port standar webpanel proxmox.

4. Selanjutnya masuk dengan memasukan nama pengguna dan kata sandi anda.

5. Setelah masuk ke webpanel proxmox, klik _“Create CT”_ di pojok kanan atas untuk membuat _container_ _baru,_ isikan hostname dan kata sandi sesuai dengan yang diinginkan, jika sudah klik Next.

![](/images/OVZ_1-1024x576.png)


6. Selanjutnya pilih _template_ yang tadi sudah disalin di langkah ke-2 klik Next.

![OVZ_2](/images/OVZ_2-1024x576.png)


7. Konfigurasi jumlah _memory (MB), swap (MB), disk size (GB)_ dan _CPU_ sesuai kebutuhan. klik Next.

8. Selanjutnya konfigurasi _Network_ sesuai kebutuhan. klik Next

![OVZ_3](/images/OVZ_3-1024x576.png)


9. Lalu konfigurasikan _DNS_ (_Domain Name Service)_ klik Next.

![OVZ_4](/images/OVZ_4-1024x576.png)


10. Pastikan kembali semua konfigurasi di tab _Confirm_, jika sudah benar dan yakin klik Finish. Jika muncul keluaran **TASK OK** maka proses berhasil.

11. Jika sudah berhasil klik kanan _container_ yang baru kita buat, lalu klik _Start
_ dan _container_ siap untuk digunakan.

* * *

**Refrensi**: https://sdmokonote.wordpress.com/2015/02/12/memasang-container-openvz-di-proxmox/
