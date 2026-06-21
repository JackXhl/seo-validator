from flask import Flask, render_template, request, jsonify
from utils.crawler import crawl_wechat_index, crawl_baidu_index
from utils.ai_analyzer import analyze_seo
from utils.seo_scorer import calculate_seo_score
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    """首页：输入小程序名称/描述"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """核心接口：SEO分析"""
    app_name = request.form.get('app_name', '').strip()
    app_desc = request.form.get('app_desc', '').strip()
    
    if not app_name:
        return jsonify({'error': '请输入小程序名称'}), 400
    
    # 1. 爬取热词（微信指数 + 百度指数）
    wechat_hot = crawl_wechat_index()
    baidu_hot = crawl_baidu_index()
    all_hot = wechat_hot + baidu_hot
    
    # 2. SEO评分（基于规则）
    score_data = calculate_seo_score(app_name, app_desc, all_hot)
    
    # 3. AI分析（调用GPT / 文心一言）
    # 传入热词列表，而不是score_data
    ai_suggestions = analyze_seo(app_name, app_desc, all_hot)
    
    return render_template(
        'result.html',
        app_name=app_name,
        app_desc=app_desc,
        score=score_data['score'],
        suggestions=ai_suggestions,
        hot_words=wechat_hot[:10]  # 只展示Top 10
    )

@app.route('/api/hotwords')
def get_hotwords():
    """API：获取热搜词"""
    wechat_hot = crawl_wechat_index()
    baidu_hot = crawl_baidu_index()
    return jsonify({
        'wechat': wechat_hot[:20],
        'baidu': baidu_hot[:20]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
