"""
文件名：frozen_dir.py
描述：获取当前项目路径
"""
import sys
import os


def app_path():
    if getattr(sys, 'frozen', False):
        return getattr(sys, '_MEIPASS', os.path.dirname(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))
