Para que el programa funcione deberas tener instalado mysql-connector en tu consola o simplemente ejecuta el entorno virtual

luego conectala a una base de datos y crea la sigte tabla:

***CREATE TABLE empleados(

id int NOT NULL auto_increment PRIMARY KEY,

nombre varchar(50),

edad int,

departamento varchar(100),

salario float


);***




finalmente en el path de DB/conexion

configura la variable conexion con los datos de tu base de datos y cambia la linea 9 : cursor.execute('USE administracion;')

por cursor.execute('USE *tu base de datos*;')