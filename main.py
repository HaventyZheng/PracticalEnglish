import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
import requests
import io
import random
from pygame import mixer

# 初始化pygame mixer
mixer.init()


class WordLearner:
    def __init__(self, root, words):
        self.root = root
        self.words = words
        self.current_index = 0

        # 设置窗口大小和位置
        window_width = 500
        window_height = 450
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # 主框架，用于居中所有组件
        main_frame = tk.Frame(root)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

        # 显示剩余单词数量的标签
        self.remaining_label = tk.Label(main_frame, text=f"剩余单词数量：{len(self.words)}", font=("Arial", 12))
        self.remaining_label.pack(pady=10)

        # 单词显示标签
        self.word_label = tk.Label(main_frame, text="", font=("Arial", 24), height=2, wraplength=400)
        self.word_label.pack(pady=20)

        # 添加文本框（在播放读音按钮上面）
        text_frame = tk.Frame(main_frame)
        text_frame.pack(pady=5,fill=tk.X)

        self.text_box = tk.Entry(text_frame,width=30,font=("Arial", 12))
        self.text_box.pack(pady=5)

        # 确保文本框可以接收焦点和输入
        self.text_box.config(state=tk.NORMAL)  # 确保文本框处于可编辑状态

        # 按钮框架，用于放置按钮
        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=10)

        self.pronounce_button = tk.Button(button_frame, text="播放读音", command=self.play_pronunciation,
                                          width=10, height=1, font=("Arial", 10))
        self.pronounce_button.pack(side=tk.LEFT, padx=5)

        self.show_english_button = tk.Button(button_frame, text="显示英文", command=self.show_english,
                                             width=10, height=1, font=("Arial", 10))
        self.show_english_button.pack(side=tk.LEFT, padx=5)

        self.show_chinese_button = tk.Button(button_frame, text="显示中文", command=self.show_chinese,
                                             width=10, height=1, font=("Arial", 10))
        self.show_chinese_button.pack(side=tk.LEFT, padx=5)

        self.add_back_list = tk.Button(button_frame, text="稍后重学", command=self.add_back_word,
                                             width=10, height=1, font=("Arial", 10))
        self.add_back_list.pack(side=tk.LEFT, padx=5)

        self.next_button = tk.Button(main_frame, text="下一页", command=self.next_word,
                                     width=15, height=1, font=("Arial", 12))
        self.next_button.pack(pady=20)

        self.update_word()

    def update_word(self):
        if self.current_index < len(self.words):
            self.current_word = self.words[self.current_index]
            self.word_label.config(text="")
            # 更新剩余单词数量
            self.remaining_label.config(text=f"剩余单词数量：{len(self.words) - self.current_index}")
        else:
            messagebox.showinfo("完成", "所有单词学习完毕！")
            self.root.quit()

    def add_back_word(self):
        if self.current_index < len(self.words):
            self.current_word = self.words[self.current_index]
            words.append({"english": self.current_word["english"],
                          "chinese": self.current_word["chinese"]})
            # 更新剩余单词数量
            self.remaining_label.config(text=f"剩余单词数量：{len(self.words) - self.current_index}")
        else:
            messagebox.showinfo("完成", "所有单词学习完毕！")
            self.root.quit()

    def play_pronunciation(self):
        word = self.current_word["english"]
        url = f"http://dict.youdao.com/dictvoice?audio={word}&type=2"
        try:
            response = requests.get(url)
            audio_data = io.BytesIO(response.content)
            mixer.music.load(audio_data)
            mixer.music.play()
        except Exception as e:
            messagebox.showerror("错误", f"无法播放发音: {e}")

    def show_english(self):
        self.word_label.config(text=self.current_word["english"])

    def show_chinese(self):
        self.word_label.config(text=self.current_word["chinese"])

    def next_word(self):
        self.current_index += 1
        self.update_word()
        self.play_pronunciation()


def load_words_from_file(file_path):
    """从指定txt文件中读取单词"""
    words = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
            for line in lines:
                line = line.strip()
                if line:  # 忽略空行
                    try:
                        english, chinese = line.split(maxsplit=1)  # 按空格分割英文和汉译
                        words.append({"english": english, "chinese": chinese})
                    except ValueError:
                        messagebox.showerror("文件格式错误", f"文件格式错误：{line}\n请确保每行格式为：英文 汉译")
                        return []
        return words
    except Exception as e:
        messagebox.showerror("文件读取错误", f"无法读取文件：{e}")
        return []


def select_file(root):
    """让用户选择txt文件"""
    file_path = filedialog.askopenfilename(
        title="选择单词文件",
        filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
    )
    if not file_path:
        messagebox.showinfo("提示", "未选择文件，程序退出。")
        root.quit()
        return None
    return file_path


if __name__ == "__main__":
    root = tk.Tk()
    root.title("单词学习")

    # 让用户选择txt文件
    file_path = select_file(root)
    if file_path:
        # 从文件中加载单词
        words = load_words_from_file(file_path)
        if words:
            # 打乱单词顺序
            random.shuffle(words)
            app = WordLearner(root, words)
            root.mainloop()