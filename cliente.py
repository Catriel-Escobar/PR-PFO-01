import socket
import sys

def conectar_servidor():
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect(('localhost', 5000))
        return cliente
    except ConnectionRefusedError:
        print("No se pudo conectar al servidor. Asegúrate de que esté en ejecución.")
        return None
    except Exception as e:
        print(f"Error al conectar: {e}")
        return None

def enviar_mensajes(cliente):
    print("Conectado al servidor. Escribe 'éxito' para salir.")
    
    while True:
        mensaje = input("Mensaje: ")
        
        try:
            cliente.send(mensaje.encode('utf-8'))
            respuesta = cliente.recv(1024).decode('utf-8')
            print(f"Servidor: {respuesta}")
            
            if mensaje.lower() == 'exito':
                print("Cerrando conexión...")
                break
                
        except Exception as e:
            print(f"Error en la comunicación: {e}")
            break

def main():
    cliente = conectar_servidor()
    
    if cliente:
        try:
            enviar_mensajes(cliente)
        finally:
            cliente.close()
    else:
        print("No se pudo establecer conexión con el servidor.")

if __name__ == "__main__":
    main()