# 👥 Administrador Básico de Empleados

Sistema CRUD en Python con MySQL para gestionar empleados.

## ✅ Requisitos

- Python 3.8+
- MySQL 5.7+
- pip

## 📦 Instalación

```bash
git clone https://github.com/ELLOCOACRO/Administrador-basico-de-empleados.git
cd Administrador-basico-de-empleados
pip install mysql-connector-python
```

## ⚙️ Configuración

### 1. Crear base de datos
```sql
CREATE DATABASE crud_empleados;
USE crud_empleados;

CREATE TABLE empleados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    edad INT NOT NULL,
    departamento VARCHAR(50) NOT NULL,
    salario DECIMAL(10, 2) NOT NULL
);
```

### 2. Configurar credenciales en `DB/conexion.py`
```python
conexion = mysql.connector.connect(
    host="localhost",
    user="tu_usuario",
    password="tu_contraseña",
    database="crud_empleados"
)
```

## 🚀 Uso

```bash
python3 main.py
```

## 📋 Opciones

1. **Crear empleado** - Nombre, edad, departamento, salario
2. **Ver empleados** - Por ID o todos
3. **Actualizar empleado** - Cambiar datos
4. **Eliminar empleado** - Borrar por ID

Presiona **ENTER** para retroceder.

## 📁 Estructura

```
├── main.py
├── DB/
│   └── conexion.py
├── Empleados/
│   ├── crear.py
│   ├── mostrar.py
│   ├── actualizar.py
│   └── borrar.py
└── README.md
```

## 🐛 Problemas comunes

| Problema | Solución |
|----------|----------|
| Error de conexión MySQL | Verifica usuario/contraseña |
| ModuleNotFoundError | `pip install mysql-connector-python` |
| Empleado no existe | Verifica el ID |

---

**Autor:** Erick Mota  
**GitHub:** [ELLOCOACRO](https://github.com/ELLOCOACRO)