from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder='templates', static_folder='static')

# Predefined responses
responses = {
    "sd": {
        "agama": {
            "materi": "Untuk tingkat SD, pelajaran Agama Islam mencakup rukun iman dan rukun islam.",
            "bacaan": "Bacaan SD Agama: Kisah Nabi Ibrahim.",
            "kuis": "Kuis SD Agama: Apa ibu kota Arab Saudi?"
        },
        "umum": {
            "materi": "Untuk tingkat SD, pelajaran umum mencakup matematika dasar, bahasa Indonesia, dan ilmu pengetahuan alam.",
            "bacaan": "Bacaan SD Umum: Cerita tentang penemuan listrik.",
            "kuis": "Kuis SD Umum: 2 + 2 = ?"
        },
        "pancasila": {
            "materi": "Untuk tingkat SD, Pancasila diajarkan melalui cerita dan contoh perilaku sehari-hari.",
            "bacaan": "Bacaan SD Pancasila: Cerita tentang gotong royong di desa.",
            "kuis": "Kuis SD Pancasila: Apa lambang sila pertama?"
        }
    },
    "smp": {
        "agama": {
            "materi": "Untuk tingkat SMP, pelajaran Agama Islam membahas sejarah nabi dan fiqih dasar.",
            "bacaan": "Bacaan SMP Agama: Sejarah singkat Perang Badar.",
            "kuis": "Kuis SMP Agama: Sebutkan 5 rukun Islam."
        },
        "umum": {
            "materi": "Untuk tingkat SMP, pelajaran umum meliputi aljabar, fisika dasar, dan bahasa Inggris.",
            "bacaan": "Bacaan SMP Umum: Penjelasan tentang hukum Newton.",
            "kuis": "Kuis SMP Umum: x + 5 = 10. Berapa nilai x?"
        },
        "pancasila": {
            "materi": "Untuk tingkat SMP, Pancasila dipelajari lebih dalam, termasuk butir-butir pengamalannya.",
            "bacaan": "Bacaan SMP Pancasila: Penjelasan tentang Bhinneka Tunggal Ika.",
            "kuis": "Kuis SMP Pancasila: Sebutkan 3 contoh pengamalan sila ke-2."
        }
    },
    "sma": {
        "agama": {
            "materi": "Untuk tingkat SMA, pelajaran Agama Islam mendalami tafsir Al-Qur'an dan hadits.",
            "bacaan": "Bacaan SMA Agama: Tafsir singkat surat Al-Fatihah.",
            "kuis": "Kuis SMA Agama: Jelaskan perbedaan antara hadits shahih dan dhaif."
        },
        "umum": {
            "materi": "Untuk tingkat SMA, pelajaran umum mencakup kalkulus, kimia, biologi, dan sastra.",
            "bacaan": "Bacaan SMA Umum: Pengenalan teori relativitas Einstein.",
            "kuis": "Kuis SMA Umum: Apa rumus kimia untuk air?"
        },
        "pancasila": {
            "materi": "Untuk tingkat SMA, Pancasila dibahas dalam konteks filsafat dan ideologi negara.",
            "bacaan": "Bacaan SMA Pancasila: Peran Pancasila sebagai ideologi terbuka.",
            "kuis": "Kuis SMA Pancasila: Jelaskan hubungan antara Pancasila dan UUD 1945."
        }
    },
    "default": "Maaf, saya tidak mengerti. Bisa sebutkan jenjang (SD/SMP/SMA) dan mata pelajaran (Agama/Umum/Pancasila)? Anda juga bisa meminta 'bacaan' atau 'kuis'."
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json['message'].lower()
    bot_response = responses["default"]

    level = None
    if "sd" in user_message:
        level = "sd"
    elif "smp" in user_message:
        level = "smp"
    elif "sma" in user_message:
        level = "sma"

    if level:
        subject = None
        if "agama" in user_message:
            subject = "agama"
        elif "umum" in user_message:
            subject = "umum"
        elif "pancasila" in user_message:
            subject = "pancasila"

        if subject:
            if "bacaan" in user_message:
                bot_response = responses[level][subject]["bacaan"]
            elif "kuis" in user_message:
                bot_response = responses[level][subject]["kuis"]
            else:
                bot_response = responses[level][subject]["materi"]
        else:
            bot_response = f"Mata pelajaran apa untuk tingkat {level.upper()} yang ingin kamu tanyakan? (Agama/Umum/Pancasila)"


    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
