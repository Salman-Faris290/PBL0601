from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

global appType 
appType = 'Web Service'

SERVER = "http://localhost:5012"

# ── INDEX ─────────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html', appType=appType)

# ── CREATE ────────────────────────────────────────────────────────────────────
@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave', methods=['GET', 'POST'])
def createcarsave():
    fName  = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar      = {"carname": fName, "carbrand": fBrand, "carmodel": fModel, "carprice": fPrice}
    datacar_json = json.dumps(datacar)
    headers      = {'Content-Type': 'application/json', 'Accept': 'text/plain'}

    requests.post(f"{SERVER}/cars/", data=datacar_json, headers=headers)
    return redirect(url_for('readcar'))

# ── READ ──────────────────────────────────────────────────────────────────────
@app.route('/readcar')
def readcar():
    datas = requests.get(f"{SERVER}/cars/")
    rows  = json.loads(datas.text)
    return render_template('readcar.html', rows=rows, appType=appType)

# ── UPDATE (PBL0401 – tambahan) ───────────────────────────────────────────────
@app.route('/updatecar')
def updatecar():
    # Tampilkan semua data agar user bisa memilih ID yang akan di-update
    datas = requests.get(f"{SERVER}/cars/")
    rows  = json.loads(datas.text)
    return render_template('updatecar.html', rows=rows, appType=appType)

@app.route('/updatecarsave', methods=['GET', 'POST'])
def updatecarsave():
    fId    = request.form['carId']
    fName  = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar      = {"carid": fId, "carname": fName, "carbrand": fBrand, "carmodel": fModel, "carprice": fPrice}
    datacar_json = json.dumps(datacar)
    headers      = {'Content-Type': 'application/json', 'Accept': 'text/plain'}

    requests.put(f"{SERVER}/cars/", data=datacar_json, headers=headers)
    return redirect(url_for('readcar'))

# ── DELETE ────────────────────────────────────────────────────────────────────
@app.route('/deletecar')
def deletecar():
    return render_template('deletecar.html', appType=appType)

@app.route('/deletecarsave', methods=['GET', 'POST'])
def deletecarsave():
    fName        = request.form['carName']
    datacar      = {"carname": fName}
    datacar_json = json.dumps(datacar)
    headers      = {'Content-Type': 'application/json', 'Accept': 'text/plain'}

    requests.delete(f"{SERVER}/cars/", data=datacar_json, headers=headers)
    return redirect(url_for('readcar'))

# ── SEARCH (PBL0401 – tambahan) ───────────────────────────────────────────────
@app.route('/searchcar')
def searchcar():
    return render_template('searchcar.html', rows=[], keyword='', appType=appType)

@app.route('/searchcarsave', methods=['GET', 'POST'])
def searchcarsave():
    keyword = request.form.get('keyword', '')
    datas   = requests.get(f"{SERVER}/search", params={'q': keyword})
    rows    = json.loads(datas.text)
    return render_template('searchcar.html', rows=rows, keyword=keyword, appType=appType)

if __name__ == '__main__':
    app.run(
        host  = '0.0.0.0',
        debug = 'True',
        port  = 5011
    )
