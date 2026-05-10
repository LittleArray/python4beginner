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