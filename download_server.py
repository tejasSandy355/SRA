from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

class DownloadHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()
    
    def do_GET(self):
        if self.path == '/download':
            file_path = '/app/sri-renukamba-production-build-complete.zip'
            if os.path.exists(file_path):
                self.send_response(200)
                self.send_header('Content-Type', 'application/zip')
                self.send_header('Content-Disposition', 'attachment; filename="sri-renukamba-production-build.zip"')
                self.send_header('Content-Length', str(os.path.getsize(file_path)))
                self.end_headers()
                with open(file_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, 'File not found')
        else:
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            html = '''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Download Sri Renukamba Production Build</title>
                <style>
                    body {
                        font-family: Arial, sans-serif;
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        min-height: 100vh;
                        margin: 0;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    }
                    .container {
                        background: white;
                        padding: 3rem;
                        border-radius: 20px;
                        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                        text-align: center;
                        max-width: 500px;
                    }
                    h1 { color: #333; margin-bottom: 1rem; }
                    .file-info {
                        background: #f7fafc;
                        padding: 1.5rem;
                        border-radius: 10px;
                        margin: 1.5rem 0;
                    }
                    .file-info p { margin: 0.5rem 0; color: #666; }
                    .download-btn {
                        background: #667eea;
                        color: white;
                        border: none;
                        padding: 1rem 2rem;
                        font-size: 1.1rem;
                        border-radius: 10px;
                        cursor: pointer;
                        text-decoration: none;
                        display: inline-block;
                        transition: all 0.3s;
                    }
                    .download-btn:hover {
                        background: #5568d3;
                        transform: translateY(-2px);
                        box-shadow: 0 5px 20px rgba(102,126,234,0.4);
                    }
                    .emoji { font-size: 3rem; margin-bottom: 1rem; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="emoji">📦</div>
                    <h1>Sri Renukamba Associates</h1>
                    <h2>Production Build Ready!</h2>
                    
                    <div class="file-info">
                        <p><strong>File:</strong> sri-renukamba-production-build.zip</p>
                        <p><strong>Size:</strong> 2.2 MB</p>
                        <p><strong>Status:</strong> ✅ Ready to Download</p>
                    </div>
                    
                    <a href="/download" class="download-btn">⬇️ Download Build Package</a>
                    
                    <p style="margin-top: 2rem; color: #666; font-size: 0.9rem;">
                        Includes: Production server, static assets, Docker config,<br>
                        deployment guides, and complete documentation
                    </p>
                </div>
            </body>
            </html>
            '''
            self.wfile.write(html.encode())

if __name__ == '__main__':
    PORT = 8080
    server = HTTPServer(('0.0.0.0', PORT), DownloadHandler)
    print(f'Download server running on http://localhost:{PORT}')
    print(f'Direct download: http://localhost:{PORT}/download')
    server.serve_forever()
