---
title: "Mengamankan SSH dengan Google Authenticator – openSUSE Leap 15"
date: 2019-01-12T21:15:00+07:00
tags:
  - Leap
  - Linux
  - MFA
  - openSUSE
  - SSH
categories:
  - Linux
description: "Bagi saya, akses SSH ke Jump server, Jump host atau Jumpbox menggunakan Public Key adalah mandatori, kali ini saya akan menambahkan Multi factor Authe"
---

Bagi saya, akses SSH ke _Jump server, Jump host_ atau _Jumpbox_ menggunakan _Public Key _adalah mandatori, kali ini saya akan menambahkan _Multi-factor Authentication_ (MFA) untuk akses SSH ke _Jump server_ saya. Berikut langkah-langkahnya:

1. Pasang Repositori

```bash
zypper addrepo https://download.opensuse.org/repositories/security/openSUSE_Leap_15.0/security.repo
zypper refresh
```

2. Pasang paket Google Authenticator

```bash
zypper install -y pam-google-authenticator
```

3. Jalankan Google Authenticator

```
google-authenticator
```

![](/images/google-auth-768x347.png)


Scan barcode atau masukan **Your new secret key** ke aplikasi [Google Authenticator](https://play.google.com/store/apps/details?id=com.google.android.apps.authenticator2&hl=en)

![](/images/google-auth-apps-1024x491.png)


4. Sunting berkas Konfigurasi SSH

```bash
vim /etc/ssh/sshd_config

ChallengeResponseAuthentication yes
AuthenticationMethods publickey,keyboard-interactive
```

5. _Disable_ common-auth dan tambahkan auth google

```bash
vim /etc/pam.d/sshd

#@include common-auth
auth required pam_google_authenticator.so
```

6. Muat ulang layanan SSH

```bash
systemctl restart sshd
systemctl status sshd
```

7. Ujicoba SSH ke Jump server

```
ssh -l ary gateway.aryulianto.com -p2222
Authenticated with partial success.
Verification code:
```

Sekarang kalian akan dimintai kode Google Authenticator setiap kali Anda mencoba masuk melalui SSH.

**Sekian dan Terima kasih**
