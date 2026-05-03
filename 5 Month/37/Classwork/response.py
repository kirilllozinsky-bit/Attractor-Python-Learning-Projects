import typing as t
from os import fstat

class Response:
    HTTP_OK = 200
    HTTP_BAD_REQUEST= 400
    HTTP_NOT_FOUND = 404
    HTTP_INTERNAL_SERVER_ERROR = 500

    ERROR_MESSAGES = {
        HTTP_OK:"OK",
        HTTP_BAD_REQUEST: "Bad Request",
        HTTP_NOT_FOUND: "Not Found",
        HTTP_INTERNAL_SERVER_ERROR: "Internal Server Error",
    }


    def __init__(self, file):
        self.file = file
        self.status = 200
        self.protocol = 'HTTP/1.1'
        self.headers = {}
        self.body = None
        self.path_to_file = None
        self.file_body = None

    def add_header(self, name: str, value:t.Any) -> None:
        self.headers[name] = value


    def _get_status_line(self):
        return f'{self.protocol} {self.status} {self.ERROR_MESSAGES.get(self.status, "Unknown status code")}\r\n'

    def _get_response_headers(self):
        headers = ''

        for name, value in self.headers.items():
            headers += f'{name}: {value}\r\n'

        headers += '\r\n'
        return headers

    def set_body(self, body: str) -> None:
        self.body = body
        body_len = len(body)
        self.add_header('Content_length', body_len)

    def set_file_body(self, file: t.BinaryIO) -> None:
        self.file_body = file
        size = fstat(file.fileno()).st_size
        self.add_header('Content_length', size)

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

