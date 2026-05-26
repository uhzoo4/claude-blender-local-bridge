bl_info = {
    "name": "Claude Blender Local Bridge",
    "author": "Hansharaj Das",
    "version": (1, 2),
    "blender": (3, 0, 0),
    "location": "Background",
    "description": "A lightweight local bridge for Claude Desktop and Blender.",
    "category": "Development",
}

import bpy
import threading
import json
import queue
from http.server import BaseHTTPRequestHandler, HTTPServer

execution_queue = queue.Queue()
httpd = None
server_thread = None

class ClaudeHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_len = int(self.headers.get('Content-Length', 0))
        post_body = self.rfile.read(content_len)

        try:
            data = json.loads(post_body.decode('utf-8'))
            code = data.get('code', '') if isinstance(data, dict) else str(data)

            if code:
                execution_queue.put(code)

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"status":"success","result":"Code queued"}')

        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(f'{{"error":"{str(e)}"}}'.encode())

    def log_message(self, format, *args):
        pass

def start_server():
    global httpd, server_thread
    if httpd is None:
        httpd = HTTPServer(('127.0.0.1', 9876), ClaudeHandler)
        server_thread = threading.Thread(target=httpd.serve_forever)
        server_thread.daemon = True
        server_thread.start()
        print("Claude Blender Bridge listening on localhost:9876")

def stop_server():
    global httpd
    if httpd is not None:
        httpd.shutdown()
        httpd = None
        print("Claude Blender Bridge stopped.")

def process_queue():
    while not execution_queue.empty():
        code = execution_queue.get()
        try:
            exec(code, {"bpy": bpy})
            print("Claude code executed successfully.")
        except Exception as e:
            print(f"Claude code error: {e}")
    return 0.5

def register():
    start_server()
    bpy.app.timers.register(process_queue)

def unregister():
    stop_server()
    if bpy.app.timers.is_registered(process_queue):
        bpy.app.timers.unregister(process_queue)

if __name__ == "__main__":
    register()
