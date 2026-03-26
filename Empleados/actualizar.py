from DB.conexion import cursor, conexion

#En este archivos se encontraran todas las funciones relacionadas a la actualizacion de empleados

#cambiar nombre
def nombre(nombre, id):

    sql = "UPDATE empleados SET nombre = %s WHERE id = %s"
    
    valores = (nombre, id)
    
    cursor.execute(sql, valores)
    
    conexion.commit()
    
    
#actualizar edad
def edad(edad, id):

    sql = "UPDATE empleados SET edad = %s WHERE id = %s"
    
    valores = (edad, id)
    
    cursor.execute(sql, valores)
    
    conexion.commit()
    
    
#actualizar departamento
def departamento(departamento, id):

    sql = "UPDATE empleados SET departamento = %s WHERE id = %s"
    
    valores = (departamento, id)
    
    cursor.execute(sql, valores)
    
    conexion.commit()
    

#actualizar salario
def salario(salario, id):

    sql = "UPDATE empleados SET salario = %s WHERE id = %s"
    
    valores = (salario, id)
    
    cursor.execute(sql, valores)
    
    conexion.commit()

