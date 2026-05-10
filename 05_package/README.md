
---

## 第十二步：package_demo.py

### 12.1 新建文件

1. 在VSCode左边文件列表，点 `新建文件` 图标（📄+）
2. 输入 `package_demo.py`，回车

---

### 12.2 输入下面这段代码

```python
"""
包管理器演示
学会安装和使用第三方包
"""

import sys
import subprocess

# ========== 第一部分：查看当前Python环境 ==========

def show_current_env():
    """显示当前使用的是哪个Python解释器"""
    print("=== 当前Python解释器路径 ===")
    print(sys.executable)
    
    print("\n=== Python搜索包的路径 ===")
    for path in sys.path:
        print("  " + path)

def show_installed_packages():
    """显示已安装的包列表"""
    print("\n=== 已安装的包 ===")
    # 用pip list命令查看已安装的包
    result = subprocess.run([sys.executable, "-m", "pip", "list"], 
                            capture_output=True, text=True)
    print(result.stdout)


# ========== 第二部分：安装和使用第三方包 ==========

def install_package(package_name):
    """
    安装一个包
    参数：package_name - 包的名字，比如 "requests"
    """
    print(f"\n=== 正在安装 {package_name} ===")
    subprocess.run([sys.executable, "-m", "pip", "install", package_name])
    print(f"{package_name} 安装完成")

def try_import_requests():
    """
    尝试导入requests包
    如果成功就发一个请求，如果失败就提示安装
    """
    print("\n=== 尝试导入 requests ===")
    
    try:
        import requests
        print("✅ requests 导入成功！")
        
        # 发一个请求试试
        print("\n=== 发送请求到百度 ===")
        response = requests.get("https://www.baidu.com")
        print("状态码：" + str(response.status_code))
        print("页面长度：" + str(len(response.text)) + " 字符")
        
        return True
    except ImportError:
        print("❌ 找不到 requests 包")
        print("请先安装：pip install requests")
        return False


# ========== 第三部分：requirements.txt 的使用 ==========

def create_requirements_txt():
    """创建 requirements.txt 文件"""
    print("\n=== 创建 requirements.txt ===")
    
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("# 项目依赖列表\n")
        f.write("# 安装方式：pip install -r requirements.txt\n")
        f.write("\n")
        f.write("requests>=2.28.0\n")
        f.write("numpy\n")
    
    print("✅ requirements.txt 已创建")
    print("内容：")
    with open("requirements.txt", "r", encoding="utf-8") as f:
        print(f.read())

def show_requirements_usage():
    """演示如何使用 requirements.txt"""
    print("\n=== requirements.txt 使用说明 ===")
    print("导出当前环境的所有包：")
    print("  pip freeze > requirements.txt")
    print("\n从 requirements.txt 安装所有包：")
    print("  pip install -r requirements.txt")


# ========== 第四部分：pip vs uv 对比 ==========

def show_pip_vs_uv():
    """对比 pip 和 uv"""
    print("\n=== pip vs uv ===")
    print("| 特性 | pip | uv |")
    print("|------|-----|----|")
    print("| 速度 | 慢 | 快10-100倍 |")
    print("| 安装 | Python自带 | 需要单独装 |")
    print("| 虚拟环境 | 需要venv | 内置 |")
    
    print("\n安装 uv 的方法：")
    print("  Mac/Linux: curl -LsSf https://astral.sh/uv/install.sh | sh")
    print("  Windows: powershell -c \"irm https://astral.sh/uv/install.ps1 | iex\"")
    
    print("\n用 uv 代替 pip 的命令：")
    print("  pip install requests  →  uv pip install requests")
    print("  pip list              →  uv pip list")
    print("  pip freeze            →  uv pip freeze")


# ========== 第五部分：踩坑预警 - 包装哪了？ ==========

def explain_package_path():
    """解释包安装的位置问题"""
    print("\n=== 包装在哪里了？ ===")
    print("⚠️ 重要：pip install 会把包装到【当前Python解释器】的目录下")
    print("\n为什么有时候装了包却找不到？")
    print("  原因1：你在终端A装包，但VSCode用的是终端B的Python")
    print("  原因2：你装包时没激活虚拟环境，装到了系统Python里")
    print("  原因3：VSCode选的解释器不是你装包时用的那个")
    
    print("\n✅ 解决办法：")
    print("  1. 先在VSCode里按 Ctrl+Shift+P 选择正确的解释器")
    print("  2. 在VSCode的终端里装包（终端会自动用选中的解释器）")
    print("  3. 确保激活了虚拟环境（命令行前面有 (.venv)）")


# ========== 程序入口 ==========

if __name__ == "__main__":
    print("=" * 50)
    print("包管理器教程")
    print("=" * 50)
    
    # 1. 查看当前环境
    show_current_env()
    
    # 2. 查看已安装的包
    show_installed_packages()
    
    # 3. 解释包路径问题
    explain_package_path()
    
    # 4. 尝试使用requests
    print("\n" + "=" * 50)
    success = try_import_requests()
    
    if not success:
        print("\n是否需要安装 requests？")
        print("请在终端中运行：pip install requests")
        print("或者用 uv：uv pip install requests")
        print("\n安装完成后重新运行这个文件")
    
    # 5. 演示 requirements.txt
    create_requirements_txt()
    show_requirements_usage()
    
    # 6. 介绍 uv
    show_pip_vs_uv()
    
    print("\n" + "=" * 50)
    print("包管理器要点总结")
    print("=" * 50)
    print("✅ pip = Python自带的包管理器")
    print("✅ uv = 更快的替代品")
    print("✅ requirements.txt = 记录项目用了哪些包")
    print("✅ 装包前先激活虚拟环境，装到正确的位置")
    print("✅ 遇到 ModuleNotFoundError → 检查解释器是否选对")
```

---

### 12.3 运行前需要做的

**第一次运行前，先激活虚拟环境并装包：**

1. 在VSCode里按 `` Ctrl+` `` 打开终端
2. 激活虚拟环境：
   - Windows：`.venv\Scripts\activate`
   - Mac/Linux：`source .venv/bin/activate`
3. 看到命令行前面出现 `(.venv)` 后，装包：
   ```
   pip install requests
   ```
4. 然后运行 `package_demo.py`

---

### 12.4 运行效果演示

**如果还没装 requests，运行后会看到：**

```
==================================================
包管理器教程
==================================================

=== 当前Python解释器路径 ===
/Users/xxx/python4beginner/.venv/bin/python

=== Python搜索包的路径 ===
  /Users/xxx/python4beginner/.venv/lib/python311.zip
  /Users/xxx/python4beginner/.venv/lib/python3.11
  ...

=== 已安装的包 ===
Package    Version
---------- -------
pip        23.0.1

=== 包装在哪里了？ ===
⚠️ 重要：pip install 会把包装到【当前Python解释器】的目录下

==================================================
=== 尝试导入 requests ===
❌ 找不到 requests 包
请先安装：pip install requests

是否需要安装 requests？
请在终端中运行：pip install requests
```

**在终端执行 `pip install requests` 后，再次运行：**

```
=== 尝试导入 requests ===
✅ requests 导入成功！

=== 发送请求到百度 ===
状态码：200
页面长度：123456 字符
```

---

### 12.5 代码逐段解释

**第一部分：查看当前Python环境**

```python
def show_current_env():
    print(sys.executable)  # 打印当前用的Python解释器路径
    for path in sys.path:  # sys.path 是Python找包的所有路径
        print("  " + path)
```

`sys.executable`：当前Python解释器的位置  
`sys.path`：Python搜索包的所有文件夹路径（按顺序找）

---

**第二部分：安装和使用包**

```python
def install_package(package_name):
    subprocess.run([sys.executable, "-m", "pip", "install", package_name])
```

`subprocess.run()` 用来在Python代码里执行终端命令。  
等价于在终端里敲：`pip install 包名`

```python
try:
    import requests
    # 使用包...
except ImportError:
    print("找不到包")
```

`try-except`：尝试导入，如果失败（包没装）就执行 `except` 里的代码。

---

**第三部分：requirements.txt**

```python
def create_requirements_txt():
    with open("requirements.txt", "w") as f:
        f.write("requests>=2.28.0\n")  # >=2.28.0 表示版本号大于等于2.28.0
        f.write("numpy\n")
```

`requirements.txt` 是一个文本文件，记录项目需要哪些包。  
其他人拿到项目后，运行 `pip install -r requirements.txt` 就能一键安装所有依赖。

---

**第四部分：pip vs uv**

`pip`：Python自带，速度慢  
`uv`：用Rust写的，快10-100倍，用法几乎一样

| 操作 | pip | uv |
|-----|-----|-----|
| 安装包 | `pip install requests` | `uv pip install requests` |
| 查看包 | `pip list` | `uv pip list` |
| 导出依赖 | `pip freeze > requirements.txt` | `uv pip freeze > requirements.txt` |

---

### 12.6 常见错误及解决

| 你遇到的情况 | 原因 | 怎么解决 |
|------------|------|---------|
| 终端装包成功，但代码里 `import` 报错 | VSCode用的解释器和终端装包时的解释器不是同一个 | `Ctrl+Shift+P` → 选带 `.venv` 的解释器 |
| `pip install` 报权限错误 | 没激活虚拟环境，装到了系统目录 | 先激活虚拟环境再装包 |
| 命令行前面没有 `(.venv)` | 虚拟环境没激活 | 运行激活命令 |
| `pip` 不是内部或外部命令 | Python没加到PATH | 重装Python，勾选 Add to PATH |
| 运行 `uv` 报 `command not found` | uv没装 | 用上面的安装命令安装uv |

---

### 12.7 自己试试

| 挑战 | 怎么做 |
|-----|--------|
| 装一个 `numpy` 包 | 终端运行 `pip install numpy` |
| 修改代码，用numpy算平均数 | `import numpy as np; np.mean([1,2,3,4,5])` |
| 安装 `uv` 并用来装包 | 按上面的安装命令安装，然后 `uv pip install pandas` |
| 导出当前环境的包 | 终端运行 `pip freeze > my_requirements.txt` |

---

### 12.8 包管理器速查表

| 你想干什么 | 命令 |
|-----------|------|
| 安装包 | `pip install 包名` |
| 安装指定版本 | `pip install 包名==1.2.3` |
| 安装最低版本 | `pip install 包名>=1.2.3` |
| 安装某个版本以下 | `pip install 包名<2.0.0` |
| 安装版本范围 | `pip install 包名>=1.0.0,<2.0.0` |
| 升级包到最新 | `pip install --upgrade 包名` |
| 卸载包 | `pip uninstall 包名` |
| 查看已安装的包 | `pip list` |
| 查看某个包的信息 | `pip show 包名` |
| 查看某个包有哪些版本可用 | `pip index versions 包名` |
| 导出所有依赖 | `pip freeze > requirements.txt` |
| 从文件安装 | `pip install -r requirements.txt` |
| 下载包但不安装 | `pip download 包名` |
| 检查依赖冲突 | `pip check` |
| 查看帮助 | `pip --help` |
| 查看某个命令的帮助 | `pip install --help` |

---

### 二、指定版本安装详解

**版本号规则（语义化版本）：**

```
主版本号.次版本号.修订号
   ↓      ↓      ↓
   1     2      3
```

| 写法 | 意思 | 例子 |
|-----|------|------|
| `包名==1.2.3` | 安装精确版本 | `requests==2.28.0` |
| `包名>=1.2.3` | 大于等于这个版本 | `numpy>=1.20.0` |
| `包名<=1.2.3` | 小于等于这个版本 | `django<=3.2` |
| `包名>1.2.3` | 大于这个版本 | `pandas>1.0.0` |
| `包名<1.2.3` | 小于这个版本 | `torch<2.0.0` |
| `包名~=1.2.3` | 兼容版本（1.2.x，x可以变） | `flask~=2.0` |
| `包名==1.2.*` | 通配符（1.2开头的任意版本） | `requests==2.28.*` |
| `包名[extra]` | 安装额外功能 | `requests[security]` |

**实际例子：**

```bash
# 安装特定版本
pip install requests==2.28.0

# 安装最新版本（自动升级）
pip install --upgrade requests

# 安装不低于某个版本
pip install "numpy>=1.20.0"

# 版本范围
pip install "django>=3.0,<4.0"

# 安装预发布版本
pip install --pre pandas
```

---

### 三、卸载包

```bash
# 卸载单个包
pip uninstall requests

# 卸载多个包
pip uninstall requests numpy pandas

# 卸载时自动确认（不询问）
pip uninstall requests -y

# 卸载所有包（小心使用）
pip freeze | xargs pip uninstall -y
```

---

### 四、查看帮助 `--help`

**任何时候忘记了命令，加 `--help`：**

```bash
# 查看pip所有命令
pip --help

# 查看install命令的详细参数
pip install --help

# 查看uninstall命令
pip uninstall --help

# 查看list命令
pip list --help
```

**常用 `--help` 能看到的参数：**

```bash
pip install --help
# 会显示：
#   -r, --requirement     从requirements.txt安装
#   -U, --upgrade         升级包
#   -i, --index-url       指定镜像源
#   --no-deps             不安装依赖
#   --force-reinstall     强制重新安装
```

---

### 五、pip vs uv 对照表

| 操作 | pip | uv |
|-----|-----|-----|
| 安装包 | `pip install 包名` | `uv pip install 包名` |
| 安装指定版本 | `pip install 包名==1.0` | `uv pip install 包名==1.0` |
| 升级包 | `pip install --upgrade 包名` | `uv pip install --upgrade 包名` |
| 卸载包 | `pip uninstall 包名` | `uv pip uninstall 包名` |
| 查看包列表 | `pip list` | `uv pip list` |
| 查看包信息 | `pip show 包名` | `uv pip show 包名` |
| 导出依赖 | `pip freeze` | `uv pip freeze` |
| 从文件安装 | `pip install -r requirements.txt` | `uv pip install -r requirements.txt` |
| 查看帮助 | `pip --help` | `uv pip --help` |

> 💡 uv 的命令和 pip 几乎一样，只是前面加了个 `uv`

---

### 六、常见问题解决

| 问题 | 原因 | 解决 |
|-----|------|------|
| `pip install` 很慢 | 默认源在国外 | 换国内镜像源：`pip install -i https://pypi.tuna.tsinghua.edu.cn/simple 包名` |
| 提示权限错误 | 没激活虚拟环境 | 先激活虚拟环境 |
| `ERROR: No matching distribution` | 包名写错或版本不存在 | `pip search 包名` 或去 pypi.org 搜 |
| 装完 `import` 还是报错 | 解释器选错了 | VSCode里重新选带 `.venv` 的解释器 |
| `pip` 不是内部命令 | Python没加到PATH | 重装Python，勾选 Add to PATH |

---

### 七、requirements.txt 格式详解

**基本格式：**
```
包名
包名==版本号
包名>=最低版本
包名<=最高版本
包名>=最低版本,<=最高版本
```

**实际例子：**
```txt
# 这是注释，以#开头
requests>=2.28.0,<3.0.0
numpy==1.24.0
pandas
flask~=2.0
```

**生成和安装：**
```bash
# 导出当前环境所有包
pip freeze > requirements.txt

# 只导出自己装的包（推荐，用pip-tools或uv）
uv pip compile pyproject.toml -o requirements.txt

# 从文件安装
pip install -r requirements.txt
```

---

### 八、包管理器必记口诀

```
装了不行就卸载
版本不对加等号
忘了命令加 --help
装不上就换镜像
```


---