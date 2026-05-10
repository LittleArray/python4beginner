
---

## 第十三步：file_path_demo.py

### 13.1 新建文件

1. 在VSCode左边文件列表，点 `新建文件` 图标（📄+）
2. 输入 `file_path_demo.py`，回车
3. 右键点击左边文件列表空白处 → 新建文件夹 → 输入 `data`，回车
4. 右键点击 `data` 文件夹 → 新建文件 → 输入 `sample.txt`，回车

---

### 13.2 先把 `data/sample.txt` 填上内容

在 `data/sample.txt` 里输入：

```
这是一个示例文件
用来演示Python如何读取文件
今天是学习Python的好日子
```

---

### 13.3 输入下面这段代码

```python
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
```

---

### 13.4 运行前准备

确保你有这个文件结构：
```
python4beginner/
├── file_path_demo.py
├── data/
│   └── sample.txt
```

`data/sample.txt` 的内容：
```
这是一个示例文件
用来演示Python如何读取文件
今天是学习Python的好日子
```

---

### 13.5 运行效果演示

```
==================================================
文件路径教程
==================================================

=== 当前工作目录（Current Working Directory）===
Python认为你现在在：/Users/xxx/python4beginner

⚠️ 重要：相对路径是相对于【当前工作目录】，不是相对于代码文件的位置
   当前工作目录 = VSCode打开的文件夹根目录

=== 代码文件所在位置 ===
当前代码文件位置：/Users/xxx/python4beginner/file_path_demo.py
当前代码所在文件夹：/Users/xxx/python4beginner

✅ __file__ 是Python内置变量，指向当前文件的位置
   用 os.path.dirname(__file__) 可以拿到文件夹路径

=== 错误演示：直接写 data/sample.txt ===
下面这行代码会报错 FileNotFoundError：
with open("data/sample.txt") as f:
    print(f.read())

原因：当前工作目录可能不是代码文件所在目录
解决方法：用 __file__ 构造绝对路径

=== 正确方法1：os.path.dirname(__file__) ===
当前代码文件夹：/Users/xxx/python4beginner
完整路径：/Users/xxx/python4beginner/data/sample.txt

文件内容：
这是一个示例文件
用来演示Python如何读取文件
今天是学习Python的好日子

=== 正确方法2：pathlib（推荐方式）===
完整路径：/Users/xxx/python4beginner/data/sample.txt

文件内容：
这是一个示例文件
用来演示Python如何读取文件
今天是学习Python的好日子

✅ pathlib 的优点：
   1. 不用记 os.path.join 这种函数
   2. 用 / 拼接路径，和写文件路径一样直观
   3. 跨平台（Windows/Linux/Mac 自动处理斜杠）

=== pathlib 常用操作 ===
当前文件：/Users/xxx/python4beginner/file_path_demo.py
文件名：file_path_demo.py
文件名（无后缀）：file_path_demo
扩展名：.py
父文件夹：/Users/xxx/python4beginner
祖文件夹：/Users/xxx
data文件夹是否存在：True
sample.txt是否存在：True
data是文件夹吗：True
sample.txt是文件吗：True

=== 写入文件 ===
✅ 已写入到：/Users/xxx/python4beginner/output.txt
写入的内容：
这是Python写入的内容
第二行内容
写入时间：1705123456.789

追加后的内容：
这是Python写入的内容
第二行内容
写入时间：1705123456.789
这是追加的一行

=== 遍历 data 文件夹 ===
📁 /Users/xxx/python4beginner/data 里的内容：
  📄 sample.txt

=== 相对路径 vs 绝对路径 ===
【绝对路径】
  从根目录开始写，比如：
    Windows: C:\Users\xxx\python4beginner\data\sample.txt
    Mac: /Users/xxx/python4beginner/data/sample.txt
  优点：准确定位
  缺点：换电脑就失效，代码不通用

【相对路径】
  从当前位置开始写，比如：
    data/sample.txt
  优点：代码换位置也能用
  缺点：依赖于【当前工作目录】
       当前工作目录变了，相对路径就找不到了

【最佳实践】
  不要直接写相对路径 data/sample.txt
  要用 Path(__file__).parent / 'data' / 'sample.txt'
  这样既通用又不会受工作目录影响

==================================================
文件路径要点总结
==================================================
✅ __file__ = 当前代码文件的位置
✅ Path(__file__).parent = 当前代码所在的文件夹
✅ 用 / 拼接路径：Path(__file__).parent / 'data' / 'sample.txt'
✅ 不要直接写相对路径，要从 __file__ 构造
✅ pathlib 比 os.path 更好用
```

---

### 13.6 代码逐段解释

**第一部分：当前工作目录**

```python
cwd = os.getcwd()  # 返回当前工作目录
```

`os.getcwd()` = get current working directory  
当前工作目录是Python运行时认为的“当前位置”，取决于你在哪里运行这个脚本。

在VSCode里运行，当前工作目录 = 打开的文件夹根目录（`python4beginner/`）

---

**第二部分：`__file__` 变量**

```python
print(__file__)  # 当前文件的位置
print(os.path.dirname(__file__))  # 当前文件所在的文件夹
```

`__file__` 是Python内置变量，指向当前代码文件的绝对路径。  
不管你在哪里运行，`__file__` 都指向同一个位置。

---

**第三部分：用 `__file__` 构造路径**

```python
# os.path 方式
current_dir = os.path.dirname(__file__)
file_path = os.path.join(current_dir, "data", "sample.txt")

# pathlib 方式（推荐）
file_path = Path(__file__).parent / "data" / "sample.txt"
```

`Path(__file__).parent` = 当前文件所在的文件夹  
用 `/` 拼接路径，比 `os.path.join` 更直观。

---

**第四部分：文件读写**

```python
# 读取
content = file_path.read_text(encoding="utf-8")

# 写入（覆盖）
file_path.write_text(content, encoding="utf-8")

# 追加
with open(file_path, "a") as f:
    f.write("追加内容")
```

| 模式 | 意思 | 文件不存在时 |
|-----|------|------------|
| `"r"` | 读（默认） | 报错 |
| `"w"` | 写（覆盖） | 创建新文件 |
| `"a"` | 追加（末尾加） | 创建新文件 |
| `"r+"` | 读写 | 报错 |

---

### 13.7 常见错误

| 你写的 | 报错 | 原因 | 怎么改 |
|-------|------|------|--------|
| `open("data/sample.txt")` | `FileNotFoundError` | 工作目录不是代码文件所在目录 | `Path(__file__).parent / "data" / "sample.txt"` |
| `Path(__file__).parent / "data" / "sample.txt"` 忘了转字符串 | `TypeError` | open() 需要字符串 | `open(str(file_path))` 或用 `file_path.read_text()` |
| `Path(__file__).parent` 写成 `Path(__file__).parent()` | `TypeError` | parent是属性，不是方法 | 去掉括号 |
| 写文件时没加 `encoding="utf-8"` | 中文乱码 | 默认编码不是utf-8 | 加上 `encoding="utf-8"` |

---

### 13.8 自己试试

| 挑战 | 怎么做 |
|-----|--------|
| 在data文件夹里新建一个 `notes.txt` | 用 `Path(__file__).parent / "data" / "notes.txt"` 创建 |
| 读取这个文件 | `file_path.read_text(encoding="utf-8")` |
| 把 `output.txt` 的内容追加到新文件 | 用 `"a"` 模式 |
| 遍历所有 `.txt` 文件 | `for item in folder.glob("*.txt"):` |

---

### 13.9 pathlib常用方法速查表

| 你想干什么 | 代码 |
|-----------|------|
| 当前文件路径 | `Path(__file__)` |
| 当前文件夹 | `Path(__file__).parent` |
| 拼接路径 | `Path(__file__).parent / "data" / "file.txt"` |
| 读取文本文件 | `Path("file.txt").read_text(encoding="utf-8")` |
| 写入文本文件 | `Path("file.txt").write_text("内容", encoding="utf-8")` |
| 判断存在 | `Path("file.txt").exists()` |
| 判断是文件 | `Path("file.txt").is_file()` |
| 判断是文件夹 | `Path("folder").is_dir()` |
| 遍历文件夹 | `for item in Path("folder").iterdir():` |
| 按模式找文件 | `for file in Path("folder").glob("*.txt"):` |
| 获取文件名 | `Path("a/b/c.txt").name` → `"c.txt"` |
| 获取父文件夹名 | `Path("a/b/c.txt").parent` → `"a/b"` |
| 无后缀文件名 | `Path("a/b/c.txt").stem` → `"c"` |
| 扩展名 | `Path("a/b/c.txt").suffix` → `".txt"` |

---