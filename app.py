from flask import Flask, render_template
import random as r
#pip install flask
#python app.py

app = Flask(__name__)
dijaki=["Aljaž","Bine","Cene", "Žiga"]

def hello_world():
    dijak = r.choice(dijaki)
    ocena = r.randint(1,5)
    return render_template("index.html", naslov = "Najboljša stran <3",
                            dijakHTML = dijak, ocenaHTML = ocena)


imena = [
    "Chinedu", "Oluchi", "Emeka", "Ngozi", "Ifeanyi",
    "Adaeze", "Chuka", "Amaka", "Obinna", "Nneka",
    "Uche", "Funke", "Kelechi", "Bisi", "Tunde",
    "Chioma", "Efe", "Chibuzo", "Yemi", "Zainab"
]

priimki = [
    "Okafor", "Adeyemi", "Ogunleye", "Chukwu", "Abiola",
    "Ibrahim", "Eze", "Balogun", "Onyeka", "Okoro",
    "Abdullahi", "Nwankwo", "Adewale", "Uche", "Olawale"
]

kraji_rojstva = [
    "Lagos", "Abuja", "Kano", "Ibadan", "Port Harcourt",
    "Benin City", "Enugu", "Zaria", "Jos", "Kaduna"
]

@app.route("/randomOseba")
def rndOseba():
        imena =r.choice(dijaki)
        priimki=r.choice(dijaki)
        starost = r.randint(18,70)
        return render_template("page2.html", naslov = "Druga stran dijaki",
                       imenaHTML = imena, priimkiHTML = priimki, starostHTML = starost)

app.run(debug=True, port =7777)