# Linux Insides（精要）

> 原书：0xAX/linux-insides（在线，持续更新）。主题：Linux 内核内部原理。

## 怎么读
- 按启动流程往下读最顺：Booting → Initialization → Interrupts → Syscalls → 其余子系统。
- 配合源码（内核版本随书更新）边看边搜符号。

## 内容地图
- **Booting**：从加电到内核
  - BIOS/UEFI 引导、引导扇区
  - bootloader 到内核实模式/保护模式/长模式切换
  - 内核解压与早期入口（`startup_64` 等）
- **Initialization**：内核初始化
  - 早期页表、中断/异常早期设置
  - `start_kernel()` 主线：各子系统初始化顺序
- **Interrupts**：中断与异常
  - IDT、IRQ、trap gate
  - 中断处理流程、softirq/tasklet/workqueue
- **System calls**：系统调用
  - syscall 指令路径、syscall table
  - vDSO/vsyscall
- **Timers and time management**：时钟源、jiffies、tick
- **Synchronization primitives**：spinlock、mutex、semaphore、RCU 等
- **Memory management**：memblock、伙伴系统、slab/slub、页表与地址空间
- **Concepts**：per-CPU、cpumask、initcall 等通用机制
- **DataStructures**：内核常用数据结构（list、rbtree、radix/xarray 等）

## 速记
- 主线：`boot -> start_kernel -> 子系统 -> syscall/irq 驱动运行时`。
- 看不懂时先抓三样：入口函数、关键结构体、调用链。

<div align="right"><sub>作者：wuming ｜ 2026-12-30</sub></div>
