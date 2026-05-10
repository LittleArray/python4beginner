# Python 入门教程（30分钟版）

> 跟着这份指南，30分钟后你就能写出自己的第一个Python程序。

---

## 第一步：安装VSCode

1. 打开浏览器，访问 https://code.visualstudio.com
2. 点击蓝色的 **Download for Windows**（Mac用户点 Mac 版）
3. 下载后双击安装，一路点“下一步”
4. **重点**：安装到下面这一步时，把这4个框都勾上：
   
   - ✅ 添加到PATH
   - ✅ 注册为支持的文件类型
   
5. 安装完成，启动VSCode

---

## 第二步：安装Python

1. 访问 https://python.org
2. 点击黄色的 **Download Python 3.xx**
3. 双击安装
4. **最重要的一步**：安装界面最底部，**勾选 `Add Python to PATH`**
5. 点“Install Now”
6. 安装完成后，按 `Win+R`（Mac按 `Cmd+空格`），输入 `cmd`（Mac输入 `终端`），回车
7. 在黑窗口里输入：`python --version`
8. 看到 `Python 3.xx` 就成功了

---

## 第三步：打开项目文件夹

1. 在桌面新建一个文件夹，取名 `python4beginner`
2. 打开VSCode
3. 点左上角 `文件` → `打开文件夹` → 选择桌面的 `python4beginner`
4. 如果弹出“是否信任作者”，点“是”

---

## 第四步：创建虚拟环境

> 虚拟环境 = 给这个项目单独准备的“工具箱”，和其他项目互不干扰。

1. 在VSCode里，按 `Ctrl + ` ` （反引号，在ESC键下面）

底部会弹出一个黑色面板，这叫“终端”

2. 在终端里输入：

**Windows用户：**
```python -m venv .venv```

**Mac/Linux用户：**
```python3 -m venv .venv```


3. 按回车，等几秒钟
4. 左边文件列表里会出现 `.venv` 文件夹 → 成功

---

## 第五步：激活虚拟环境

**Windows用户：**
```.venv\Scripts\activate```

**Mac/Linux用户：**
```source .venv/bin/activate```

**验证是否激活成功：**
- 终端命令行的最前面出现 `(.venv)` 就对了
- 像这样：`(.venv) PS C:\Users\xxx\python4beginner>`

> 💡 以后每次打开这个项目，都要先激活虚拟环境

---

## 第六步：选择Python解释器

告诉VSCode用哪个Python来运行代码：

1. 按 `Ctrl+Shift+P`
2. 输入 `Python: 选择解释器`，回车
3. 选带 `.venv` 的那个（一般是 `./.venv/Scripts/python.exe` 或 `./.venv/bin/python`）

> 💡 右下角会显示Python版本，点一下就能切换

---
