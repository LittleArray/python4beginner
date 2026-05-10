
---

## 第十一步：guess_number.py

### 11.1 新建文件

1. 在VSCode左边文件列表，点 `新建文件` 图标（📄+）
2. 输入 `guess_number.py`，回车

---

### 11.2 输入下面这段代码

```python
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
```

---

### 11.3 运行，一行一行看效果

**第一部分：定义函数**

```python
def get_random_number():
    """生成一个1到10之间的随机数"""
    return random.randint(1, 10)
```

**解释**：
- `def` = define（定义），用来创建函数
- `get_random_number` = 函数的名字（可以随便起，但要见名知意）
- `()` = 括号，里面放参数（这个函数没有参数，所以是空的）
- `:` = 冒号，下面缩进的是函数体
- `return` = 把结果传回去。调用这个函数的人会拿到 `return` 后面的值

**怎么用**：
```python
secret = get_random_number()  # secret 拿到的是随机数，比如 7
```

---

```python
def check_guess(guess_num, secret_num):
    """
    检查猜的数字对不对
    参数：
        guess_num: 用户猜的数字
        secret_num: 正确答案
    返回值：
        0: 猜对了
        1: 猜大了
        -1: 猜小了
    """
    if guess_num == secret_num:
        return 0
    elif guess_num > secret_num:
        return 1
    else:
        return -1
```

**解释**：
- `(guess_num, secret_num)` = 这个函数需要两个参数（输入）
- 调用时必须传两个数进去：`check_guess(5, 7)`
- `return 0` / `return 1` / `return -1` = 根据情况返回不同结果

**怎么用**：
```python
result = check_guess(5, 7)  # result 拿到的是 -1（因为5小于7）
if result == 0:
    print("猜对了")
```

---

```python
def play_game(secret_num):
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
```

**解释**：
- `def play_game(secret_num):` = 参数是正确答案
- 函数内部调用了 `check_guess()`（函数里面调另一个函数）
- `return guess_count` = 猜了多少次，作为结果传回去

**怎么用**：
```python
times = play_game(7)  # 玩游戏，正确答案是7，返回猜的次数
print("你猜了" + str(times) + "次")
```

---

**第二部分：随机数版本（用函数）**

```python
secret = get_random_number()   # 生成随机数，比如 5
times = play_game(secret)      # 用5作为答案去玩
print("你一共猜了" + str(times) + "次")
```

**运行演示**：
```
猜数字游戏！1到10之间
你猜是几？3
猜小了
你猜是几？7
猜大了
你猜是几？5
恭喜！猜对了！
你一共猜了3次
游戏结束
```

每次运行答案都不一样（因为用了随机数）。

---

### 11.4 函数的三个核心概念

| 概念 | 什么意思 | 这个例子里的体现 |
|-----|---------|----------------|
| 参数 | 传进函数的东西（输入） | `secret_num`、`guess_num` |
| 返回值 | 函数传出来的东西（输出） | `return 0`、`return guess_count` |
| 调用 | 使用函数 | `get_random_number()`、`play_game(5)` |

**类比**：函数像一个榨汁机
- 参数 = 放进去的水果（输入）
- 返回值 = 流出来的果汁（输出）
- 调用 = 按开关让它工作

---

### 11.5 为什么要用函数

| 不用函数 | 用函数 |
|---------|--------|
| 代码全部堆在一起 | 按功能拆分，清晰 |
| 想改规则要到处找 | 只改一个函数就行 |
| 没法复用 | 可以多次调用同一个函数 |
| 测试困难 | 可以单独测试每个函数 |

**例子**：以后想做一个“猜字母”游戏
- 不用函数：重新写一遍所有代码
- 用函数：只改 `get_random_number()` 让它返回字母，`check_guess()` 稍微改一下，`play_game()` 完全不用动

---

### 11.6 手动输入测试（不用随机数）

如果你想固定答案测试（比如始终用5），临时改成：

```python
# 注释掉随机数版本，用这个手动版本
secret = 5
times = play_game(secret)
print("你一共猜了" + str(times) + "次")
print("游戏结束")
```

---

### 11.7 常见错误

| 你写的 | 报错 | 原因 | 怎么改 |
|-------|------|------|--------|
| `def get_random_number()` 后面忘了冒号 | `SyntaxError` | 漏了 `:` | `def get_random_number():` |
| `return` 写成了 `return` 正确但没缩进 | `IndentationError` | `return` 要在函数内部 | 缩进4个空格 |
| 调用函数忘了括号：`secret = get_random_number` | 不报错但 `secret` 是一个函数 | 没加括号没有执行 | `secret = get_random_number()` |
| `check_guess(5)` 只传了一个参数 | `TypeError` | 定义了2个参数但只传了1个 | `check_guess(5, 7)` |
| `play_game()` 里没有 `return` | 调用后拿到 `None` | 函数默认返回 `None` | 加上 `return guess_count` |

---

### 11.8 自己试试

| 挑战 | 修改哪里 | 预期结果 |
|-----|---------|---------|
| 把数字范围改成1-100 | `random.randint(1, 10)` 改成 `random.randint(1, 100)` | 猜1-100之间的数 |
| 增加一个“最多猜5次”的限制 | 在 `play_game()` 里加判断，超过5次就 `break` | 猜5次没中就结束 |
| 加一个难度选择 | 在 `play_game()` 之前让用户输入难度（1简单/2中等/3困难），不同难度不同范围 | 范围分别为1-10、1-50、1-100 |
| 把 `check_guess()` 的返回值改成 `"correct"`/`"high"`/`"low"` | 把 `return 0/1/-1` 改成 `return "correct"` 等 | 返回值变成文本 |

---

### 11.9 完整运行示例

```
猜数字游戏！1到10之间
你猜是几？5
猜小了
你猜是几？8
猜大了
你猜是几？7
恭喜！猜对了！
你一共猜了3次
游戏结束

=== 程序入口 ===
直接运行 guess_number.py 时会看到上面的游戏

--- 函数解释 ---
get_random_number(): 生成随机数，用return把结果传回来
check_guess(): 比较两个数字，用return返回0/1/-1
play_game(): 运行完整游戏，用return返回猜的次数
```

---

### 11.10 你已经学会了

✅ 定义函数（`def`）  
✅ 参数（函数需要什么输入）  
✅ 返回值（函数输出什么）  
✅ 函数之间互相调用  
✅ `if __name__ == "__main__"` 程序入口  
✅ `import random` 导入系统模块  

---