# xv6 Book（精要）

> 原书：xv6: a simple, Unix-like teaching operating system（MIT 6.S081 配套）。主题：用一个可读的小内核讲清 OS 机制。

## xv6 是什么
- RISC-V 上的类 Unix 教学内核，代码量小，可完整读完。
- 用户态：简单 shell/工具；内核态：进程、内存、文件系统、驱动。

## 内容地图
- **OS interfaces**：Unix 抽象（进程、文件、管道）与系统调用
- **OS organization**：隔离、内核态/用户态、宏内核结构
- **Page tables**：RISC-V 页表、地址空间布局、`satp`
- **Traps and system calls**：trap 流程、`ecall`、trampoline/trapframe
- **Interrupts and device drivers**：PLIC/CLINT、UART、virtio disk
- **Locking**：spinlock/sleeplock、死锁与顺序
- **Scheduling**：进程状态、`swtch` 上下文切换、调度循环
- **Sleep and wakeup**：协调原语、lost wakeup 问题
- **File system**：buffer cache、log（崩溃恢复）、inode、目录、路径名
- **Concurrency revisited**：并发模式与风险

## 速记
- 读法：章节 ↔ 对应源码文件（`proc.c`/`vm.c`/`trap.c`/`fs.c`…）。
- 关键链路：`user -> ecall -> trap -> syscall -> return`；`fork/exec/sbrk`；块 I/O 到日志文件系统。

<div align="right"><sub>作者：wuming ｜ 2026-12-30</sub></div>
