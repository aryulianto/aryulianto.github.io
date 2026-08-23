---
title: "Enable IP Forwarding"
date: 2016-09-11T13:46:58+07:00
tags:
  - forwarding
  - ip
categories:
  - Linux
description: "Check if IP Forwarding is enabled ? if you see the value 0 this was Disable . Edit from 0 to 1 for Enable with the command below Load Restart the netw"
---

Check if IP Forwarding is enabled ?

```
cat /proc/sys/net/ipv4/ip_forward
```

if you see the value 0 this was _Disable_.
Edit from 0 to 1 for _Enable_ with the command below

```bash
echo 1 > /proc/sys/net/ipv4/ip_forward
```

Load

```
sysctl -f
```

Restart the network service

```
service network restart
```
