# -*- codeing = utf-8 -*-
# 

# 2/18 17:06
# 
# @File: movieApi.py.py
# @Desc:
import json
import jieba
from flask_marshmallow import Marshmallow
from marshmallow import fields

from base.core import db
ma = Marshmallow()

# 这里定义的电影的模型，和数据库的映射关系
# 字段是和数据库一致的
class Movie(db.Model):
    __tablename__ = 'movies2'
    id = db.Column(db.Integer, autoincrement=True, primary_key=True)
    douban_id = db.Column(db.String(255))
    cover = db.Column(db.String(255))
    name = db.Column(db.String(255))
    alias = db.Column(db.String(255))
    douban_score = db.Column(db.DECIMAL)
    douban_votes = db.Column(db.Integer)
    directors = db.Column(db.String(255))
    actors = db.Column(db.String(255))
    year = db.Column(db.String(255))
    regions = db.Column(db.String(255))
    genres = db.Column(db.String(255))
    storyline = db.Column(db.String(255))  #
    release_date = db.Column(db.String(255))  #

# 定义Marchmallow封装json用的类
class MovieSchema(ma.Schema):
    id = fields.Int(dump_only=True)
    douban_id = fields.Str(allow_none=True)
    cover = fields.Str(allow_none=True)
    name = fields.Str(allow_none=True)
    alias = fields.Str(allow_none=True)
    douban_score = fields.Decimal(as_string=True, allow_none=True)
    douban_votes = fields.Int(allow_none=True)
    directors = fields.Str(allow_none=True)
    actors = fields.Str(allow_none=True)
    year = fields.Str(allow_none=True)
    regions = fields.Str(allow_none=True)
    genres = fields.Str(allow_none=True)
    storyline = fields.Str(allow_none=True)
    release_date = fields.Str(allow_none=True)

movie_schema = MovieSchema(many=True)

# jieba分词接口，用来分词， movieApi里的getWordCut方法会调用这个
def getWords():
    intros = db.session.query(Movie).all()
    text = ""
    for i in intros:
        # print(i.intro)  # 每一行
        if i.storyline is not None:
            text = text + i.storyline

    word_count = dict()
    words = jieba.cut(text)
    for word in words:
        if word not in word_count:
            word_count[word] = 1
        else:
            word_count[word] += 1

    # 词频顺序进行排序，以元祖形式存储
    word_count_sorted = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    # print(word_count_sorted)

    # 过滤结果中的标点符号和单词
    word_count_sorted = filter(lambda x: len(x[0]) > 1, word_count_sorted)
    # print(word_count_sorted)

    # 元组转json
    result = json.dumps(dict(word_count_sorted), ensure_ascii=False)
    # result = json.dumps(dict(word_count_sorted), ensure_ascii=False)
    print(json.loads(result))
    result = json.loads(result)
    return result
