"""
for循环演示
让程序重复做一件事
"""

# ========== 第一部分：基础for循环 ==========

# 最简单的for循环：重复3次
print("=== 重复打印 ===")
for i in range(3):
    print("我爱编程")

# 看看i是什么
print("\n=== 变量i的值 ===")
for i in range(5):
    print("第" + str(i) + "次")

# range(起点, 终点, 步长)
print("\n=== 从1到5 ===")
for i in range(1, 6):
    print(i)

print("\n=== 步长为2 ===")
for i in range(0, 10, 2):
    print(i)

# 循环列表
print("\n=== 循环列表 ===")
fruits = ["苹果", "香蕉", "橙子"]
for f in fruits:
    print("我喜欢吃" + f)


# ========== 第二部分：循环 + if ==========

# 找出1-10中的偶数
print("\n=== 找出1-10中的偶数 ===")
for i in range(1, 11):
    if i % 2 == 0:  # % 是取余数，i除以2余数为0说明是偶数
        print(str(i) + "是偶数")

# 累加求和
print("\n=== 1加到100 ===")
total = 0
for i in range(1, 101):
    total = total + i
print("1+2+...+100 = " + str(total))


# ========== 第三部分：猜数字游戏（改进版，用循环可以重复猜）==========

print("\n=== 猜数字游戏（改进版：可以重复猜直到猜对）===")

secret = 5
guess_count = 0  # 记录猜的次数

while True:  # 无限循环，直到猜对才break
    guess = input("猜一个数字（1-10）：")
    guess_num = int(guess)
    guess_count = guess_count + 1
    
    if guess_num == secret:
        print("恭喜！猜对了！")
        print("你一共猜了" + str(guess_count) + "次")
        break  # 猜对了，跳出循环
    elif guess_num > secret:
        print("猜大了，再试试")
    else:
        print("猜小了，再试试")

print("游戏结束")


# ========== 第四部分：程序入口 ==========

if __name__ == "__main__":
    print("\n=== 这是程序入口 ===")
    print("直接运行 for_demo.py 时会看到这段话")
    print("for循环适合做：")
    print("1. 重复做某件事N次")
    print("2. 遍历列表中的每一项")
    print("3. 累加求和、找最大值等")