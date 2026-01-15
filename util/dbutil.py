"""
文件名：dbutil.py
描述：数据库辅助类，封装了Mysql数据库的连接以及相应的增删改查操作
注意事项：检查数据库连接参数是否正确
"""

import pymysql
import threading


class DBHelp:
    instance = None
    _local = threading.local()  # 使用线程本地存储
    _lock = threading.Lock()  # 添加线程锁

    def __init__(self, host='127.0.0.1', port=3306, user='root', pwd='1234', db='book', charset='utf8'):
        # 为每个线程创建独立的数据库连接
        self.host = host
        self.port = port
        self.user = user
        self.pwd = pwd
        self.db = db
        self.charset = charset

    @classmethod
    def get_instance(cls):
        if not cls.instance:
            cls.instance = DBHelp()
        # 为每个线程创建独立的连接
        if not hasattr(cls._local, 'connection'):
            cls._local.connection = pymysql.connect(
                host=cls.instance.host,
                port=cls.instance.port,
                user=cls.instance.user,
                passwd=cls.instance.pwd,
                db=cls.instance.db,
                charset=cls.instance.charset,
                connect_timeout=10,
                read_timeout=10,
                write_timeout=10
            )
        # 确保每个线程都有自己的游标
        if not hasattr(cls._local, 'cursor'):
            cls._local.cursor = cls._local.connection.cursor()
        return cls.instance

    # 查询指定表所有列所有记录
    def query_all(self, table_name):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = 'SELECT * FROM {}'.format(table_name)
            count = DBHelp._local.cursor.execute(sql)
            res = DBHelp._local.cursor.fetchall()
            return count, res

    # 按条件查询指定表的指定列
    def query_super(self, table_name, column_name, condition):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            # 使用参数化查询防止SQL注入
            sql = "SELECT * FROM {} WHERE {} = %s".format(table_name, column_name)
            count = DBHelp._local.cursor.execute(sql, (condition,))
            res = DBHelp._local.cursor.fetchall()
            return count, res

    # 用户注册，往user表中插入1条记录
    def add_user(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "INSERT INTO user (id, username, password, role, create_time, delete_flag, current_login_time) " \
                  "VALUES (%s, %s, %s, %s, %s, %s, %s)"
            DBHelp._local.cursor.execute(sql, data)

    # 新建书籍，往book表中插入1条记录
    def add_book(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "INSERT INTO book (id, book_name,author,publish_company,store_number,borrow_number,create_time," \
                  "publish_date) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            DBHelp._local.cursor.execute(sql, data)

    # 管理员修改图书信息
    def update_super(self, table_name, column_name, condition, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "UPDATE {} SET book_name=%s, author=%s, publish_company=%s, publish_date=%s, store_number=%s WHERE {}=%s".format(table_name, column_name)
            params = (data[0], data[1], data[2], data[3], data[4], condition)
            DBHelp._local.cursor.execute(sql, params)

    # 按条件删除指定表的指定行
    def delete(self, table_name, column_name, condition):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "DELETE FROM {} WHERE {} = %s".format(table_name, column_name)
            DBHelp._local.cursor.execute(sql, (condition,))

    # 借书后自动修改该书籍的库存数量和借出数量
    def update_borrow(self, book_id):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "UPDATE book SET store_number=store_number-1 WHERE id = %s"
            DBHelp._local.cursor.execute(sql, (book_id,))
            sql = "UPDATE book SET borrow_number=borrow_number+1 WHERE id = %s"
            DBHelp._local.cursor.execute(sql, (book_id,))

    # 还书后自动修改该书籍的库存数量和借出数量
    def update_borrow_return(self, book_id):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "UPDATE book SET store_number=store_number+1 WHERE id = %s"
            DBHelp._local.cursor.execute(sql, (book_id,))
            sql = "UPDATE book SET borrow_number=borrow_number-1 WHERE id = %s"
            DBHelp._local.cursor.execute(sql, (book_id,))

    # 还书后修改读者的借书状态为"已还"
    def update_borrow_statue(self, book_id):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "UPDATE borrow_info SET return_flag=1 WHERE id = %s"
            DBHelp._local.cursor.execute(sql, (book_id,))

    # 有人借书，往borrow_info中插入1条记录
    def insert_borrow_info(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "INSERT INTO borrow_info (id, book_id, book_name, borrow_user, borrow_num, borrow_days, borrow_time," \
                  "return_time, return_flag) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
            DBHelp._local.cursor.execute(sql, data)

    # 续借书籍时修改应还日期
    def update_renew(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "UPDATE borrow_info SET borrow_days=borrow_days+%s, return_time=%s WHERE id=%s"
            DBHelp._local.cursor.execute(sql, (data[0], data[1], data[2]))

    # 新增消息，往message表中插入1条记录
    def insert_message_info(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "INSERT INTO message (id , sender_name, receiver_name, send_content, send_time, is_replied) VALUES(%s, %s, %s, %s, %s, %s)"
            DBHelp._local.cursor.execute(sql, data)

    # 回复消息
    def update_message_info(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "UPDATE message SET is_replied=1, reply_content=%s, reply_time=%s WHERE id=%s"
            DBHelp._local.cursor.execute(sql, (data[0], data[1], data[2]))

    # 删除消息
    def del_message_info(self, id):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "DELETE FROM message WHERE id = %s"
            DBHelp._local.cursor.execute(sql, (id,))

    # 按发送时间倒序查询消息
    def query_message_super(self, column_name, condition):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "SELECT * FROM message WHERE {} = %s ORDER BY send_time DESC".format(column_name)
            count = DBHelp._local.cursor.execute(sql, (condition,))
            res = DBHelp._local.cursor.fetchall()
            return count, res

    # 查询用户发送和接收的消息
    def query_user_message(self, username):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "SELECT * FROM message WHERE sender_name = %s OR receiver_name = %s ORDER BY send_time DESC"
            count = DBHelp._local.cursor.execute(sql, (username, username))
            res = DBHelp._local.cursor.fetchall()
            return count, res


    # 将公告插入数据库
    def insert_annouce_info(self, data):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "insert into annoucement (id ,annouce_title, annouce_content, annouce_time) values(%s, %s, %s, %s)"
            DBHelp._local.cursor.execute(sql, data)

    # 查询公告
    def query_annouce(self):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "select * from annoucement  order by annouce_time desc"
            count = DBHelp._local.cursor.execute(sql)
            res = DBHelp._local.cursor.fetchall()
            return count, res

    # 数据库中随机获取15条豆瓣top250数据
    def query_douban(self):
        with DBHelp._lock:  # 使用线程锁确保线程安全
            # 确保当前线程有连接和游标
            if not hasattr(DBHelp._local, 'connection'):
                cls = self.__class__
                if not cls.instance:
                    cls.instance = DBHelp()
                DBHelp._local.connection = pymysql.connect(
                    host=cls.instance.host,
                    port=cls.instance.port,
                    user=cls.instance.user,
                    passwd=cls.instance.pwd,
                    db=cls.instance.db,
                    charset=cls.instance.charset,
                    connect_timeout=10,
                    read_timeout=10,
                    write_timeout=10
                )
            if not hasattr(DBHelp._local, 'cursor'):
                DBHelp._local.cursor = DBHelp._local.connection.cursor()
            sql = "select * from douban_book order by rand() limit 15"
            count = DBHelp._local.cursor.execute(sql)
            res = DBHelp._local.cursor.fetchall()
            return count, res


    # 提交事务
    def db_commit(self):
        # 确保当前线程有连接
        if not hasattr(DBHelp._local, 'connection'):
            # 重新初始化连接
            cls = self.__class__
            if not cls.instance:
                cls.instance = DBHelp()
            DBHelp._local.connection = pymysql.connect(
                host=cls.instance.host,
                port=cls.instance.port,
                user=cls.instance.user,
                passwd=cls.instance.pwd,
                db=cls.instance.db,
                charset=cls.instance.charset,
                connect_timeout=10,
                read_timeout=10,
                write_timeout=10
            )
        DBHelp._local.connection.commit()

    # 回滚事务
    def db_rollback(self):
        # 确保当前线程有连接
        if not hasattr(DBHelp._local, 'connection'):
            # 重新初始化连接
            cls = self.__class__
            if not cls.instance:
                cls.instance = DBHelp()
            DBHelp._local.connection = pymysql.connect(
                host=cls.instance.host,
                port=cls.instance.port,
                user=cls.instance.user,
                passwd=cls.instance.pwd,
                db=cls.instance.db,
                charset=cls.instance.charset,
                connect_timeout=10,
                read_timeout=10,
                write_timeout=10
            )
        DBHelp._local.connection.rollback()

    # 测试数据库连接
    def test_connection(self):
        try:
            DBHelp._local.connection.ping(reconnect=True)
            return True
        except:
            return False