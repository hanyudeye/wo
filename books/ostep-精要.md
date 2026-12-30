# OSTEP（精要）

> 原书：Operating Systems: Three Easy Pieces（Remzi & Andrea）。免费在线。主题：操作系统三大块——虚拟化、并发、持久化。

## 三个 Easy Pieces
- **Virtualization（虚拟化）**：CPU/内存的抽象
- **Concurrency（并发）**：多线程与同步
- **Persistence（持久化）**：磁盘/文件系统

## 内容地图
### 虚拟化
- 进程：进程 API（fork/exec/wait）、受限直接执行、上下文切换
- CPU 调度：FIFO/SJF/STCF/RR、MLFQ、多核调度
- 地址空间：地址转换、分段、分页、TLB
- 虚拟内存：页替换策略、swap、thrashing

### 并发
- 线程：线程 API、共享地址空间
- 锁：互斥、实现（TAS/CAS）、自旋/睡眠锁
- 条件变量、信号量
- 常见并发 bug：死锁、竞态、原子性/顺序违反

### 持久化
- I/O 设备、磁盘调度
- RAID
- 文件系统：inode、目录、崩溃一致性（fsck/journaling）
- LFS、SSD、分布式基础（部分章节）

## 速记
- 每章结构：机制（how）+ 策略（which）+ 权衡（trade-off）。
- 配合 ostep-projects 动手：写 shell、调度器、allocator、文件系统。

<div align="right"><sub>作者：wuming ｜ 2026-12-30</sub></div>
