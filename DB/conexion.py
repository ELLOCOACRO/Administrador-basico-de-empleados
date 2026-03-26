import mysql.connector

try:
    conexion = mysql.connector.connect(host='localhost', user='root', password='12345678', database='administracion')


    cursor = conexion.cursor()

    cursor.execute('USE administracion;')

except Exception as e:
    print("Error en la conexion: {}".format(e))







