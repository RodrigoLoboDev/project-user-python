def mostrar_usuarios(usuarios):
    print("=" * 50)
    print("📋 LISTADO DE USUARIOS")
    print("=" * 50)

    for user in usuarios:
        print(f"🆔 ID: {user[0]}")
        print(f"🔗 Handle: @{user[1]}")
        print(f"👤 Nombre: {user[2]}")
        print(f"📧 Email: {user[3]}")
        print(f"🔒 Password Hash: {user[4][3:]}...")  # mostramos solo los primeros caracteres
        print(f"📅 Creado en: {user[5]}")
        print("-" * 50)

    print("✅ Fin del listado")


def mostrar_usuario(usuario: dict):
    """
    Muestra en consola la información detallada de un solo usuario.
    
    Args:
        usuario (dict): Diccionario con claves id, handle, name, email, password_hash, created_at
    """
    print("=" * 50)
    print("👤 INFORMACIÓN DEL USUARIO")
    print("=" * 50)

    print(f"🆔 ID: {usuario['id']}")
    print(f"🔗 Handle: @{usuario['handle']}")
    print(f"👤 Nombre: {usuario['name']}")
    print(f"📧 Email: {usuario['email']}")
    print(f"🔒 Password Hash: {usuario['password_hash'][:3]}...")  # truncamos por seguridad
    print(f"📅 Creado en: {usuario['created_at']}")
    
    print("=" * 50)
    print("✅ Fin de la información")
