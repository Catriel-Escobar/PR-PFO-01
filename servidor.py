import socket
import sqlite3
import datetime
from threading import Thread

def inicializar_db():
    conn = sqlite3.connect('chat.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS mensajes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        contenido TEXT,
        fecha_envio TIMESTAMP,
        ip_cliente TEXT
    )
    ''')
    conn.commit()
    conn.close()

def guardar_mensaje(contenido, ip_cliente):
    try:
        conn = sqlite3.connect('chat.db')
        cursor = conn.cursor()
        fecha = datetime.datetime.now()
        cursor.execute(
            "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
            (contenido, fecha, ip_cliente)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error al guardar en la base de datos: {e}")
        return False

def inicializar_socket():
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.bind(('localhost', 5000))
        servidor.listen(5)
        print("Servidor iniciado en localhost:5000")
        return servidor
    except OSError as e:
        print(f"Error al iniciar el servidor: {e}")
        return None

def manejar_cliente(cliente_socket, direccion):
    ip_cliente = direccion[0]
    print(f"Conexión establecida con {ip_cliente}")
    
    while True:
        try:
            mensaje = cliente_socket.recv(1024).decode('utf-8')
            if not mensaje:
                break
                
            print(f"Mensaje recibido de {ip_cliente}: {mensaje}")
            
            if guardar_mensaje(mensaje, ip_cliente):
                respuesta = f"Mensaje recibido: {mensaje}"
            else:
                respuesta = "Error al procesar el mensaje"
                
            cliente_socket.send(respuesta.encode('utf-8'))
            
        except Exception as e:
            print(f"Error en la comunicación con {ip_cliente}: {e}")
            break
    
    cliente_socket.close()
    print(f"Conexión cerrada con {ip_cliente}")

def main():
    inicializar_db()
    servidor = inicializar_socket()
    
    if not servidor:
        return
    
    try:
        while True:
            cliente_socket, direccion = servidor.accept()
            thread = Thread(target=manejar_cliente, args=(cliente_socket, direccion))
            thread.daemon = True
            thread.start()
    except KeyboardInterrupt:
        print("Servidor detenido por el usuario")
    except Exception as e:
        print(f"Error inesperado: {e}")
    finally:
        servidor.close()

if __name__ == "__main__":
    main()