
from DB.conexion import conexion, cursor

def borrar(id):
    
    sql = "DELETE FROM empleados WHERE id = %s"
    valores = (id, )
    
    cursor.execute(sql, valores)
    conexion.commit()





def esEmpleado(id):
    
    sql = 'SELECT id FROM empleados WHERE id = %s'
    
    valores = (id,)

    cursor.execute(sql, valores)
    
    return bool(cursor.fetchone())


print(esEmpleado(33))

    
    
    



