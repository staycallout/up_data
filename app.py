from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DB_NAME = 'database.db'

# --- Buat database jika belum ada ---
def init_db():
    if not os.path.exists(DB_NAME):
        with sqlite3.connect(DB_NAME) as conn:
            c = conn.cursor()
            c.execute('''
                CREATE TABLE mahasiswa (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nama TEXT NOT NULL,
                    nim TEXT NOT NULL,
                    jurusan TEXT NOT NULL
                )
            ''')
            conn.commit()

# --- Halaman utama: daftar data ---
@app.route('/')
def index():
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute('SELECT * FROM mahasiswa')
        data = c.fetchall()
    return render_template('list.html', data=data)

# --- Form tambah data ---
@app.route('/tambah')
def tambah():
    return render_template('index.html')

# --- Simpan data baru ---
@app.route('/simpan', methods=['POST'])
def simpan():
    nama = request.form['nama']
    nim = request.form['nim']
    jurusan = request.form['jurusan']
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute('INSERT INTO mahasiswa (nama, nim, jurusan) VALUES (?, ?, ?)', (nama, nim, jurusan))
        conn.commit()
    return redirect(url_for('index'))

# --- Edit data ---
@app.route('/edit/<int:id>')
def edit(id):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute('SELECT * FROM mahasiswa WHERE id = ?', (id,))
        data = c.fetchone()
    return render_template('edit.html', data=data)

@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    nama = request.form['nama']
    nim = request.form['nim']
    jurusan = request.form['jurusan']
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute('UPDATE mahasiswa SET nama=?, nim=?, jurusan=? WHERE id=?', (nama, nim, jurusan, id))
        conn.commit()
    return redirect(url_for('index'))

# --- Hapus data ---
@app.route('/hapus/<int:id>')
def hapus(id):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute('DELETE FROM mahasiswa WHERE id=?', (id,))
        conn.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
