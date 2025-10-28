from flask import Flask, render_template, request

app = Flask(__name__)

ucapan_list = [
    {
        "nama": "Salsa 💖",
        "pesan": (
            "Dalam dunia pendidikan kesehatan, kemampuan praktis sama pentingnya "
            "dengan penguasaan teori. Semangat terus ya, Salsa! Kamu pasti bisa "
            "melewati setiap tantangan OSCE dengan ketenangan dan keyakinan. "
            "Aku bangga banget sama kamu ❤️"
        ),
    }
]

@app.route('/')
def index():
    return render_template('index.html', ucapan_list=ucapan_list)

@app.route('/kirim', methods=['POST'])
def kirim():
    nama = request.form.get('nama')
    pesan = request.form.get('pesan')
    if nama and pesan:
        ucapan_list.append({'nama': nama, 'pesan': pesan})
    return render_template('index.html', ucapan_list=ucapan_list)

if __name__ == '__main__':
    app.run(debug=True)
