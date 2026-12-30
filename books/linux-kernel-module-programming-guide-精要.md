# Linux Kernel Module Programming Guide（精要）

> 原书：sysprog21/lkmpg。主题：Linux 内核模块（LKM）编程入门到实作。

## 核心概念
- 内核模块：可动态加载/卸载的内核代码（`.ko`），用于驱动、文件系统等。
- 运行在内核态，无用户态保护；bug 易 panic。

## 内容地图
- **Hello World**：`module_init/module_exit`、`printk`、`insmod/rmmod/lsmod/modinfo`
- **构建**：Kbuild/Makefile，`make -C /lib/modules/$(uname -r)/build M=$PWD`
- **模块参数**：`module_param`，加载时传参
- **字符设备驱动**：注册设备号、`file_operations`（open/read/write/release）、`copy_to/from_user`
- **procfs/sysfs**：向用户态暴露信息与接口
- **并发与同步**：竞态、mutex/spinlock、原子操作
- **定时与中断**：timer、tasklet、workqueue、IRQ 处理
- **内存**：`kmalloc/vmalloc`、内核栈限制
- **调试**：`dmesg`、`pr_*`、ftrace/kprobes（进阶）

## 最小骨架
```c
#include <linux/module.h>
static int __init hello_init(void){ pr_info("hi\n"); return 0; }
static void __exit hello_exit(void){ pr_info("bye\n"); }
module_init(hello_init); module_exit(hello_exit);
MODULE_LICENSE("GPL");
```

## 速记
- 用户态 ↔ 内核态边界：系统调用/设备文件；数据传输用 `copy_*_user`。
- 先能编译加载，再谈并发与性能。

<div align="right"><sub>作者：wuming ｜ 2026-12-30</sub></div>
