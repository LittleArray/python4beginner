"""
if判断演示
让程序根据不同条件做不同的事
"""

# ========== 第一部分：基础if判断 ==========

# 最简单的if
score = 55

if score >= 60:
    print("及格了！")

# if-else：二选一
age = 17

if age >= 18:
    print("成年了，可以考驾照")
else:
    print("未成年，不能考驾照")

# if-elif-else：多选一
score = 66

if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")


# ========== 第二部分：input + if（让程序和你互动）==========

print("\n=== 猜数字游戏（简单版）===")

# 固定答案
secret = 5

# 让用户输入
guess = input("猜一个数字（1-10）：")
guess_num = int(guess)  # 转成数字

# 判断
if guess_num == secret:
    print("恭喜！猜对了！")
elif guess_num > secret:
    print("猜大了")
else:
    print("猜小了")

print("游戏结束")


# ========== 第三部分：程序入口（__main__）==========
# 这行代码的意思是：只有直接运行这个文件时，下面的代码才会执行
# 如果别人把这个文件当作模块导入，下面的代码不会运行
if __name__ == "__main__":
    print("\n=== 这是程序入口 ===")
    print("直接运行 if_demo.py 时会看到这段话")
    print("如果别人用 import if_demo 导入，这段话不会出现")
    
    # 你可以在这里调用上面的函数
    # 但目前我们还没学函数，先放个打印
    print("程序运行完毕")
