---
title: "Force Delete Cinder Volume OpenStack"
date: 2018-03-30T07:46:35+07:00
tags:
  - Cinder
  - OpenStack
categories:
  - Linux
  - OpenStack
description: ""
---

```bash
[root@controller~]# cinder list
```

```bash
[root@controller~]# cinder reset-state --state available $VOLUME_UUID
```

```bash
[root@controller~]# cinder reset-state --attach-status detached $VOLUME_UUID
```

```bash
[root@controller~]# cinder delete $VOLUME_UUID
```

```bash
[root@controller~]# mysql -u root -p
```

```bash
mysql> use cinder;
```

```
mysql>update volumes set attach_status='detached',status='available' where id ='$VOLUME_UUID';
```

```bash
[root@controller~]# cinder delete $VOLUME_UUID
```

```
mysql>update volumes set deleted=1,status='deleted',deleted_at=now(),updated_at=now() where deleted=0 and id='$VOLUME_UUID';
```
