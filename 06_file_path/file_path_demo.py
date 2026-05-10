"""
文件路径演示
理解相对路径、绝对路径、以及如何正确找到文件
"""

import os
from pathlib import Path

# ========== 第一部分：理解当前工作目录 ==========

def show_current_working_directory():
    """显示当前工作目录"""
    print("=== 当前工作目录（Current Working Directory）===")
    cwd = os.getcwd()  # get current working directory
    print("Python认为你现在在：" + cwd)
    print("")
    print("⚠️ 重要：相对路径是相对于【当前工作目录】，不是相对于代码文件的位置")
    print("   当前工作目录 = VSCode打开的文件夹根目录")

def show_code_location():
    """显示代码文件所在位置"""
    print("\n=== 代码文件所在位置 ===")
    print("当前代码文件位置：" + __file__)
    print("当前代码所在文件夹：" + os.path.dirname(__file__))
    print("")
    print("✅ __file__ 是Python内置变量，指向当前文件的位置")
    print("   用 os.path.dirname(__file__) 可以拿到文件夹路径")


# ========== 第二部分：为什么直接写文件名会报错 ==========

def demo_wrong_path():
    """演示错误：直接写文件名"""
    print("\n=== 错误演示：直接写 data/sample.txt ===")
    print("下面这行代码会报错 FileNotFoundError：")
    print('with open("data/sample.txt") as f:')
    print('    print(f.read())')
    print("")
    print("原因：当前工作目录可能不是代码文件所在目录")
    print("解决方法：用 __file__ 构造绝对路径")


# ========== 第三部分：正确方法1：用 os.path ==========

def read_file_os_path():
    """用 os.path 构造正确路径"""
    print("\n=== 正确方法1：os.path.dirname(__file__) ===")
    
    # 获取当前代码文件所在的文件夹
    current_dir = os.path.dirname(__file__)
    print("当前代码文件夹：" + current_dir)
    
    # 拼接出 data/sample.txt 的完整路径
    file_path = os.path.join(current_dir, "data", "sample.txt")
    print("完整路径：" + file_path)
    
    # 读取文件
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        print("\n文件内容：")
        print(content)


# ========== 第四部分：正确方法2：用 pathlib（推荐）==========

def read_file_pathlib():
    """用 pathlib 构造正确路径"""
    print("\n=== 正确方法2：pathlib（推荐方式）===")
    
    # Path(__file__) 把当前文件路径转成Path对象
    # .parent 表示上一层文件夹
    file_path = Path(__file__).parent / "data" / "sample.txt"
    print("完整路径：" + str(file_path))
    
    # pathlib 可以直接用 read_text()
    content = file_path.read_text(encoding="utf-8")
    print("\n文件内容：")
    print(content)
    
    print("\n✅ pathlib 的优点：")
    print("   1. 不用记 os.path.join 这种函数")
    print("   2. 用 / 拼接路径，和写文件路径一样直观")
    print("   3. 跨平台（Windows/Linux/Mac 自动处理斜杠）")


# ========== 第五部分：pathlib 常用操作 ==========

def pathlib_basics():
    """演示 pathlib 的常用操作"""
    print("\n=== pathlib 常用操作 ===")
    
    # 获取当前文件路径
    current_file = Path(__file__)
    print("当前文件：" + str(current_file))
    
    # 获取文件名
    print("文件名：" + current_file.name)
    
    # 获取文件名（不含扩展名）
    print("文件名（无后缀）：" + current_file.stem)
    
    # 获取扩展名
    print("扩展名：" + current_file.suffix)
    
    # 获取父文件夹
    print("父文件夹：" + str(current_file.parent))
    
    # 获取祖文件夹（父的父）
    print("祖文件夹：" + str(current_file.parent.parent))
    
    # 判断路径是否存在
    data_folder = Path(__file__).parent / "data"
    print("data文件夹是否存在：" + str(data_folder.exists()))
    
    sample_file = data_folder / "sample.txt"
    print("sample.txt是否存在：" + str(sample_file.exists()))
    
    # 判断是文件还是文件夹
    print("data是文件夹吗：" + str(data_folder.is_dir()))
    print("sample.txt是文件吗：" + str(sample_file.is_file()))


# ========== 第六部分：写入文件 ==========

def write_to_file():
    """演示写入文件"""
    print("\n=== 写入文件 ===")
    
    # 构造输出文件路径
    output_file = Path(__file__).parent / "output.txt"
    
    # 写入内容（会覆盖原有内容）
    content = "这是Python写入的内容\n"
    content += "第二行内容\n"
    content += "写入时间：" + str(Path(__file__).stat().st_mtime)
    
    output_file.write_text(content, encoding="utf-8")
    print("✅ 已写入到：" + str(output_file))
    print("写入的内容：")
    print(content)
    
    # 追加内容（不会覆盖）
    with open(output_file, "a", encoding="utf-8") as f:
        f.write("\n这是追加的一行\n")
    
    print("\n追加后的内容：")
    print(output_file.read_text(encoding="utf-8"))


# ========== 第七部分：遍历文件夹 ==========

def list_directory():
    """遍历文件夹里的所有文件"""
    print("\n=== 遍历 data 文件夹 ===")
    
    data_folder = Path(__file__).parent / "data"
    
    if data_folder.exists():
        print(f"📁 {data_folder} 里的内容：")
        for item in data_folder.iterdir():
            if item.is_file():
                print(f"  📄 {item.name}")
            else:
                print(f"  📁 {item.name}/")
    else:
        print("data文件夹不存在")


# ========== 第八部分：相对路径 vs 绝对路径 ==========

def explain_path_types():
    """解释相对路径和绝对路径的区别"""
    print("\n=== 相对路径 vs 绝对路径 ===")
    
    print("【绝对路径】")
    print("  从根目录开始写，比如：")
    print("    Windows: C:\\Users\\xxx\\python4beginner\\data\\sample.txt")
    print("    Mac: /Users/xxx/python4beginner/data/sample.txt")
    print("  优点：准确定位")
    print("  缺点：换电脑就失效，代码不通用")
    
    print("\n【相对路径】")
    print("  从当前位置开始写，比如：")
    print("    data/sample.txt")
    print("  优点：代码换位置也能用")
    print("  缺点：依赖于【当前工作目录】")
    print("       当前工作目录变了，相对路径就找不到了")
    
    print("\n【最佳实践】")
    print("  不要直接写相对路径 data/sample.txt")
    print("  要用 Path(__file__).parent / 'data' / 'sample.txt'")
    print("  这样既通用又不会受工作目录影响")


# ========== 程序入口 ==========

if __name__ == "__main__":
    print("=" * 50)
    print("文件路径教程")
    print("=" * 50)
    
    # 1. 理解工作目录
    show_current_working_directory()
    
    # 2. 代码文件位置
    show_code_location()
    
    # 3. 错误演示
    demo_wrong_path()
    
    # 4. 正确方法1：os.path
    read_file_os_path()
    
    # 5. 正确方法2：pathlib（推荐）
    read_file_pathlib()
    
    # 6. pathlib基础操作
    pathlib_basics()
    
    # 7. 写入文件
    write_to_file()
    
    # 8. 遍历文件夹
    list_directory()
    
    # 9. 路径类型解释
    explain_path_types()
    
    print("\n" + "=" * 50)
    print("文件路径要点总结")
    print("=" * 50)
    print("✅ __file__ = 当前代码文件的位置")
    print("✅ Path(__file__).parent = 当前代码所在的文件夹")
    print("✅ 用 / 拼接路径：Path(__file__).parent / 'data' / 'sample.txt'")
    print("✅ 不要直接写相对路径，要从 __file__ 构造")
    print("✅ pathlib 比 os.path 更好用")