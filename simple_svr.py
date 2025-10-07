from http.server import HTTPServer, BaseHTTPRequestHandler
from http import HTTPStatus
import os

class SimpleServer(BaseHTTPRequestHandler):
    def do_POST(self):
        endpoint = self.path
        if endpoint == "/message":
            data_ = self.read_body()
            print(data_)
            self.respond(HTTPStatus.OK, b"OKAYuyy")

        elif endpoint == "/stream_data":
            data_ = self.read_body()
            print("Bytes recieved : ", len(data_))
            self.respond(HTTPStatus.OK, b"OK")

        else:
            self.respond(HTTPStatus.NOT_FOUND, b"")

    def do_GET(self):
        endpoint = self.path
        requested_file = os.path.basename(endpoint)
        if endpoint == "/":
            with open("templates/index.html", "rb") as fp:
                self.respond(HTTPStatus.OK, fp.read())

        elif requested_file and os.path.exists(f"static/{requested_file}") and os.path.isfile(f"static/{requested_file}"):
            with open(f"static/{requested_file}", "rb") as fp:
                content_type = "text/html"
                if requested_file.endswith(".css"):
                    content_type = "text/css"
                elif requested_file.endswith(".js"):
                    content_type = "text/javascript"
                elif requested_file.endswith(".png"):
                    content_type = "image/png"
                elif requested_file.endswith(".jpg") or requested_file.endswith(".jpeg"):
                    content_type = "image/jpeg"
                self.respond(HTTPStatus.OK, fp.read(), content_type)

        else:
            self.respond(HTTPStatus.NOT_FOUND, b"<h2>404 Not found</h2>")

    def read_body(self) -> bytes:
        data_len = self.headers.get("content-length")
        if data_len.isnumeric():
            return self.rfile.read(int(data_len))
        else:
            return b""

    def respond(self, code, body:bytes, content_type="text/html"):
        self.send_response(code)
        self.send_header("content-type", content_type)
        self.end_headers()
        self.wfile.write(body)
    

server_ = HTTPServer(("127.0.0.1", 8080), SimpleServer)
print("SERVER RUNNING")
server_.serve_forever()