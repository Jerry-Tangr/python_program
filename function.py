import os
import tkinter.messagebox as messagebox
# 导入GUI库 tkinter，简写为tk
import tkinter as tk
# 导入托盘图标库
import pystray
# 导入托盘菜单项
from pystray import MenuItem as item
# 导入图片处理库，用来做托盘图标
from PIL import Image
from datetime import datetime
import pyautogui
import threading

DATA_FILE = os.path.join(os.path.dirname(__file__), "data_score.txt")


def time_get():
    return datetime.now().strftime("%Y-%m-%d")


def ensure_data_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, mode='w', encoding='utf-8'):
            pass


def file_write(score):
    try:
        value = int(score)
    except ValueError:
        return False

    ensure_data_file()
    with open(DATA_FILE, mode='a', encoding='utf-8') as f:
        f.write(f"{value:+d}\n")
    return True


def file_read():
    ensure_data_file()
    with open(DATA_FILE, mode='r', encoding='utf-8') as f:
        return f.read()


def date_add():
    today = time_get()
    ensure_data_file()
    for line in file_read().splitlines():
        if line.strip() == today:
            return
    with open(DATA_FILE, mode='a', encoding='utf-8') as f:
        f.write(f"{today}\n")


def summery_get(date=None):
    if date is None:
        date = time_get()

    total = 0
    in_section = False
    ensure_data_file()
    with open(DATA_FILE, mode='r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line == date:
                in_section = True
                continue
            if in_section:
                if line.startswith(("+", "-")):
                    try:
                        total += int(line)
                    except ValueError:
                        pass
                    continue
                break
    return total

def show_records():
    res = pyautogui.confirm(text="查询模式", title="Records", buttons=["Today", "By Date"])
    if res == "Today":
        show_today_records()
    elif res == "By Date":
        date = pyautogui.prompt(text="请输入日期（格式：YYYY-MM-DD）", title="查询记录")
        if date:
            result = show_records_by_date(date)
            messagebox.showinfo("查询结果", result)


def show_records_by_date(date):
    ensure_data_file()
    with open(DATA_FILE, mode='r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    section = []
    in_section = False
    for line in lines:
        if not in_section and line == date:
            in_section = True
            continue
        if in_section:
            if line.startswith(("+", "-")):
                section.append(line)
            else:
                break

    if not section:
        return f"❌ 未找到 {date} 的记录。"

    total = sum(int(line) for line in section)
    details = "\n".join(section)
    return f"{date} 记录：\n{details}\n\n总计: {total}"

def show_today_records():
    today = time_get()
    result = show_records_by_date(today)
    messagebox.showinfo("Today's Records", result)



# ------------------- 6. 托盘功能（之前的逻辑） -------------------
def hide_window(root):
    # 隐藏窗口
    root.withdraw(root)


def show_window(root):
    # 显示窗口
    root.deiconify()


def quit_app(root):
    # 退出程序
    icon.stop()
    root.quit()


def create_tray_icon(root):
    # 创建一个蓝色图标
    img=Image.new('RGB', (64, 64), color='#2196F3')

    # 托盘菜单
    menu=(
        item('显示窗口', show_window),
        item('隐藏窗口', hide_window),
        item('A new day', function.date_add),
        item('退出', quit_app)
    )

    global icon
    icon=pystray.Icon("Python托盘", img, "带输入框的托盘程序", menu)
    icon.run_detached()



    
# ------------------- 5. 按钮功能：获取输入并显示 -------------------
def show_input_info(input_entry,result_label):
    # 获取输入框里的内容
    user_input = input_entry.get().strip()

    if user_input == "":
        result_label.config(text="⚠️ 请输入内容！", fg="red")
        return

    if not user_input.lstrip("+-").isdigit():
        result_label.config(text="⚠️ 请输入整数分数！", fg="red")
        return

    file_write(user_input)
    result_label.config(text=f"输入成功\n✅ 目前分数和为{function.summery_get()}", fg="green")
    input_entry.delete(0, tk.END)  # 清空输入框



def score_record():
    # ------------------- 1. 创建主窗口 -------------------
    # Tk是一个类，这里创建一个窗口实例，名字叫root
    root=tk.Tk()
    # 窗口标题
    root.title("分数记录器")
    # 窗口大小
    root.geometry("450x250")

    # ------------------- 2. 提示语（标签） -------------------
    # 创建一个文字标签，显示提示语
    tip_label = tk.Label(
        root,  # 放在主窗口
        text="这次的分数是……",  # 提示文字
        font=("微软雅黑", 12)  # 字体大小
    )
    # 把标签放到窗口上，加一点间距
    tip_label.pack(pady=15)

    # ------------------- 3. 输入框 -------------------
    # 创建一个输入框，可以输入文字
    input_entry=tk.Entry(
        root,  # 放在主窗口
        font=("微软雅黑", 12),  # 字体
        width=30  # 输入框宽度
    )
    # 放到窗口，间距
    input_entry.pack(pady=5)

    # ------------------- 4. 显示结果的标签 -------------------
    # 用来显示返回的信息
    result_label=tk.Label(
        root,
        text="目前你的分数和为：",
        font=("微软雅黑", 11),
        fg="blue"  # 蓝色文字
    )
    result_label.pack(pady=15)


    # 创建按钮
    button_frame = tk.Frame(root)
    button_frame.pack(pady=5)

    submit_btn = tk.Button(
        button_frame,
        text="Sum up",
        font=("微软雅黑", 11),
        command=show_input_info
    )
    submit_btn.pack(side='left', padx=5)

    # 绑定 Enter 键到 Sum up 按钮功能
    root.bind('<Return>', lambda event: show_input_info())

    submit_btn_02 = tk.Button(
        button_frame,
        text="Show today's records",
        font=("微软雅黑", 11),
        command=show_today_records
    )
    submit_btn_02.pack(side='left', padx=5)
    print("窗口和按钮已创建，正在运行程序...")

    # 点右上角关闭时，最小化到托盘
    root.protocol('WM_DELETE_WINDOW', hide_window)

    # 启动托盘
    create_tray_icon()

    # 启动窗口循环
    root.mainloop()

    # 在程序开始时添加当天日期到数据文件
    date_add()

#--------------------补充逻辑--------------------------------
# 两个选择，一个是记录当天分数，另一个是查询历史分数记录

def initial_choice():
    choice = pyautogui.confirm(title="分数记录器", text="请选择一个操作：", buttons=["记录当天分数", "查询历史分数记录", "退出"])
    if choice == "记录当天分数":
        score_record  # 继续执行后续的GUI程序   
    elif choice == "查询历史分数记录":
        threading.Thread(target=show_records()) # 显示历史分数记录
        # 返回初始界面，让用户选择操作
        initial_choice()    
    elif choice == "退出":
        exit()  # 退出程序