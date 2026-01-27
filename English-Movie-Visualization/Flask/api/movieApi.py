# -*- codeing = utf-8 -*-
# @File :movieApi.py
# #Desc :API endpoints for movie-related data and recommendations

import operator
from flask import Blueprint, request
from sqlalchemy import func
from sqlalchemy.sql import label

from algorithm import ItemCF, UserCF
from base.code import ResponseCode, ResponseMessage
from base.core import db
from base.response import ResMsg
from models.comments import Comment, comment_schema
from models.model import chart_data
from models.movie import getWords, Movie, movie_schema

# Blueprint provides a prefix for all routes in this module (e.g., /movie/getWordCut)
movieBp = Blueprint("movie", __name__)

# Word cloud interface: calls Jieba segmentation for the frontend word cloud visualization
@movieBp.route('/getWordCut', methods=["GET"])
def getWordCut():
    res = ResMsg()
    result = getWords()
    res.update(code=ResponseCode.SUCCESS, data=result)
    return res.data

# Search interface for the movie library, supports 'keyword' parameter
@movieBp.route('/get', methods=["GET"])
def get():
    res = ResMsg()
    keyword = request.args.get('keyword')
    if keyword is None:
        keyword = ""
    result = db.session.query(Movie).filter(Movie.name.like('%' + keyword + '%')).order_by(Movie.douban_score.desc()).all()[:100]
    data = movie_schema.dump(result)
    res.update(code=ResponseCode.SUCCESS, data=data)
    return res.data

# Get Hot movies based on rating (currently filtered for Sci-Fi by default)
@movieBp.route('/getHot', methods=["GET"])
def getHot():
    res = ResMsg()
    # Original: order by score
    # result = db.session.query(Movie).order_by(Movie.douban_score.desc()).all()[:4]
    
    # Filtered for Sci-Fi movies with highest ratings
    result = db.session.query(Movie).filter(Movie.genres.like('%科幻%')).order_by(Movie.douban_score.desc()).all()[:4]
    
    data = movie_schema.dump(result)
    res.update(code=ResponseCode.SUCCESS, data=data)
    return res.data

# Placeholder recommendation interface (returns high-rated Sci-Fi)
@movieBp.route('/getRec', methods=["GET"])
def getRec():
    res = ResMsg()
    result = db.session.query(Movie).filter(Movie.genres.like('%科幻%')).order_by(Movie.douban_score.desc()).all()[:4]
    data = movie_schema.dump(result)
    res.update(code=ResponseCode.SUCCESS, data=data)
    return res.data

# Historical release statistics across different genres
@movieBp.route('/getChart1', methods=["GET"])
def getChart1():
    res = ResMsg()
    all_movies = []
    action = []
    scifi = []
    romance = []
    comedy = []
    ranges = [('1900', '1950'), ('1950', '1960'), ('1960', '1970'), ('1970', '1980'), ('1980', '1990'),
              ('1990', '2000'), ('2000', '2010'), ('2010', '2020'), ('2020', '2030')]
    for r in ranges:
        cnt = db.session.query(Movie).filter(Movie.year >= r[0], Movie.year < r[1]).count()
        dzcnt = db.session.query(Movie).filter(Movie.genres.like('%动作%'), Movie.year >= r[0], Movie.year < r[1]).count()
        khcnt = db.session.query(Movie).filter(Movie.genres.like('%科幻%'), Movie.year >= r[0], Movie.year < r[1]).count()
        aqcnt = db.session.query(Movie).filter(Movie.genres.like('%爱情%'), Movie.year >= r[0], Movie.year < r[1]).count()
        xjcnt = db.session.query(Movie).filter(Movie.genres.like('%喜剧%'), Movie.year >= r[0], Movie.year < r[1]).count()

        all_movies.append(dict(name=r[0] + '-' + r[1], value=cnt))
        action.append(dict(name=r[0] + '-' + r[1], value=dzcnt))
        scifi.append(dict(name=r[0] + '-' + r[1], value=khcnt))
        romance.append(dict(name=r[0] + '-' + r[1], value=aqcnt))
        comedy.append(dict(name=r[0] + '-' + r[1], value=xjcnt))
        
    res.update(code=ResponseCode.SUCCESS, data=dict(all=all_movies, kh=scifi, dz=action, aq=romance, xj=comedy))
    return res.data

# Area chart data interface
@movieBp.route('/getAreaChart', methods=["GET"])
def getAreaChart():
    res = ResMsg()
    data_list = []
    ranges = [('1900', '1970'), ('1970', '1990'), ('1990', '2000'), ('2000', '2010'), ('2010', '2020')]
    for r in ranges:
        cnt = db.session.query(Movie).filter(Movie.year >= r[0], Movie.year < r[1]).count()
        data_list.append(dict(name=r[0] + '-' + r[1], value=cnt))
    res.update(code=ResponseCode.SUCCESS, data=dict(kh=data_list))
    return res.data

# Yearly statistics (2001-2020)
@movieBp.route('/getChart2', methods=["GET"])
def getChart2():
    res = ResMsg()
    datas = []
    for i in range(2001, 2021):
        cnt = db.session.query(Movie).filter(Movie.year == i).count()
        datas.append(dict(name=i, value=cnt))
    res.update(code=ResponseCode.SUCCESS, data=datas)
    return res.data

# Group by year statistics
@movieBp.route('/getChart3', methods=["GET"])
def getChart3():
    res = ResMsg()
    result = db.session.query(Movie.year.label('name'), func.count('*').label('value')).group_by(Movie.year).order_by(
        Movie.year.asc()).all()
    datas = chart_data.dump(result)
    res.update(code=ResponseCode.SUCCESS, data=datas)
    return res.data

# Genre ranking based on movie count
@movieBp.route('/getTypeRank', methods=["GET"])
def getTypeRank():
    res = ResMsg()
    # Genre mapping for English frontend keys but Chinese DB labels
    genre_labels = {
        'Thriller': '惊悚', 'Period': '古装', 'Martial Arts': '武侠', 'Adventure': '冒险',
        'Comedy': '喜剧', 'Horror': '恐怖', 'Crime': '犯罪', 'History': '历史',
        'Musical': '歌舞', 'Documentary': '纪录片', 'Animation': '动画', 'Sci-Fi': '科幻',
        'Western': '西部', 'War': '战争', 'Family': '家庭', 'Biography': '传记',
        'Mystery': '悬疑', 'Children': '儿童', 'Disaster': '灾难', 'Fantasy': '奇幻',
        'Drama': '剧情', 'LGBT': '同性', 'Action': '动作', 'Sport': '运动',
        'Music': '音乐', 'Erotic': '情色', 'Romance': '爱情'
    }
    datas = []
    for eng, chn in genre_labels.items():
        cnt = db.session.query(Movie).filter(Movie.genres.like('%' + chn + '%')).count()
        datas.append(dict(name=eng, value=cnt))
    datas = sorted(datas, key=operator.itemgetter('value'), reverse=True)
    res.update(code=ResponseCode.SUCCESS, data=dict(datas=datas))
    return res.data

    # Nation ranking for world map distribution
@movieBp.route('/getNationRank', methods=["GET"])
def getNationRank():
    res = ResMsg()
    # Mapping for English country names - Keys must match GlobalMap.vue nameMap values
    nations = {
        'Monaco': '摩纳哥', 'Spain': '西班牙', 'India': '印度', 'Belgium': '比利时',
        'Cyprus': '塞浦路斯', 'United Kingdom': '英国', 'South Korea': '韩国', 'Greece': '希腊',
        'Austria': '奥地利', 'Italy': '意大利', 'Germany': '德国', 'Thailand': '泰国',
        'Australia': '澳大利亚', 'Taiwan': '台湾', 'Brazil': '巴西', 'Hong Kong': '香港',
        'Mexico': '墨西哥', 'Canada': '加拿大', 'Hungary': '匈牙利', 'China': '中国',
        'Sweden': '瑞典', 'New Zealand': '新西兰', 'Qatar': '卡塔尔', 'Czech': '捷克',
        'Switzerland': '瑞士', 'South Africa': '南非', 'France': '法国', 'Iran': '伊朗',
        'Lebanon': '黎巴嫩', 'United Arab Emirates': '阿联酋', 'Japan': '日本', 'Jordan': '约旦',
        'Ireland': '爱尔兰', 'Poland': '波兰', 'Denmark': '丹麦', 'United States': '美国',
        'Argentina': '阿根廷', 'Netherlands': '荷兰'
    }
    datas = []
    for eng, chn in nations.items():
        cnt = db.session.query(Movie).filter(Movie.regions.like('%' + chn + '%')).count()
        datas.append(dict(name=eng, value=cnt))
    datas = sorted(datas, key=operator.itemgetter('value'), reverse=True)
    res.update(code=ResponseCode.SUCCESS, data=dict(datas=datas))
    return res.data

# Ratings by genre for scatter plot analysis
@movieBp.route('/getTypeRate', methods=["GET"])
def getTypeRate():
    res = ResMsg()
    genre_map = {'Drama': '剧情', 'Romance': '爱情', 'Comedy': '喜剧', 'Adventure': '冒险', 'Crime': '犯罪'}
    datas = []
    for eng, chn in genre_map.items():
        data_points = []
        movies = db.session.query(Movie).filter(Movie.genres.like('%' + chn + '%')).all()
        for m in movies:
            data_points.append([int(m.year), m.douban_score])
        datas.append(data_points)
    res.update(code=ResponseCode.SUCCESS, data=dict(datas=datas, labels=list(genre_map.keys())))
    return res.data

# Timeline data for top countries (2000-2020)
@movieBp.route('/getTimeLine', methods=["GET"])
def getTimeLine():
    res = ResMsg()
    country_map = {
        'USA': '美国', 'UK': '英国', 'Japan': '日本', 'Hong Kong': '中国香港', 
        'Mainland China': '中国大陆', 'France': '法国', 'Germany': '德国', 
        'South Korea': '韩国', 'Italy': '意大利', 'Canada': '加拿大'
    }
    datas = []
    for y in range(2000, 2021):
        yearData = []
        for eng, chn in country_map.items():
            cnt = db.session.query(Movie).filter(Movie.year==y, Movie.regions.like('%' + chn + '%')).count()
            yearData.append(cnt)
        datas.append(yearData)
    res.update(code=ResponseCode.SUCCESS, data=dict(datas=datas, countries=list(country_map.keys())))
    return res.data

# Recommendation via Item-based Collaborative Filtering
@movieBp.route('/getRecomendation', methods=["GET"])
def getRecomendation():
    userId = request.args.get('userId')
    userId = int(userId)
    res = ResMsg()
    rates = []
    movies_list = []
    datas = ItemCF.recommend(userId)
    for id, rate in datas:
        movie = db.session.query(Movie).filter(Movie.id == id).first()
        movies_list.append(movie)
        rates.append(rate)
    data = movie_schema.dump(movies_list)
    res.update(code=ResponseCode.SUCCESS, data=dict(datas=data, rates=rates))
    return res.data

# Recommendation via User-based Collaborative Filtering
@movieBp.route('/getRecomendation2', methods=["GET"])
def getRecomendation2():
    userId = request.args.get('userId')
    userId = int(userId)
    res = ResMsg()
    datas = UserCF.recommend(userId)
    movies_list = []
    rates = []
    for id, rate in datas:
        movie = db.session.query(Movie).filter(Movie.id==id).first()
        movies_list.append(movie)
        rates.append(rate)
    data = movie_schema.dump(movies_list)
    res.update(code=ResponseCode.SUCCESS, data=dict(datas=data, rates=rates))
    return res.data

# Fetch movie comments by Douban ID
@movieBp.route('/getComments', methods=["POST"])
def getComments():
    res = ResMsg()
    douban_id = request.json['douban_id']
    comments = db.session.query(Comment).filter(Comment.douban_id == douban_id).all()
    data = comment_schema.dump(comments)
    res.update(code=ResponseCode.SUCCESS, data=data)
    return res.data

# Cleanup database connection after each request
@movieBp.after_request
def close_session(response):
    db.session.close()
    return response
