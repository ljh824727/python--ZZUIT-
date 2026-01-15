# 图书管理系统

## 项目简介
这是一个基于PyQt5的图书管理系统，具有用户登录、图书管理、借阅信息管理等功能。

## 系统要求
- Python 3.7 或更高版本
- MySQL 数据库服务

## 安装步骤

### 1. 安装Python
请先安装Python 3.7或更高版本：
1. 访问 [Python官网](https://www.python.org/downloads/)
2. 下载并安装适合您系统的Python版本
3. 安装时请确保勾选 "Add Python to PATH" 选项

### 2. 克隆或下载项目
将项目文件下载到您的本地计算机

### 3. 使用自动化脚本安装（推荐）
Windows用户可以运行：
```bash
install.bat
```

Linux/macOS用户可以运行：
```bash
chmod +x install.sh
./install.sh
```

### 4. 手动安装依赖包
如果自动化脚本不可用，可在项目根目录下打开命令行，运行以下命令：
```bash
pip install -r requirements.txt
```

### 5. 配置数据库
1. 确保已安装并启动MySQL服务
2. 创建数据库并导入book.sql文件
3. 根据您的数据库配置修改 `util/dbutil.py` 文件中的数据库连接参数
   - 默认配置: host='127.0.0.1', port=3306, user='root', pwd='1234', db='book'
   - 如需修改，请在 `util/dbutil.py` 和 `generate_data.py` 中更新相应参数

### 6. 生成初始数据
运行以下命令创建数据库表结构并生成初始用户数据：
```bash
python generate_data.py
```
根据提示选择是否插入示例数据。

### 7. 运行项目
使用自动化脚本运行（推荐）：
- Windows: `run.bat`
- Linux/macOS: `./run.sh`

或手动运行：
```bash
python main.py
```

## 默认账户
- 管理员账户：用户名=admin，密码=admin
- 普通用户：用户名=zhangsan，密码=123456

## 功能特性
- 用户登录/注册
- 图书信息管理
- 图书借阅/归还
- 借阅信息管理
- 续借功能
- 消息反馈系统

## 常见问题
1. **找不到Python解释器**: 确保已正确安装Python并将其添加到系统PATH
2. **数据库连接失败**: 检查MySQL服务是否启动，并确认数据库配置参数正确
3. **依赖安装失败**: 确保网络连接正常，或尝试使用国内镜像源安装