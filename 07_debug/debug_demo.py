"""
Debug调试演示
学会看懂报错信息、处理错误、调试代码
"""

import sys
import traceback

# ========== 第一部分：最常见的6种错误 ==========

def demo_syntax_error():
    """语法错误：代码写错了，Python看不懂"""
    print("\n=== 错误1：SyntaxError（语法错误）===")
    print("下面的代码会报错：")
    print('    if True')
    print('        print("hello")')
    print("")
    print("❌ 错误信息：SyntaxError: invalid syntax")
    print("✅ 原因：if 语句后面缺了冒号 :")
    print("✅ 解决：if True:")
    print("")
    print("💡 语法错误是最容易发现的，VSCode会在你写代码时用红色波浪线标出来")

def demo_zero_division_error():
    """除零错误：除以0"""
    print("\n=== 错误2：ZeroDivisionError（除零错误）===")
    print("下面的代码会报错：")
    print('    result = 10 / 0')
    print("")
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        print(f"❌ 错误信息：{type(e).__name__}: {e}")
    print("✅ 原因：不能除以0")
    print("✅ 解决：检查除数是否为0，或者用if判断")

def demo_name_error():
    """名称错误：变量没定义"""
    print("\n=== 错误3：NameError（名称错误）===")
    print("下面的代码会报错：")
    print('    print(age)')
    print("")
    try:
        print(age)
    except NameError as e:
        print(f"❌ 错误信息：{type(e).__name__}: {e}")
    print("✅ 原因：变量 age 没有定义")
    print("✅ 解决：先定义变量，或者检查变量名是否拼写错误")

def demo_type_error():
    """类型错误：不同类型不能混用"""
    print("\n=== 错误4：TypeError（类型错误）===")
    print("下面的代码会报错：")
    print('    result = "1" + 1')
    print("")
    try:
        result = "1" + 1
    except TypeError as e:
        print(f"❌ 错误信息：{type(e).__name__}: {e}")
    print("✅ 原因：字符串和数字不能直接相加")
    print("✅ 解决：把数字转成字符串 str(1)，或者把字符串转成数字 int('1')")

def demo_index_error():
    """索引错误：列表越界"""
    print("\n=== 错误5：IndexError（索引错误）===")
    print("下面的代码会报错：")
    print('    fruits = ["苹果", "香蕉"]')
    print('    print(fruits[2])')
    print("")
    try:
        fruits = ["苹果", "香蕉"]
        print(fruits[2])
    except IndexError as e:
        print(f"❌ 错误信息：{type(e).__name__}: {e}")
    print("✅ 原因：列表只有2个元素，索引0和1，没有索引2")
    print("✅ 解决：检查索引是否超出范围，用 len(fruits) 获取长度")

def demo_key_error():
    """键错误：字典键不存在"""
    print("\n=== 错误6：KeyError（键错误）===")
    print("下面的代码会报错：")
    print('    person = {"name": "小明"}')
    print('    print(person["age"])')
    print("")
    try:
        person = {"name": "小明"}
        print(person["age"])
    except KeyError as e:
        print(f"❌ 错误信息：{type(e).__name__}: {e}")
    print("✅ 原因：字典里没有 age 这个键")
    print("✅ 解决：用 person.get('age') 代替，或者先判断键是否存在")


# ========== 第二部分：try-except 错误处理 ==========

def try_except_basic():
    """基础 try-except 用法"""
    print("\n=== try-except 基础用法 ===")
    
    print("【结构】")
    print("try:")
    print("    # 可能出错的代码")
    print("except 错误类型:")
    print("    # 出错后执行的代码")
    
    print("\n【示例】")
    try:
        num = int(input("请输入一个数字："))
        result = 100 / num
        print(f"100 ÷ {num} = {result}")
    except ValueError:
        print("❌ 你输入的不是数字！")
    except ZeroDivisionError:
        print("❌ 不能除以0！")
    except Exception as e:
        print(f"❌ 其他错误：{e}")
    
    print("\n✅ try-except 让程序不会因为一个错误就崩溃")

def try_except_else_finally():
    """try-except-else-finally 完整用法"""
    print("\n=== try-except-else-finally 完整用法 ===")
    
    print("【结构】")
    print("try:")
    print("    # 可能出错的代码")
    print("except:")
    print("    # 出错时执行")
    print("else:")
    print("    # 没出错时执行")
    print("finally:")
    print("    # 不管出不出错都执行")
    
    print("\n【示例】")
    try:
        num = int(input("请输入一个数字："))
        result = 100 / num
    except ZeroDivisionError:
        print("❌ 不能除以0")
    except ValueError:
        print("❌ 请输入数字")
    else:
        print(f"✅ 计算成功：{result}")
    finally:
        print("📌 finally：无论如何都会执行这行")
    
    print("\n💡 finally 适合放关闭文件、关闭数据库连接等清理操作")

def safe_file_read():
    """安全地读取文件"""
    print("\n=== 安全读取文件 ===")
    
    filename = "不存在的文件.txt"
    print(f"尝试读取：{filename}")
    
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
            print(content)
    except FileNotFoundError:
        print(f"❌ 文件 {filename} 不存在")
        print("✅ 可以先创建文件，或者检查文件名是否正确")
    except PermissionError:
        print(f"❌ 没有权限读取 {filename}")
    except Exception as e:
        print(f"❌ 其他错误：{e}")


# ========== 第三部分：主动抛出错误 ==========

def validate_age(age):
    """
    验证年龄
    如果年龄不合理，主动抛出错误
    """
    if not isinstance(age, int):
        raise TypeError("年龄必须是数字")
    if age < 0:
        raise ValueError("年龄不能为负数")
    if age > 150:
        raise ValueError("年龄不能超过150岁")
    return f"年龄 {age} 是有效的"

def demo_raise_error():
    """演示主动抛出错误"""
    print("\n=== 主动抛出错误 raise ===")
    
    print("【用法】raise 错误类型('错误信息')")
    
    print("\n【示例】")
    try:
        result = validate_age(-5)
        print(result)
    except ValueError as e:
        print(f"❌ {e}")
    
    try:
        result = validate_age(200)
        print(result)
    except ValueError as e:
        print(f"❌ {e}")
    
    try:
        result = validate_age(25)
        print(f"✅ {result}")
    except ValueError as e:
        print(f"❌ {e}")
    
    print("\n✅ raise 用于：")
    print("   1. 函数参数不合法时主动报错")
    print("   2. 告诉调用者发生了什么问题")


# ========== 第四部分：获取完整的错误信息 ==========

def get_full_error_info():
    """获取完整的错误堆栈"""
    print("\n=== 获取完整错误信息 ===")
    
    def deep_function():
        """深层函数，演示错误堆栈"""
        return 1 / 0
    
    def middle_function():
        """中间函数"""
        return deep_function()
    
    def top_function():
        """顶层函数"""
        return middle_function()
    
    print("【用 traceback 模块获取完整堆栈】")
    try:
        top_function()
    except ZeroDivisionError:
        print("❌ 发生了错误：")
        print("=" * 40)
        traceback.print_exc()
        print("=" * 40)
    
    print("\n【用 sys.exc_info() 获取详细信息】")
    try:
        top_function()
    except ZeroDivisionError:
        exc_type, exc_value, exc_traceback = sys.exc_info()
        print(f"错误类型：{exc_type.__name__}")
        print(f"错误信息：{exc_value}")
        print(f"错误发生在：{exc_traceback.tb_frame.f_code.co_filename}")
        print(f"第几行：{exc_traceback.tb_lineno}")


# ========== 第五部分：VSCode调试技巧 ==========

def debug_tips():
    """VSCode调试技巧"""
    print("\n=== VSCode调试技巧 ===")
    
    print("【1. 设置断点】")
    print("   点击行号左边，出现红点")
    print("   程序运行到红点会暂停")
    
    print("\n【2. 启动调试】")
    print("   按 F5")
    print("   或者点左边第4个图标（运行和调试）→ 运行和调试")
    
    print("\n【3. 调试控制】")
    print("   F5：继续运行")
    print("   F10：单步执行（不进入函数）")
    print("   F11：单步执行（进入函数）")
    print("   Shift+F11：跳出当前函数")
    print("   鼠标悬停在变量上：查看变量的值")
    
    print("\n【4. 监视变量】")
    print("   在WATCH窗口可以添加要监视的变量")
    
    print("\n【5. 调试控制台】")
    print("   可以在暂停时执行Python代码，测试变量")

def debug_example():
    """调试示例函数"""
    print("\n=== 调试示例 ===")
    print("可以在下面设置断点，按F5调试")
    
    numbers = [1, 2, 3, 4, 5]
    total = 0
    
    for i, num in enumerate(numbers):
        total = total + num
        print(f"第{i+1}次：加 {num} 后等于 {total}")
    
    average = total / len(numbers)
    print(f"总和：{total}，平均：{average}")
    
    return average


# ========== 第六部分：错误信息阅读指南 ==========

def how_to_read_error():
    """教小白看懂错误信息"""
    print("\n=== 如何看懂错误信息 ===")
    
    error_example = """
Traceback (most recent call last):
  File "/path/to/test.py", line 10, in <module>
    result = 10 / 0
ZeroDivisionError: division by zero
"""
    print("【错误信息示例】")
    print(error_example)
    
    print("【三段式结构】")
    print("┌─────────────────────────────────────────────────────────┐")
    print("│ 第一部分：错误位置                                        │")
    print("│ File \"/path/to/test.py\", line 10, in <module>           │")
    print("│   ↓               ↓        ↓                             │")
    print("│   哪个文件       第几行    在什么函数里                    │")
    print("├─────────────────────────────────────────────────────────┤")
    print("│ 第二部分：出错的代码                                      │")
    print("│     result = 10 / 0                                      │")
    print("├─────────────────────────────────────────────────────────┤")
    print("│ 第三部分：错误类型和原因                                  │")
    print("│ ZeroDivisionError: division by zero                      │")
    print("│   ↓                   ↓                                  │")
    print("│   错误类型            具体原因                            │")
    print("└─────────────────────────────────────────────────────────┘")
    
    print("\n【阅读顺序】")
    print("1️⃣ 先看最后一行 → 知道是什么错误")
    print("2️⃣ 看第一行 → 知道哪个文件哪一行")
    print("3️⃣ 看中间 → 看看那行代码写了啥")
    print("4️⃣ 复制最后一行 → 去百度/Google搜索")


# ========== 程序入口 ==========

if __name__ == "__main__":
    print("=" * 50)
    print("Debug调试教程")
    print("=" * 50)
    
    # 选择演示模式
    print("\n请选择演示内容：")
    print("1. 常见错误类型")
    print("2. try-except 错误处理")
    print("3. 主动抛出错误 raise")
    print("4. 完整错误信息")
    print("5. 调试技巧")
    print("6. 如何看懂错误信息")
    print("7. 全部演示")
    
    choice = input("\n请输入数字选择（1-7）：")
    
    if choice == "1":
        demo_syntax_error()
        demo_zero_division_error()
        demo_name_error()
        demo_type_error()
        demo_index_error()
        demo_key_error()
    elif choice == "2":
        try_except_basic()
    elif choice == "3":
        demo_raise_error()
    elif choice == "4":
        get_full_error_info()
    elif choice == "5":
        debug_tips()
        debug_example()
    elif choice == "6":
        how_to_read_error()
    elif choice == "7":
        demo_syntax_error()
        demo_zero_division_error()
        demo_name_error()
        demo_type_error()
        demo_index_error()
        demo_key_error()
        try_except_basic()
        try_except_else_finally()
        safe_file_read()
        demo_raise_error()
        get_full_error_info()
        debug_tips()
        how_to_read_error()
        print("\n" + "=" * 50)
        print("调试示例（可以在这里设断点按F5调试）")
        print("=" * 50)
        debug_example()
    else:
        print("输入无效，运行全部演示")
        debug_example()
    
    print("\n" + "=" * 50)
    print("Debug要点总结")
    print("=" * 50)
    print("✅ 遇到报错：先看最后一行（错误类型），再看第一行（位置）")
    print("✅ 语法错误：VSCode会红色波浪线标出来")
    print("✅ 运行时错误：用 try-except 捕获处理")
    print("✅ 主动报错：用 raise")
    print("✅ 调试：设断点 + F5 + F10/F11")
    print("✅ 复制错误信息去搜索，90%的问题都能解决")