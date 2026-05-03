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
        self.path_to_file = ''


        self.parse_request_line()
        self.parse_headers()
        self.parse_body()

    def check_file_object(self) -> None:
        localhost:8000/cat.png
        <static

        file_url = self.file.uri.replace('..', '')

        path = f'./{STATIC_DIR}/{file_url}'

        files = glob(path)

        if files and os.path.isfile(files[0]):
            self.path_to_file = files[0]
            pass



    def parse_request_line(self):
        request_line = self.read_line()
        # self.request_line = request_line.decode().strip()
        self.method, self.uri, self.protocol = request_line.split(" ")


    def read_line(self):
        return self.file.readline().decode().strip()


    def parse_headers(self):
        while True:
            header = self.read_line()

            if header == '':
                break

            header_name, header_value = header.split(': ')
            self.headers[header_name] = header_value


    def parse_body(self):
        if 'Content_Length' not in self.headers:
            return

        content_length = int(self.headers['Content-Length'])
        self.body = self.file.read(content_length)
