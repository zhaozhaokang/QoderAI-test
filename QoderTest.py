import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
from PIL import Image, ImageTk
import os
import requests
import io


class LotteryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("抽奖游戏")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # 奖品池
        self.prizes = [
            {"name": "一等奖：iPhone 15 Pro", "image_url": "https://via.placeholder.com/100x100/FFD700/000000?text=iPhone"},
            {"name": "二等奖：iPad Air", "image_url": "https://via.placeholder.com/100x100/4169E1/FFFFFF?text=iPad"},
            {"name": "三等奖：AirPods Pro", "image_url": "https://via.placeholder.com/100x100/32CD32/000000?text=AirPods"},
            {"name": "四等奖：Apple Watch", "image_url": "https://via.placeholder.com/100x100/FF6347/FFFFFF?text=Watch"},
            {"name": "五等奖：Beats耳机", "image_url": "https://via.placeholder.com/100x100/9370DB/FFFFFF?text=Beats"},
            {"name": "六等奖：小米手环", "image_url": "https://via.placeholder.com/100x100/FFA500/000000?text=手环"},
            {"name": "七等奖：充电宝", "image_url": "https://via.placeholder.com/100x100/20B2AA/FFFFFF?text=充电宝"},
            {"name": "八等奖：数据线", "image_url": "https://via.placeholder.com/100x100/708090/FFFFFF?text=数据线"},
            {"name": "九等奖：手机支架", "image_url": "https://via.placeholder.com/100x100/FF4500/FFFFFF?text=支架"},
            {"name": "十等奖：贴膜", "image_url": "https://via.placeholder.com/100x100/87CEEB/000000?text=贴膜"}
        ]
        
        # 已抽取的奖品列表
        self.drawn_prizes = []
        
        # 奖品图片缓存
        self.prize_images = {}
        
        self.load_prize_images()
        self.setup_ui()
    
    def load_prize_images(self):
        # 加载奖品图片
        for i, prize in enumerate(self.prizes):
            try:
                # 使用占位符图片URL
                response = requests.get(prize["image_url"])
                image_data = Image.open(io.BytesIO(response.content))
                image_data = image_data.resize((60, 60), Image.LANCZOS)
                self.prize_images[i] = ImageTk.PhotoImage(image_data)
            except:
                # 如果无法加载网络图片，创建一个占位图片
                image_data = Image.new("RGB", (60, 60), (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
                self.prize_images[i] = ImageTk.PhotoImage(image_data)
    
    def setup_ui(self):
        # 标题
        title_label = tk.Label(self.root, text="🎉 幸运大抽奖 🎉", font=("Arial", 28, "bold"), fg="#FF6B6B", bg="#f0f0f0")
        title_label.pack(pady=20)
        
        # 抽奖区域
        lottery_frame = tk.Frame(self.root, bg="#f0f0f0")
        lottery_frame.pack(pady=10)
        
        # 抽奖按钮
        self.draw_button = tk.Button(
            lottery_frame, 
            text="开始抽奖", 
            font=("Arial", 18, "bold"), 
            bg="#FFD700", 
            fg="black",
            width=15,
            height=2,
            command=self.draw_lottery,
            relief="raised",
            bd=3
        )
        self.draw_button.pack(pady=20)
        
        # 当前奖品显示
        current_prize_frame = tk.Frame(self.root, bg="#f0f0f0")
        current_prize_frame.pack(pady=10)
        
        tk.Label(current_prize_frame, text="当前奖品:", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#4ECDC4").pack()
        
        # 创建一个框架来显示当前奖品图片
        self.current_prize_image_label = tk.Label(current_prize_frame, bg="white", width=80, height=80)
        self.current_prize_image_label.pack(pady=5)
        
        self.current_prize_label = tk.Label(current_prize_frame, text="点击按钮开始抽奖", font=("Arial", 14), bg="#f0f0f0", fg="#666666")
        self.current_prize_label.pack()
        
        # 抽奖结果显示区域
        result_frame = tk.Frame(self.root, bg="#f0f0f0")
        result_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(result_frame, text="抽奖历史:", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#45B7D1").pack(anchor="w")
        
        # 创建文本框和滚动条
        text_frame = tk.Frame(result_frame, bg="#f0f0f0")
        text_frame.pack(fill="both", expand=True)
        
        self.result_text = tk.Text(text_frame, height=8, font=("Arial", 12), bg="white", fg="black", relief="sunken", bd=2)
        scrollbar = tk.Scrollbar(text_frame, orient="vertical", command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        self.result_text.pack(side="left", fill="both", expand=True, padx=(0, 5))
        scrollbar.pack(side="right", fill="y")
        
        # 奖品池显示
        prizes_frame = tk.Frame(self.root, bg="#f0f0f0")
        prizes_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(prizes_frame, text="奖品池:", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#96CEB4").pack(anchor="w")
        
        # 创建奖品池画布
        prizes_canvas = tk.Canvas(prizes_frame, height=100, bg="white", relief="sunken", bd=2)
        prizes_scrollbar = tk.Scrollbar(prizes_frame, orient="horizontal", command=prizes_canvas.xview)
        prizes_canvas.configure(xscrollcommand=prizes_scrollbar.set)
        
        # 创建内部框架放置奖品
        inner_frame = tk.Frame(prizes_canvas, bg="white")
        prizes_canvas.create_window((0, 0), window=inner_frame, anchor="nw")
        
        # 显示奖品图片和名称
        for i, prize in enumerate(self.prizes):
            prize_frame = tk.Frame(inner_frame, bg="white", relief="raised", bd=1)
            prize_frame.pack(side="left", padx=5, pady=5)
            
            # 奖品图片
            img_label = tk.Label(prize_frame, image=self.prize_images[i], bg="white")
            img_label.pack(pady=(5, 0))
            
            # 奖品名称
            name_label = tk.Label(prize_frame, text=prize["name"], font=("Arial", 9), bg="white", wraplength=100)
            name_label.pack(pady=(5, 5))
        
        prizes_canvas.pack(fill="x", padx=(0, 5), pady=(0, 5))
        prizes_scrollbar.pack(fill="x")
        
        # 更新画布滚动区域
        inner_frame.update_idletasks()
        prizes_canvas.configure(scrollregion=prizes_canvas.bbox("all"))
        
        # 重置按钮
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=10)
        
        reset_button = tk.Button(
            button_frame, 
            text="重置抽奖", 
            font=("Arial", 12), 
            bg="#98D8C8", 
            fg="white",
            width=10,
            command=self.reset_lottery,
            relief="raised",
            bd=2
        )
        reset_button.pack(side="left", padx=10)
        
        exit_button = tk.Button(
            button_frame, 
            text="退出游戏", 
            font=("Arial", 12), 
            bg="#F7DC6F", 
            fg="white",
            width=10,
            command=self.root.quit,
            relief="raised",
            bd=2
        )
        exit_button.pack(side="left", padx=10)
        
        # 显示剩余奖品数量
        self.remaining_label = tk.Label(self.root, text=f"剩余奖品数量: {len(self.prizes)}", font=("Arial", 14), bg="#f0f0f0", fg="#6A89CC")
        self.remaining_label.pack(pady=5)
    
    def draw_lottery(self):
        # 检查是否还有奖品可抽
        remaining_prizes = [p for p in self.prizes if p not in self.drawn_prizes]
        
        if not remaining_prizes:
            messagebox.showinfo("抽奖结束", "所有奖品已抽取完毕！")
            return
        
        # 模拟抽奖动画效果
        self.draw_button.config(state="disabled", text="抽奖中...")
        
        # 动画效果 - 随机显示几个奖品
        for i in range(15):
            random_prize = random.choice(remaining_prizes)
            random_index = next((idx for idx, p in enumerate(self.prizes) if p["name"] == random_prize["name"]), 0)
            
            self.current_prize_image_label.config(image=self.prize_images[random_index])
            self.current_prize_label.config(text=random_prize["name"], fg="#FF6B6B")
            
            self.root.update()
            time.sleep(0.1)
        
        # 最终抽取奖品
        final_prize = random.choice(remaining_prizes)
        final_index = next((idx for idx, p in enumerate(self.prizes) if p["name"] == final_prize["name"]), 0)
        
        self.drawn_prizes.append(final_prize)
        
        # 更新当前奖品显示
        self.current_prize_image_label.config(image=self.prize_images[final_index])
        self.current_prize_label.config(text=f"🎉 恭喜抽中: {final_prize['name']}", fg="#FF6B6B")
        
        # 显示结果到历史记录
        self.result_text.insert("1.0", f"第{len(self.drawn_prizes)}. {final_prize['name']}\n")
        
        # 更新剩余奖品数量
        remaining_count = len(remaining_prizes) - 1
        self.remaining_label.config(text=f"剩余奖品数量: {remaining_count}")
        
        # 恢复按钮状态
        self.draw_button.config(state="normal", text="开始抽奖")
    
    def reset_lottery(self):
        # 重置抽奖状态
        self.drawn_prizes = []
        self.result_text.delete(1.0, "end")
        self.current_prize_image_label.config(image="")
        self.current_prize_label.config(text="点击按钮开始抽奖", fg="#666666")
        self.remaining_label.config(text=f"剩余奖品数量: {len(self.prizes)}")

def main():
    root = tk.Tk()
    game = LotteryGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()