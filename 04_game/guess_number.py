"""
猜数字游戏
用函数把游戏逻辑包装起来
"""

import random

# ========== 第一部分：定义函数 ==========

def get_random_number():
    """生成一个1到10之间的随机数"""
    return random.randint(1, 10)

def check_guess(guess_num, secret_num):
    """
    检查猜的数字对不对
    参数：
        guess_num: 用户猜的数字
        secret_num: 正确答案
    返回值：
        1: 猜对了
        -1: 猜小了
        1: 猜大了
    """
    if guess_num == secret_num:
        return 0
    elif guess_num > secret_num:
        return 1
    else:
        return -1

def play_game(secret_num):
    """
    玩一局游戏
    参数：
        secret_num: 正确答案
    返回值：
        猜了多少次
    """
    guess_count = 0
    
    while True:
        guess = input("你猜是几？")
        guess_num = int(guess)
        guess_count = guess_count + 1
        
        result = check_guess(guess_num, secret_num)
        
        if result == 0:
            print("恭喜！猜对了！")
            break
        elif result == 1:
            print("猜大了")
        else:
            print("猜小了")
    
    return guess_count


# ========== 第二部分：随机数版本（用函数）==========

print("猜数字游戏！1到10之间")

# 生成随机数作为答案
secret = get_random_number()

# 玩游戏，并记录猜的次数
times = play_game(secret)

print("你一共猜了" + str(times) + "次")
print("游戏结束")


# ========== 第三部分：程序入口 ==========

if __name__ == "__main__":
    print("\n=== 程序入口 ===")
    print("直接运行 guess_number.py 时会看到上面的游戏")
    print("\n--- 函数解释 ---")
    print("get_random_number(): 生成随机数，用return把结果传回来")
    print("check_guess(): 比较两个数字，用return返回0/1/-1")
    print("play_game(): 运行完整游戏，用return返回猜的次数")