---
title: "Proxmox VE : ALERT /dev/disk/by-uuid does not exist"
date: 2015-05-25T11:53:09+07:00
tags:
  - Linux
  - OpenSource
  - Proxmox
  - Virtualisasi
categories:
  - Linux
description: "Okeh, setelah tanya sana sini di google akhirnya nemu juga orang yg ngalamin hal yang sama. 1. Saya langsung segera membuat bootable usb dengan isi GP"
---

```
ALERT! /dev/disk/by-uuid/32629f4d-4bd3-41df-b3d6-deac7c677311 does not exist.
Dropping to a shell!
```

![Kode_Kesalahan_1](/images/Kode_Kesalahan_1-1024x575.jpg)

Okeh, setelah tanya sana sini di google akhirnya nemu juga orang yg ngalamin hal yang sama.

1. Saya langsung segera membuat bootable usb dengan isi [GParted](http://gparted.org/) filenya yang hanya 227 MB tak butuh waktu lama untuk saya [unduh](http://softlayer-sng.dl.sourceforge.net/project/gparted/gparted-live-stable/0.22.0-1/gparted-live-0.22.0-1-amd64.isohttp://) dan buatkan bootablenya (ingat pilih yang x64 karena saya menghabiskan waktu 1 jam karena salah unduh)

2. Kaitkan /dev/sda1 (partisi / boot dari instalasi Proxmox) ke /mnt

```bash
mount /dev/sda1 /mnt
```

3. Cek file device.map dan grub.cfg

```
cat /mnt/grub/device.map
cat /mnt/grub/grub.cfg
```

![Kode_Kesalahan_2](/images/Kode_Kesalahan_2-e1432489632936-1024x256.jpg)


4. Selanjutnya Mari kita memeriksa UUID dari partisi root. Pertama mengaktifkan kelompok volume PvE:

```
vgchange -ay pve
 3 logical volume(s) in volume group "pve" now active
```

5. Dimana titik LV root ?

```
ls -l /dev/mapper | grep pve-root
lrwxrwxrwx 1 root root 7 Feb  2 09:06 pve-root -> ../dm-1
```

6. Lihat UUID dari / dev / dm-1:

```
ls -l /dev/disk/by-uuid | grep dm-1
lrwxrwxrwx 1 root root 10 Feb  2 09:06 32629f4d-4bd3-41df-b3d6-deac7c67731
```

7. Lepaskan kaitan dan kaitkan lagi seperti kode dibawah

```bash
umount /mnt

mount /dev/mapper/pve-root /mnt
mount /dev/sda1 /mnt/boot
mount --bind /dev /mnt/dev
mount --bind /proc /mnt/proc
mount --bind /sys /mnt/sys
```

8. Change root untuk masuk kedalam system Proxmox

```
 chroot /mnt
```

9. lalu Update grub

```
update-grub
```

10. Jika menemukan kode kesalahan

```
/usr/sbin/grub-probe: error: Couldn't find PV pv1. Check your device.map.
```

Ubah file /mnt/grub/device.map menjadi (hd01) /dev/sda1

```bash
nano /mnt/grub/device.map
(hd01) /dev/sda1
```

11. Vgdisplay tidak menunjukkan apa-apa. sebelum mengaktifkan VG PvE lagi:

```
vgchange -ay pve
  3 logical volume(s) in volume group "pve" now active

pvdisplay
--- Physical volume ---
PV Name        /dev/sda2
VG Name        pve
[...]
PV UUID        1YMsls-ycW4-aqWL-MEsC-EOFM-VVyI-4UrgFY
[...]
```

12. Jalankan update-grub lagi

```
update-grub
```

13. Saat update-grub system tidak memunculkan pesan kesalahan. Mari kita periksa kembali isi dari device.map dan grub.cfg :

```
cat /boot/grub/device.map
(hd0) /dev/sda1
cat /boot/grub/grub.cfg
```

14. Jika sudah benar, mari kita reboot dan lihat hasilnya. yeay mesin kembali berjalan tanpa kode kesalahan dan sedang memeriksa media penyimpanan tunggu sampai selesai dan mesin sudah kembali normal.
![Kode_Kesalahan_3](/images/Kode_Kesalahan_3-1024x575.jpg)


* * *

Refrensi: <http://www.claudiokuenzler.com/blog/442/grub2-boot-issue-error-alert-dev-disk-by-uuid-does-not-exist#.VWQI22F1i-k>
