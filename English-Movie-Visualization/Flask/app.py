import os
import time
import random
import json
from flask import Flask, request, jsonify, send_from_directory
# from flask_sqlalchemy import SQLAlchemy
# from flask_marshmallow import Marshmallow
from sqlalchemy.sql import func
import logging
from base.core import db


from base.code import ResponseCode
# from base.core import JSONEncoder
from base.response import ResMsg
from api.testApi import bp
from api.userApi import userBp
from api.movieApi import movieBp
from api.orderApi import orderBp
from api.baiduApi import idocr
# from api.alipayApi import payBp
# from deeplearning.predict_lstm import sentimentalAnalysis_single
from api.gemini_service import analyze_sentiment_gemini, get_chatbot_response
from models.movie import getWords
from utils.smsutil import Sms
from custom_json_encoder import CustomJSONEncoder

# Initialize Flask app
app = Flask(__name__)
app.json_encoder = CustomJSONEncoder

# Configure the app
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'mysql+pymysql://root:123456@localhost:3306/flask_douban_comment?charset=utf8mb4')

if app.config['SQLALCHEMY_DATABASE_URI'].startswith("postgres://"):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace("postgres://", "postgresql://", 1)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_AS_ASCII'] = False
app.config['SECRET_KEY'] = 'KJDFLSjfldskj'
app.config['UPLOAD_FOLDER'] = 'upload'

# Initialize extensions
db.init_app(app)

# Register blueprints
app.register_blueprint(bp, url_prefix='/test')
app.register_blueprint(userBp, url_prefix='/user')
app.register_blueprint(movieBp, url_prefix='/movie')
# app.register_blueprint(payBp, url_prefix='/alipay')
app.register_blueprint(orderBp, url_prefix='/order')

# Logging configuration
handler = logging.FileHandler('./error.log', encoding='UTF-8')
logging_format = logging.Formatter('%(asctime)s - %(levelname)s - %(filename)s - %(funcName)s - %(lineno)s - %(message)s')
handler.setFormatter(logging_format)
app.logger.addHandler(handler)

# Helper function to check allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'png', 'jpg', 'xls', 'JPG', 'PNG', 'gif', 'GIF'}
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1] in ALLOWED_EXTENSIONS

# Routes
@app.route('/')
def index():
    return {"message": "Hello, World!"}

@app.route('/test')
def test():
    res = ResMsg()
    test_dict = dict(name="zhang", age=19)
    res.update(data=test_dict, code=0)
    return res.data

@app.route('/file/upload', methods=['POST'], strict_slashes=False)
def api_upload():
    res = ResMsg()
    file_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), app.config['UPLOAD_FOLDER'])
    if not os.path.exists(file_dir):
        os.makedirs(file_dir)
    f = request.files['myfile']
    if f and allowed_file(f.filename):
        fname = f.filename
        ext = fname.rsplit('.', 1)[1]
        new_filename = f"{int(time.time())}.{ext}"
        f.save(os.path.join(file_dir, new_filename))
        res.update(data=new_filename, code=0)
    else:
        res.update(msg="Invalid file type", code=-1)
    return res.data

@app.route('/file/idocr', methods=['POST'], strict_slashes=False)
def api_id_ocr():
    res = ResMsg()
    file_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), app.config['UPLOAD_FOLDER'])
    if not os.path.exists(file_dir):
        os.makedirs(file_dir)
    f = request.files['myfile']
    if f and allowed_file(f.filename):
        fname = f.filename
        ext = fname.rsplit('.', 1)[1]
        new_filename = f"{int(time.time())}.{ext}"
        f.save(os.path.join(file_dir, new_filename))
        idno, name = idocr(os.path.join(file_dir, new_filename))
        res.update(data=dict(idno=idno, pic=new_filename, name=name), code=0)
    else:
        res.update(msg="Invalid file type", code=-1)
    return res.data

@app.route('/file/download/<filename>/')
def api_download(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=False)

@app.route('/sms/sendSms', methods=['POST'])
def sendSms():
    res = ResMsg()
    phone = request.json['phone']
    code = random.randint(100000, 999999)
    response = json.loads(Sms().sendCode(phone, code))
    if response['Code'] == "OK":
        res.update(msg="发送成功", code=0, data=code)
    else:
        res.update(msg="发送失败", code=-1)
    return res.data

@app.route('/deeplearning/senti_single', methods=['POST'])
def senti_single():
    res = ResMsg()
    data = request.json['data']
    # 切换为 Gemini 分析
    result = analyze_sentiment_gemini(data)
    res.update(msg="Success", code=0, data=result)
    return res.data

@app.route('/chatbot/chat', methods=['POST'], strict_slashes=False)
def chatbot_chat():
    res = ResMsg()
    try:
        message = request.json.get('message', '')
        history = request.json.get('history', [])
        response = get_chatbot_response(message, history)
        res.update(msg="Success", code=0, data=response)
    except Exception as e:
        app.logger.error(f"Chatbot Error: {str(e)}")
        res.update(msg=str(e), code=-1)
    return res.data

@app.errorhandler(500)
def special_exception_handler(error):
    app.logger.error(error)
    return '请联系管理员', 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
