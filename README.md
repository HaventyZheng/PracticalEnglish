# PracticalEnglish — 单词学习工具

本项目是一个基于 Tkinter 的简洁单词学习小程序，支持从本地 txt 文件加载单词、随机顺序学习、在线发音（有道词典语音）、以及“稍后重学”等功能。

## 功能
- **文件选择**: 启动后选择包含单词的 txt 文件
- **随机学习**: 加载后随机打乱单词顺序
- **在线发音**: 使用有道词典接口播放当前英文单词发音
- **显示切换**: 随时显示英文或中文释义
- **稍后重学**: 将当前单词追加到列表末尾，稍后再遇到
- **进度提示**: 显示剩余单词数量
- **拼写草稿文本框**: 主界面中部提供一个可编辑文本框，方便你在揭示答案前进行拼写练习，或在展示英文/中文后进行自我核对。该文本框仅作为个人草稿与核对辅助，不会参与判分或影响学习进度。

## 运行环境
- **操作系统**: Windows 10/11（其它系统通常也可运行）
- **Python**: 3.8 及以上
- **依赖库**:
  - tkinter（Python 自带）
  - pygame（用于音频播放）
  - requests（用于网络请求）

## 安装
在命令提示符或 PowerShell 中执行：
```bash
py -m pip install --upgrade pip
py -m pip install pygame requests
```
若使用 `python` 命令：
```bash
python -m pip install --upgrade pip
python -m pip install pygame requests
```

## 启动
在项目根目录执行：
```bash
py main.py
```
或：
```bash
python main.py
```
启动后会弹出文件选择对话框，请选择你的单词 txt 文件。

## 单词文件格式
- 每行一条目，使用“空格”分隔英文与中文释义
- 英文部分必须是一个不包含空格的连续字符串（当前实现不支持英文短语中带空格）
- 示例：
```text
apple 苹果
important 重要的
computer 计算机
```
不合法示例（会被判为格式错误或拆分异常）：
```text
take off 脱下      # 英文包含空格（不支持）
```

## 使用说明
- **拼写草稿文本框**
  - 位置：主界面按钮区域上方的单行输入框
  - 用途：在显示答案前先自行拼写；或在“显示英文/中文”后进行对照核对
  - 不影响逻辑：不会自动判对错、不会影响进度；随时可清空重写
- **播放读音**: 点击“播放读音”播放当前英文单词的语音
- **显示英文**: 显示当前条目的英文
- **显示中文**: 显示当前条目的中文释义
- **稍后重学**: 将当前单词追加到队列末尾，学习完后会再次出现
- **下一页**: 切换到下一个单词，并自动播放其读音
- 窗口顶部显示“剩余单词数量”以便掌握进度

## 网络与语音说明
- 发音来源：`http://dict.youdao.com/dictvoice`（有道词典语音接口）
- 播放发音需要可用的网络连接

## 常见问题
- **无法播放发音**
  - 检查网络是否可用
  - 确认已安装 `pygame`，并且程序启动时未报错
  - 某些防火墙/安全软件可能拦截了外部请求
- **文件格式错误**
  - 确认每行只有两部分：英文（无空格）+ 空格 + 中文释义
  - 去除空行、多余空格或制表符
- **窗口未弹出/闪退**
  - 在命令行中运行查看报错信息
  - 确认 Python 版本与依赖安装无误

## 可选：打包为可执行文件（Windows）
可使用 PyInstaller 进行打包：
```bash
py -m pip install pyinstaller
py -m PyInstaller --noconsole --onefile --name PracticalEnglish main.py
```
生成的可执行文件位于 `dist/PracticalEnglish.exe`。

文件目录中PracticalEnglish.exe可供直接下载使用

## 目录结构
```text
PracticalEnglish/
  ├─ main.py                 # 程序入口
  ├─ README.md               # 使用说明
  └─ PracticalEnglish.spec   # 打包后生成
```

