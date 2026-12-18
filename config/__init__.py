# TiDB Cloud se conecta vía PyMySQL (driver MySQL compatible).
# mysqlclient falla en TLS con el gateway de TiDB Cloud (SEC_E_DECRYPT_FAILURE).
# Este shim hace que `import MySQLdb` resuelva a PyMySQL.
import pymysql

pymysql.install_as_MySQLdb()
