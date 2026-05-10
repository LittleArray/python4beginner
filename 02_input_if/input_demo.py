# input() 获取用户输入

# 基础用法
name = input("你叫什么名字？")
print("你好，" + name)

# 注意：input返回的是字符串
age_str = input("你几岁？")
print(type(age_str))  # 打印出来是 <class 'str'>

# 如果需要数字，用 int() 转换
age = int(age_str)
print("明年你就" + str(age + 1) + "岁了")

# 试试：改成 float() 接收小数