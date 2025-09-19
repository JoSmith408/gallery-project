#!/usr/bin/env python3
"""
Simple Python server for Nathan Addley's Art Gallery
Run with: python3 serve.py
"""
import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

# Configuration
PORT = 8080
DIRECTORY = Path(__file__).parent

class GalleryHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)
    
    def end_headers(self):
        # Disable caching for development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def main():
    """Start the gallery server"""
    os.chdir(DIRECTORY)
    
    with socketserver.TCPServer(("", PORT), GalleryHTTPRequestHandler) as httpd:
        print(f"🎨 Nathan Addley's Art Gallery Server")
        print(f"📂 Serving files from: {DIRECTORY}")
        print(f"🌐 Gallery available at: http://localhost:{PORT}")
        print(f"🖼️  Direct gallery link: http://localhost:{PORT}/images.html")
        print("💡 Press Ctrl+C to stop the server")
        print("-" * 50)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Gallery server stopped")

if __name__ == "__main__":
    main()