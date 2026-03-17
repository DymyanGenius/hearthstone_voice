"""
Запустите этот файл, затем откройте http://localhost:8080/hearthstone_player.html
python start_server.py
"""
import http.server, webbrowser, threading, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args): pass  # silent
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def open_browser():
    import time; time.sleep(0.5)
    webbrowser.open(f'http://localhost:{PORT}/hearthstone_player.html')

threading.Thread(target=open_browser, daemon=True).start()
print(f"Сервер запущен: http://localhost:{PORT}/hearthstone_player.html")
print("Нажмите Ctrl+C для остановки")
http.server.HTTPServer(('', PORT), Handler).serve_forever()
