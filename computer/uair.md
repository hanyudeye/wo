# uair（Linux 番茄钟）

极简 CLI 番茄钟：时间输出到 stdout，到点执行命令（可播放音乐/发通知），适合状态栏或终端。

## 安装

```bash
# Arch
yay -S uair
# 或
cargo install uair
```

## 配置

`~/.config/uair/uair.toml`（也可用 `-c` 指定）：

```toml
[defaults]
format = "{state}{name}: {time}\n"

[[sessions]]
id = "work"
name = "工作"
duration = "25m"
command = "mpv --no-video --really-quiet ~/Music/alert.mp3 && notify-send '番茄钟' '工作结束，休息一下'"

[[sessions]]
id = "rest"
name = "休息"
duration = "5m"
command = "mpv --no-video --really-quiet ~/Music/alert.mp3 && notify-send '番茄钟' '休息结束，继续工作'"
```

- `command`：会话结束时执行；不需要通知可去掉 `notify-send`。
- `autostart = true` 可让某段自动开始；未设置 `id` 时默认用会话索引。

## 运行与控制

```bash
uair                  # 启动（默认暂停，读取默认配置）
uairctl toggle        # 开始/暂停
uairctl next          # 下一段
uairctl prev          # 上一段
uairctl jump work     # 跳到指定 id
uairctl listen        # 持续输出状态（给 waybar/polybar）
```

## 音乐提醒

- mp3：`mpv --no-video --really-quiet ~/Music/alert.mp3`
- wav：`paplay ~/Music/alert.wav` 或 `ffplay -nodisp -autoexit ~/Music/alert.wav`
- 临时一次性：`sleep 25m && mpv --no-video ~/Music/alert.mp3`

<div align="right"><sub>作者：wuming ｜ 2026-12-23</sub></div>
