from mysql.connector import Error
from config.db import get_connection

'''
¿Por qué repositories/?

Es por el Repository Pattern: una capa cuya única responsabilidad es hablar con la base de datos (SQL).

Qué va acá: funciones que hacen INSERT/SELECT/UPDATE/DELETE a tablas (en tu caso, users).

Qué NO va acá: reglas de negocio, validaciones, hash de contraseñas, impresión por consola. Eso vive en services/ y utils/.
'''

DUPLICATE_ERRNO = 1062  # duplicate entry

def insert_user(handle, name, email, password_hash): # DAtos provienen de la vista / usuario
    # Query = CONSULTA
    # SQL - lenguaje de consultas
    query = f'INSERT INTO users (handle, name, email, password_hash) VALUES ("{handle}", "{name}", "{email}", "{password_hash}");'

    # instancia de la conexion con la DB
    conn = get_connection()
    cursor = conn.cursor() # cursor 
    try:
        cursor.execute(query) # ejecutamos la sentencia sql
        conn.commit() # guardamos los cambios
        return cursor.lastrowid # last - ultimo ; row - fila ; id - id
    except Error as e:
        '''
        1062 (23000): Duplicate entry 'k' for key 'users.handle'
        1062 (23000): Duplicate entry 'a' for key 'users.email'
        '''
        conn.rollback() # deshaga el commit
        # error_str = str(e)
        if 'users.handle' in str(e):
            # print('ERROR Handle desde user_repo')
            raise ValueError('Ya existe un Handle con el mismo nombre')
        elif 'users.email' in str(e):
            # print('ERROR Email desde user_repo')
            raise ValueError('Ya existe un Email registrado')
        # if getattr(e, "errno", None) == DUPLICATE_ERRNO:
        #     if 'users.handle' in str(e):
        #         print('Hay un error de un handle duplicado')
        #     elif 'users.email' in str(e):
        #         print('Hay un error de un email duplicado')
                
    finally:
        cursor.close() # cerramos el cursor
        conn.close() # cerramos la conexion
        
        
def get_users():
    query = f'SELECT * FROM users;'

    # instancia de la conexion con la DB
    conn = get_connection()
    cursor = conn.cursor() # cursor 
    try:
        cursor.execute(query) # ejecutamos la sentencia sql
        usuarios = cursor.fetchall() # all - todos
        return usuarios
    except Error as e:
        print(e)
                
    finally:
        cursor.close() # cerramos el cursor
        conn.close() # cerramos la conexion
        
def get_user_by_handle(handle):
    """
    Busca un usuario en la base de datos por email o handle.
    Args:
        handle (str): handle del usuario.
    Returns:
        dict | None: Usuario encontrado como diccionario, o None si no existe.
    """
    query = f'SELECT * FROM users WHERE handle = "{handle}" LIMIT 1;' # LIMIT 1 - como limite 1 registro 
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        row = cursor.fetchone() # one = uno
        user = None
        if row:
            # Toma una tupla y la convierte en un diccionario 
            columnas = [col[0] for col in cursor.description]
            user = dict(zip(columnas, row))
        return user
    except Error as e:
        raise ValueError(e)
                
    finally:
        cursor.close() # cerramos el cursor
        conn.close() # cerramos la conexion