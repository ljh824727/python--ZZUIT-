"""
文件名：add_book_window.py
描述：添加书籍
"""

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QWidget
from ui.add_book_window import Ui_Form
from util.common_util import msg_box, get_current_time, get_uuid, APP_ICON, SYS_STYLE, set_le_reg, PATTERS
from util.dbutil import DBHelp


class AddBookWindow(Ui_Form, QWidget):
    add_book_don_signal = pyqtSignal()#自定义信号

    def __init__(self):
        super(AddBookWindow, self).__init__()
        self.setupUi(self)
        self.setWindowModality(Qt.ApplicationModal)
        self.setWindowFlags(Qt.WindowCloseButtonHint)
        self.setWindowTitle('添加新图书')
        self.add_book_pushButton.clicked.connect(self.add)#添加按钮按下之后，启动内置槽函数
        self.setWindowIcon(QIcon(APP_ICON))
        self.add_book_pushButton.setProperty('class', 'Aqua')
        self.setStyleSheet(SYS_STYLE)
        set_le_reg(widget=self, le=self.store_num_lineEdit, pattern=PATTERS[1])
        set_le_reg(widget=self, le=self.publish_date_lineEdit, pattern=PATTERS[2])

    def add(self):
        """
        获取输入并检查后将其插入数据库
        :return:
        """
        book_name = self.book_name_lineEdit.text().strip()
        author = self.author_lineEdit.text().strip()
        publish_company = self.publish_company_lineEdit.text().strip()
        publish_date = self.publish_date_lineEdit.text().strip()
        store_num_str = self.store_num_lineEdit.text().strip()
        if '' in [book_name, author, publish_company, publish_date, store_num_str]:
            msg_box(self, '错误', '请输入图书的关键信息')
            return
        try:
            store_num = int(store_num_str)
        except Exception:
            msg_box(self, '错误', '库存数量必须为正整数')
            return
        if store_num <= 0:
            msg_box(self, '错误', '库存数量必须为正整数')
            return
        db = DBHelp()
        try:
            count, res = db.query_super(table_name='book', column_name='book_name', condition=book_name)
            if count:
                msg_box(self, '错误', '已存在同名书籍')
                return
            book_info = [get_uuid(), book_name, author, publish_company, store_num, 0, get_current_time(), publish_date]
            db.add_book(data=book_info)
            db.db_commit()
        except Exception:
            db.db_rollback()
            msg_box(self, '错误', '添加图书失败，请检查输入或数据库连接')
            return
        finally:
            db.instance = None
            del db
        self.add_book_don_signal.emit()
        self.close()
        msg_box(self, '提示', '添加新图书成功')
