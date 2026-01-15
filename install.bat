@echo off
echo 正在检查Python环境...

REM 检查是否安装了Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python。请先安装Python 3.7或更高版本。
    echo 请访问 https://www.python.org/downloads/ 下载并安装Python。
    echo 安装时请确保勾选 "Add Python to PATH" 选项。
    pause
    exit /b 1
)

echo Python环境检查通过。

REM 安装项目依赖
echo 正在安装项目依赖...
pip install -r requirements.txt

if errorlevel 1 (
    echo 依赖安装失败，请检查网络连接或手动安装依赖。
    pause
    exit /b 1
)

echo 依赖安装完成。

REM 检查数据库配置
echo.
echo 请确保MySQL服务已启动。
echo 数据库配置信息位于 util/dbutil.py 文件中。
echo 默认配置: host='127.0.0.1', port=3306, user='root', pwd='1234', db='book'
echo.

REM 提示用户运行数据库初始化脚本
echo 接下来需要创建数据库和表结构。
echo 请运行: python generate_data.py
echo.

pause