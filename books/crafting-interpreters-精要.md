# Crafting Interpreters（精要）

> 原书：Crafting Interpreters（Robert Nystrom，全书开源）。主题：从零实现两套解释器，理解语言实现。

## 两条实现线
- **jlox（Part II，Java）**：树遍历解释器，重概念与正确性
- **clox（Part III，C）**：字节码虚拟机，重性能与底层表示

## 内容地图
### A Tree-Walk Interpreter（jlox）
- 扫描（lexing）→ 语法（表达式/语句）→ AST
- 递归下降解析、优先级
- 求值、语句与状态、作用域/环境
- 控制流（if/while/for）、函数、闭包
- 解析时/运行时变量解析、类与继承（OOP）

### A Bytecode Virtual Machine（clox）
- 字节码块与反汇编、虚拟机执行循环
- 值表示、字符串、哈希表
- 全局/局部变量、跳转控制流
- 函数调用/调用帧、闭包与 upvalue
- 垃圾回收（mark-sweep）、类/实例/方法/优化

## 速记
- 前端共性：源码 → token → 语法结构 → 语义（作用域/类型/绑定）。
- jlox 看“语言是什么”，clox 看“语言怎么高效跑”。

<div align="right"><sub>作者：wuming ｜ 2026-12-30</sub></div>
