import os
import socket
import qrcode
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash

app = Flask(__name__)
app.secret_key = 'lan_share_secret_key'

UPLOAD_FOLDER = 'uploads'
PORT = 8000

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB limit

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('static', exist_ok=True)


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'


def generate_qr(url):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=8,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color='black', back_color='white')
    img.save('static/qr.png')


LOCAL_IP = get_local_ip()
SERVER_URL = f'http://{LOCAL_IP}:{PORT}'
generate_qr(SERVER_URL)


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', ip=LOCAL_IP, port=PORT, url=SERVER_URL)


@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('No file selected', 'error')
        return redirect(url_for('index'))
    files = request.files.getlist('file')
    uploaded = 0
    for file in files:
        if file.filename:
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], file.filename))
            uploaded += 1
    if uploaded:
        flash(f'Successfully uploaded {uploaded} file(s)!', 'success')
    else:
        flash('No valid files found', 'error')
    return redirect(url_for('index'))


@app.route('/files')
def list_files():
    file_list = []
    for filename in os.listdir(app.config['UPLOAD_FOLDER']):
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.isfile(filepath):
            size = os.path.getsize(filepath)
            mtime = os.path.getmtime(filepath)
            if size < 1024:
                size_str = f'{size} B'
            elif size < 1024 * 1024:
                size_str = f'{size / 1024:.1f} KB'
            else:
                size_str = f'{size / (1024 * 1024):.1f} MB'
            file_list.append({
                'name': filename,
                'size': size_str,
                'raw_time': mtime,
            })
    file_list.sort(key=lambda x: x['raw_time'], reverse=True)
    return render_template('files.html', files=file_list)


@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)


@app.route('/view/<filename>')
def view_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/delete/<filename>')
def delete_file(filename):
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        flash(f'Deleted {filename}', 'success')
    return redirect(url_for('list_files'))


if __name__ == '__main__':
    print(f'Server starting on http://{LOCAL_IP}:{PORT}')
    app.run(host='0.0.0.0', port=PORT, debug=True)