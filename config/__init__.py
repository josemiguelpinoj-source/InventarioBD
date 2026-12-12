# TiDB se conecta correctamente con PyMySQL (mysqlclient falla en TLS con el
# gateway de TiDB Cloud: error SEC_E_DECRYPT_FAILURE). Este shim hace que
# `import MySQLdb` resuelva a PyMySQL, que es el driver que usa Django.
import pymysql

pymysql.install_as_MySQLdb()
