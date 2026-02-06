import socket
import os

def serveur_http_simple():
    host = '127.0.0.1' # localhost
    port = 8080
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server_socket.bind((host, port))
        server_socket.listen(5) # File d'attente de 5
        print(f"Serveur écoute sur http://{host}:{port} ...")
        
        while True:
            # Attente de connexion
            client_sock, address = server_socket.accept()
            print(f"Connexion reçue de {address}")
            
            # Réception de la requête
            request_data = client_sock.recv(1024).decode('utf-8')

            # Parsing simple pour trouver le fichier
            try:
                first_line = request_data.split('\n')[0]
                filename = first_line.split(' ')[1] # Prend le 2ème élément
                
                if filename == '/':
                    filename = '/index.html' # Fichier par défaut
                
                # Enlever le '/' au début pour le chemin local
                filepath = filename.lstrip('/')
                
                # Vérifier si fichier existe
                if os.path.exists(filepath):
                    with open(filepath, 'rb') as f:
                        content = f.read()
                    
                    # Construction Réponse 200 OK
                    header = "HTTP/1.1 200 OK\r\n"
                    header += "Content-Type: text/html\r\n"
                    header += f"Content-Length: {len(content)}\r\n"
                    header += "\r\n" # Ligne vide obligatoire
                    
                    client_sock.send(header.encode('utf-8') + content)
                else:
                    # Gestion Erreur (Fichier non trouvé) 
                    msg = "<h1>401 - Fichier introuvable</h1>"
                    header = "HTTP/1.1 401 Not Found\r\n" # Ou 404
                    header += "Content-Type: text/html\r\n"
                    header += "\r\n"
                    client_sock.send(header.encode('utf-8') + msg.encode('utf-8'))
                    
            except Exception as e:
                print(f"Erreur de traitement : {e}")
            
            client_sock.close()
            
    except KeyboardInterrupt:
        print("\nArrêt du serveur.")
    finally:
        server_socket.close()

if __name__ == "__main__":
    serveur_http_simple()