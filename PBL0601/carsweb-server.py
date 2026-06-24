from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse 

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "Server Ready"

@app.route('/read')
def readdata():
    rows = TBCarsWeb.select()    
    datas = []
    for row in rows:
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice
        })
    return jsonify(datas)

# ── SEARCH endpoint: GET /search?q=keyword ──────────────────────────────────
@app.route('/search')
def searchdata():
    from flask import request
    keyword = request.args.get('q', '')
    rows = TBCarsWeb.select().where(
        TBCarsWeb.carname.contains(keyword) |
        TBCarsWeb.carbrand.contains(keyword) |
        TBCarsWeb.carmodel.contains(keyword)
    )
    datas = []
    for row in rows:
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice
        })
    return jsonify(datas)

# ── CAR Resource: CRUD (GET, POST, PUT, DELETE) ──────────────────────────────
class CAR(Resource):
    # READ ALL
    def get(self):
        rows = TBCarsWeb.select()    
        datas = []
        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })
        return jsonify(datas)

    # CREATE
    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserAmbilData = parserData.parse_args()

        TBCarsWeb.create(
            carname  = parserAmbilData.get('carname'),
            carbrand = parserAmbilData.get('carbrand'), 
            carmodel = parserAmbilData.get('carmodel'),
            carprice = parserAmbilData.get('carprice')
        )

        rows = TBCarsWeb.select()    
        datas = []
        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })
        return jsonify(datas)

    # UPDATE  (PBL0401 – tambahan)
    def put(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carid')
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserAmbilData = parserData.parse_args()

        fId    = parserAmbilData.get('carid')
        fName  = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')

        car_update = TBCarsWeb.update(
            carname  = fName,
            carbrand = fBrand,
            carmodel = fModel,
            carprice = fPrice
        ).where(TBCarsWeb.id == fId)
        car_update.execute()

        rows = TBCarsWeb.select()    
        datas = []
        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })
        return jsonify(datas)

    # DELETE
    def delete(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname') 

        car_delete = TBCarsWeb.delete().where(TBCarsWeb.carname == fName)
        car_delete.execute()

        rows = TBCarsWeb.select()    
        datas = []
        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })
        return jsonify(datas)

api.add_resource(CAR, '/cars/', endpoint="cars/")

if __name__ == '__main__':
    create_tables()
    app.run(
        host  = '0.0.0.0',
        debug = 'True',
        port  = 5012
    )
