import socket

def client_http_simple(host, path):
    port = 8080

    try : 
        #creation du socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        #connexion au serveur
        print(f"Connexion à {host}...")
        client_socket.connect((host, port))

        #Construction de la requête HTTP GET
        request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"

        #Envoi de la requête
        client_socket.send(request.encode('utf-8'))

        #Réception de la réponse
        response = b""
        while True:
            part = client_socket.recv(4096)
            if not part:
                break
            response += part

        #affichage de la réponse
        print ("\n---Réponse du serveur---\n")
        print(response.decode('utf-8', errors="replace"))

        #gestion simplde des erreurs
        if  b"404 Not Found" in response or b"401" in response:
            print("Erreur 404 : Ressource non trouvée.")
        
        client_socket.close()

    except Exception as e:
        print(f"Une erreur est survenue : {e}")

# Exemple d'utilisation
if __name__=="__main__":
    client_http_simple("127.0.0.1", "/")