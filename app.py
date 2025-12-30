from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # Ambil data dari form
        nama = request.form.get('nama')
        usia = request.form.get('usia')
        email = request.form.get('email')
        pesan = request.form.get('pesan', '')
        
        # Kirim ke result.html
        return render_template('result.html', 
                             nama=nama, 
                             usia=usia, 
                             email=email, 
                             pesan=pesan)
    
    # Tampilkan form
    return render_template('index.html')

if __name__ == '__main__':
    print("✅ Server berjalan di http://localhost:5000")
    app.run(debug=True)