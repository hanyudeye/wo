# OSTEP Projects（精要）

> 配套：OSTEP 的编程项目集。目标：把 OS 概念落到代码。

## 项目地图（按主题）
- **初始/工具**：Unix utilities（wcat/wgrep/wzip/wunzip）、reverse 等，熟悉 C 与系统调用
- **进程/调度**
  - `initial-xv6`：搭 xv6 环境
  - `scheduling-xv6-lottery`：在 xv6 实现彩票调度
  - `shell`：实现简易 Unix shell（fork/exec/pipe/重定向）
- **内存**
  - `vm-xv6-intro`：xv6 虚拟内存相关
  - `malloc`：实现简易内存分配器（free list/合并等）
- **并发**
  - `concurrency-xv6-threads`：xv6 内核线程支持
  - `concurrency-mapreduce`：并发 MapReduce
  - `concurrency-webserver`：多线程 Web 服务器
- **持久化/文件系统**
  - `filesystems-checker`：文件系统一致性检查器
  - `filesystems-distributed`：分布式文件系统基础

## 怎么用
- 先读对应 OSTEP 章节，再做项目；每个项目 README 有测试方法。
- 重点不是通过测试，而是看清：接口、边界、失败路径。

<div align="right"><sub>作者：wuming ｜ 2026-12-30</sub></div>
