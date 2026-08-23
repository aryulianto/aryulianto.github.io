---
title: "Grep Volume ID OpenStack"
date: 2018-05-31T13:47:58+07:00
tags:
  - Cinder
  - OpenSource
  - OpenStack
  - Volume
categories:
  - Linux
  - OpenStack
description: "List Volume ID di Satu Project List Volume ID di Banyak Project Sekian. :)"
---

List Volume ID di Satu Project

```bash
openstack volume list -f value --project user | awk '{print $1}'
```

List Volume ID di Banyak Project

```bash
while read X; do openstack volume list -f value --project $X; done < file.csv | awk '{print $1}'
```

Sekian. :)
