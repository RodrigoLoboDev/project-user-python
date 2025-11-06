from repositories.users_repo import get_user_by_handle, get_users, insert_user
from utils.console import error, success, title, warn
from utils.user import mostrar_usuario, mostrar_usuarios

def menu_principal():
    print(title("\n=== MENÚ PRINCIPAL ==="))
    print("1) Crear Usuario") # Create 
    print("2) Leer Usuarios") # Read All
    print("3) Leer Usuario por el handle") # id, email # Read One
    # modificar un usuario por el id
    # eliminar un usuario por el id
    print("0) Salir")


def main():

    while True:
        menu_principal()
        op = input("Elegí una opción: ").strip()
        if op == "1":
            name = input("Nombre: ")
            email  = input("Email: ")
            handle = input("Handle (3-30, letras/números/_): ")
            pwd1  = input("Contraseña (>=6): ")
            pwd2  = input("Confirmar contraseña: ")
            if pwd1 != pwd2:
                print(warn("Las contraseñas no coinciden."))
                continue
            try:
                last_user_id = insert_user(handle, name, email, pwd1) # ID - None
                if (last_user_id != None): 
                    print( success('USUARIO CREADO CORRECTAMENTE') )
                
            except Exception as e:
                print(error(f"Error: {e}"))
                
        elif op == "2":
            usuarios = get_users()
            # print(usuarios)
            mostrar_usuarios(usuarios)
            
        elif op == "3":
            handle = input('Ingresa el handle a buscar: ')
            user = get_user_by_handle(handle) # User con toda su informacion || None
            if user != None:
                mostrar_usuario(user)
            else:
                print(error('Usuario no encontrado'))
                
        elif op == "0":
            break
        else:
            print(warn("Opción inválida."))

if __name__ == "__main__":
    main()