from http.server import HTTPServer, SimpleHTTPRequestHandler
import ssl

# Adresse et port du serveur
server_address = ('localhost', 4443)

# Créer le serveur HTTP
httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)

# Créer un contexte SSL/TLS sécurisé
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(
    certfile="certificates/server_cert.pem",
    keyfile="certificates/server_key.pem"
)

# Associer le contexte SSL au serveur
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print("Serveur HTTPS démarre : https://localhost:4443")
httpd.serve_forever()
