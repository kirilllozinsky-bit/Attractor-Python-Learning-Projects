import typing as t
from os import fstat

STATUSES = {
        200: "OK",
        400: "Bad Request",
        404: "Not Found",
        500: "Internal Server Error"
    }

class Response:


    def __init__(self, file):
        self.file = file
        self.status = 200
        self.protocol = 'HTTP/1.1'
        self.headers = {}
        self.body = None
        self.file_body = None

    def change_status(self, status: int) -> None:
        self.status = status

    def add_header(self, name: str, value: t.Any) -> None:
        self.headers[name] = value

    def _get_status_line(self):
        return f'{self.protocol} {self.status} {STATUSES.get(self.status, "Unknown status code")}\r\n'

    def _get_response_headers(self):
        headers = ''

        for name, value in self.headers.items():
            headers += f'{name}: {value}\r\n'

        headers += '\r\n'

        return headers

    def set_body(self, body: str) -> None:
        self.body = body
        if self.body:
            body_len = len(body)
            self.add_header('Content-Length', body_len)
        else:
            self.add_header('Content-Length', '0')

    def set_file_body(self, file: t.BinaryIO) -> None:
        self.file_body = file
        size = fstat(file.fileno()).st_size
        self.add_header('Content-Length', size)

    def _write_file_body(self):
        while True:
            data = self.file_body.read(1024)

            if not data:
                break

            self.file.write(data)

    def send(self) -> None:
        result = ''
        result += self._get_status_line()
        result += self._get_response_headers()

        self.file.write(result.encode())

        if self.body:
            self.file.write(self.body.encode())
        elif self.file_body:
            self._write_file_body()
