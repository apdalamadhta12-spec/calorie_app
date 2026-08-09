import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

HTML_LAYOUT = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>حاسبة السعرات الحرارية</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f1f5f9; padding: 40px; }
        .card { background: white; max-width: 400px; margin: auto; padding: 25px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
        h2 { text-align: center; color: #1e293b; }
        label { display: block; margin-top: 12px; font-weight: bold; }
        input, select { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box; }
        button { background-color: #2563eb; color: white; border: none; padding: 12px; width: 100%; margin-top: 20px; border-radius: 6px; font-weight: bold; cursor: pointer; }
        .result { margin-top: 20px; padding: 12px; background-color: #dcfce7; color: #166534; border-radius: 6px; text-align: center; }
    </style>
</head>
<body>
    <div class="card">
        <h2>🏋️ حاسبة السعرات الحرارية</h2>
        <form method="POST">
            <label>الوزن (كجم):</label>
            <input type="number" name="weight" step="any" required>

            <label>الطول (سم):</label>
            <input type="number" name="height" step="any" required>

            <label>العمر:</label>
            <input type="number" name="age" required>

            <label>الجنس:</label>
            <select name="gender">
                <option value="ذكر">ذكر</option>
                <option value="أنثى">أنثى</option>
            </select>

            <button type="submit">احسب السعرات</button>
        </form>
        {RESULT_BLOCK}
    </div>
</body>
</html>"""

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        response = HTML_LAYOUT.replace('{RESULT_BLOCK}', '')
        self.wfile.write(response.encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = urllib.parse.parse_qs(post_data)

        weight = float(params.get('weight', [0])[0])
        height = float(params.get('height', [0])[0])
        age = int(params.get('age', [0])[0])
        gender = params.get('gender', ['ذكر'])[0]

        if gender == 'ذكر':
            bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
        else:
            bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

        result_html = f'<div class="result"><h3>احتياجك الأساسي: {round(bmr)} سعرة حرارية</h3></div>'
        response = HTML_LAYOUT.replace('{RESULT_BLOCK}', result_html)

        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(response.encode('utf-8'))

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 8000), RequestHandler)
    print("الموقع يعمل الآن! افتح المتصفح واكتب: http://127.0.0.1:8000")
    server.serve_forever()