from urllib.parse import parse_qs
from glob import glob
import os

STATIC_DIR = 'images'

class Request:
    def __init__(self, file):
        self.file = file
        self.method = None
        self.uri = None
        self.protocol = None
        self.headers = {}
        self.body = None
        self.path_to_file = None

        self.parse_request_line()
        self.parse_headers()
        self.parse_body()
        self.check_file_object()

    def check_file_object(self):
        file_uri = self.uri.replace('..', '')
        path = f'./{STATIC_DIR}/{file_uri}'
        files = glob(path)

        if files and os.path.isfile(files[0]):
            self.path_to_file = files[0]

        # print('URI:', self.uri)
        # print('PATH:', path)
        # print('FOUND FILES:', files)

    def parse_request_line(self):
        request_line = self.read_line()
        self.method, self.uri, self.protocol = request_line.split(' ')

    def parse_headers(self):
        while True:
            header = self.read_line()

            if header == '':
                break

            header_name, header_value = header.split(': ')

            self.headers[header_name] = header_value

    def parse_body(self):
        if 'Content-Length' not in self.headers:
            return

        content_length = int(self.headers['Content-Length'])
        body = self.file.read(content_length)
        self.body = parse_qs(body.decode().strip())

    def read_line(self):
        return self.file.readline().decode().strip()
