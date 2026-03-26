
from DB.conexion import cursor, conexion

#En este archivo se encontraran todas las funciones usadas para la creacion de empleados

def empleado(nombre, edad, departamento, salario):
    
    
    sql = 'INSERT INTO empleados (nombre, edad, departamento, salario) VALUES (%s, %s, %s, %s);'
    
    valores = (nombre, edad, departamento, salario)
    
    cursor.execute(sql, valores)
    
    conexion.commit()
