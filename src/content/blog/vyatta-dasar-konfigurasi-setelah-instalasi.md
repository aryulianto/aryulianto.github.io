---
title: "Vyatta – Dasar Konfigurasi setelah instalasi"
date: 2015-03-15T18:56:18+07:00
tags:
  - Linux
  - OpenSource
  - Router
  - Vyatta
categories:
  - Linux
description: "Setelah memulai mesin Vyatta. kalian harus login terlebih dahulu, isikan nama pengguna dengan vyatta dan vyatta juga untuk kata sandinya. berikut ini"
---

Setelah memulai mesin [Vyatta](http://www.brocade.com/launch/vyatta/). kalian harus login terlebih dahulu, isikan nama pengguna dengan **_vyatta_** dan **_vyatta _**juga untuk kata sandinya. berikut ini adalah skenario topologi yang akan kita buat


![Diagram1](/images/Diagram1.png)


 Pertama-tama ketikan perintah dibawah ini untuk memasang

```
$ install image
```

<details>
<summary>FYI Vyatta Command Mode:</summary>

    1) Operational mode ($)
 Mode operasional menyediakan akses ke perintah yang berkaitan dengan menunjukkan, jelas, mengaktifkan atau menonaktifkan debugging, serta perintah untuk mengkonfigurasi pengaturan terminal, memuat dan menyimpan konfigurasi, dan me-restart sistem.


      2) Configuration mode (#)
 Mode konfigurasi menyediakan akses ke perintah untuk membuat, mengubah, menghapus, melakukan dan menunjukkan informasi konfigurasi, serta perintah untuk menavigasi melalui hirarki konfigurasi.

</details>


 1. Membuat user baru dengan hak admin, hal ini wajib dilakuin karena semua default login vyatta sama, caranya masuk mode configurasi lalu :


```bash
# set system login user "namauser" authentication plaintext-password "password"
# set system login user "namauseryangtadi" level admin
# commit
```


 Verifikasi user baru yang tadi telah dibuat


```bash
# show system login user "usernameyangtadi"
```


      ![Vy_2](/images/Vy_2.png)
 Reboot lalu login dengan user yang baru, selanjutnya hapus user default vyatta nya


```bash
# delete system login user vyatta
# commit
# save
```


      ![Vy_3](/images/Vy_3.png)
 2. Setting host name, nama host name default untuk perangkat Vyatta adalah vyatta. Gunakan perintah berikut untuk mengubah nama host name.


```
# set system host-name "namahostname"
# commit
# save
```


 **PS**: _nama hostname akan terganti saat anda reboot dan login kembali_


      3. Untuk melihat antarmuka pada Vyatta gunakan perintah


```
$ show interfaces
```


      ![Vy_8](/images/Vy_8.png)
 4. Konfigurasi ip DHCP pada eth0


```
# set interfaces ethernet eth0 address dhcp
# commit
# save
```


      ![Vy_6](/images/Vy_6.png)
 5. Konfigurasi ip STATIC pada eth1


```
# set interfaces ethernet eth1 address "ipaddress/prefix"
# commit
# save
```


      ![Vy_7](/images/Vy_7.png)
 6. Mengaktifkan akses SSH
 Sebelum mengizinkan akses SSH, kita harus mengaktifkan layanan SSH pada sistem vyatta. Kita juga bisa mengubah port SSH (default adalah 22) untuk alasan tertentu 😀


```bash
# set service ssh
# set service ssh port "noport"
# commit
# save
```


      ![Vy_9](/images/Vy_9.png)


      7. Uji Coba dari klien


      Linux : buka terminal (bukan terminal bis lho ya :p) lalu ketikan perintah


```
ssh -l ary 10.69.69.1 -p 6969
ssh -l "namauser" "iprouter" -p "port"
```


      ![RHEL](/images/RHEL_2-1024x768.png)


      Windows : Buka [Putty](http://www.chiark.greenend.org.uk/~sgtatham/putty/download.html), yang belum punya bisa download [disini](http://www.chiark.greenend.org.uk/~sgtatham/putty/download.html)masukan IP Router dan sesuaikan Portnya lalu klik Open


      lalu masukan password dan kalian sudah berhasil ssh ke vyatta


      ![Vy_12](/images/Vy_12.png)


---


      **Refrensi:** Vyatta/VyOS Fundamental by. [Syah Dwi Phihatmoko](https://twitter.com/sdmoko)at <http://lokan.btech.co.id> | <https://rbgeek.wordpress.com/2013/05/06/vyatta-basic-configuration-after-installation/>
