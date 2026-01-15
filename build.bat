@echo off
py -3 -m PyInstaller -F -w -n BookManager -i res\img\delay_time.ico --add-data "res;res" --add-data "ui;ui" main.py

