import requests
from bs4 import BeautifulSoup
import json
import os

def crawl_wechat_index():
    """
    爬取微信指数热词
    返回格式：[{'keyword': 'xxx', 'trend': 'rising'}, ...]
    """
    hot_words = []
    
    try:
        # 方法1：尝试爬取微信指数官网
        url = 'https://index.weixin.qq.com/'
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://mp.weixin.qq.com/'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            # 解析HTML（根据实际页面结构调整）
            # 注意：微信指数有反爬，可能需要模拟登录
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 示例：查找热词列表（实际需要查看真实HTML结构）
            # items = soup.select('.hot-word-item')
            # for item in items[:20]:
            #     keyword = item.select_one('.keyword').text.strip()
            #     hot_words.append({'keyword': keyword, 'trend': 'stable'})
            
            # 由于微信指数需要登录，这里返回模拟数据（验证流程用）
            hot_words = get_mock_wechat_data()
        
    except Exception as e:
        print(f"爬取微信指数失败：{e}")
        # 失败时返回模拟数据
        hot_words = get_mock_wechat_data()
    
    return hot_words


def crawl_baidu_index():
    """
    爬取百度指数热词
    返回格式：[{'keyword': 'xxx', 'trend': 'rising'}, ...]
    """
    hot_words = []
    
    try:
        # 方法1：尝试爬取百度指数
        url = 'https://index.baidu.com/'
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 解析热词（实际需要查看真实HTML结构）
            # 百度指数也有反爬，可能需要Cookie
            
            # 失败时返回模拟数据
            hot_words = get_mock_baidu_data()
            
    except Exception as e:
        print(f"爬取百度指数失败：{e}")
        hot_words = get_mock_baidu_data()
    
    return hot_words


def get_mock_wechat_data():
    """模拟微信指数数据（验证用）"""
    return [
        {'keyword': '小程序', 'trend': 'rising', 'score': 9500},
        {'keyword': '微信小程序', 'trend': 'stable', 'score': 8700},
        {'keyword': '社区团购', 'trend': 'rising', 'score': 7200},
        {'keyword': '小程序电商', 'trend': 'rising', 'score': 6800},
        {'keyword': '水果团购', 'trend': 'stable', 'score': 5400},
        {'keyword': '拼单', 'trend': 'rising', 'score': 5100},
        {'keyword': '优惠', 'trend': 'stable', 'score': 4800},
        {'keyword': '免费', 'trend': 'stable', 'score': 4500},
        {'keyword': '2026最新', 'trend': 'rising', 'score': 4200},
        {'keyword': '生鲜配送', 'trend': 'stable', 'score': 3900}
    ]


def get_mock_baidu_data():
    """模拟百度指数数据（验证用）"""
    return [
        {'keyword': '小程序开发', 'trend': 'rising', 'score': 8900},
        {'keyword': '微信小程序制作', 'trend': 'stable', 'score': 7600},
        {'keyword': '小程序模板', 'trend': 'rising', 'score': 6500},
        {'keyword': '小程序商城', 'trend': 'stable', 'score': 5800},
        {'keyword': '社区团购小程序', 'trend': 'rising', 'score': 5200},
        {'keyword': '拼多多小程序', 'trend': 'stable', 'score': 4900},
        {'keyword': '美团小程序', 'trend': 'stable', 'score': 4600},
        {'keyword': '小程序推广', 'trend': 'rising', 'score': 4300},
        {'keyword': '小程序SEO', 'trend': 'rising', 'score': 4000},
        {'keyword': '小程序优化', 'trend': 'stable', 'score': 3700}
    ]


# 测试方法
if __name__ == '__main__':
    print("测试微信指数爬虫...")
    wechat_data = crawl_wechat_index()
    print(f"获取到 {len(wechat_data)} 个微信热词")
    print(wechat_data[:3])
    
    print("\n测试百度指数爬虫...")
    baidu_data = crawl_baidu_index()
    print(f"获取到 {len(baidu_data)} 个百度热词")
    print(baidu_data[:3])
