# 顶部必须先导入pymysql，且没有其他多余代码
import pymysql
pymysql.install_as_MySQLdb()  # 这句必须有，否则Django找不到MySQL驱动
print("===============install pymysql==============")  # 保留这句也没关系