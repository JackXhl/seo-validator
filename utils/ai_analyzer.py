import os
import json
import requests

def analyze_seo(app_name, app_desc, hot_words):
    """
    调用AI API进行SEO分析
    优先使用GPT-3.5，失败则使用文心一言
    """
    # 构造Prompt
    prompt = build_seo_prompt(app_name, app_desc, hot_words)
    
    # 方法1：尝试调用GPT-3.5
    try:
        suggestions = call_gpt(prompt)
        return suggestions
    except Exception as e:
        print(f"GPT调用失败：{e}，切换到文心一言")
    
    # 方法2：调用文心一言（百度免费）
    try:
        suggestions = call_wenxin(prompt)
        return suggestions
    except Exception as e:
        print(f"文心一言调用失败：{e}")
    
    # 兜底：返回规则生成的建议
    return get_rule_based_suggestions(app_name, app_desc, hot_words)


def build_seo_prompt(app_name, app_desc, hot_words):
    """构造SEO分析Prompt"""
    # 提取Top 10热词
    top_keywords = [w['keyword'] for w in hot_words[:10]]
    
    prompt = f"""你是微信小程序SEO优化专家。请分析以下小程序的搜索优化潜力：

小程序名称：{app_name}
小程序描述：{app_desc}

当前热搜词Top 10：
{', '.join(top_keywords)}

请从以下维度评分（每项0-10分，总分0-100）：
1. 名称是否包含热搜词（权重30%）
2. 名称长度是否合适（4-8字最佳，权重20%）
3. 描述是否包含关键词（权重30%）
4. 描述是否吸引人点击（权重20%）

返回严格JSON格式（不要有多余文字）：
{{
  "score": 85,
  "suggestions": [
    "建议1：名称中加入'优惠'、'免费'等热词",
    "建议2：描述应突出'2026年最新'等时间词"
  ],
  "keyword_analysis": {{
    "matched_keywords": ["小程序", "优惠"],
    "missing_keywords": ["2026", "最新"]
  }}
}}
"""
    return prompt


def call_gpt(prompt):
    """调用GPT-3.5 API"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise ValueError("未配置OPENAI_API_KEY")
    
    url = 'https://api.openai.com/v1/chat/completions'
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    data = {
        'model': 'gpt-3.5-turbo',
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.7,
        'max_tokens': 500
    }
    
    response = requests.post(url, headers=headers, json=data, timeout=30)
    response.raise_for_status()
    
    # 解析AI返回
    ai_text = response.json()['choices'][0]['message']['content']
    
    # 提取JSON（AI可能返回多余文字）
    import re
    json_match = re.search(r'\{.*\}', ai_text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group())
    else:
        raise ValueError("AI返回格式错误")


def call_wenxin(prompt):
    """调用百度文心一言（免费额度）"""
    api_key = os.getenv('WENXIN_API_KEY')
    secret_key = os.getenv('WENXIN_SECRET_KEY')
    
    if not api_key or not secret_key:
        raise ValueError("未配置文心一言API密钥")
    
    # 1. 获取access_token
    token_url = 'https://aip.baidu.com/oauth/2.0/token'
    token_params = {
        'grant_type': 'client_credentials',
        'client_id': api_key,
        'client_secret': secret_key
    }
    token_response = requests.get(token_url, params=token_params, timeout=10)
    access_token = token_response.json()['access_token']
    
    # 2. 调用ERNIE模型
    api_url = f'https://aip.baidu.com/rpc/2.0/ai_proxy/chat?access_token={access_token}'
    payload = {
        'messages': [{'role': 'user', 'content': prompt}]
    }
    response = requests.post(api_url, json=payload, timeout=30)
    response.raise_for_status()
    
    # 解析返回
    ai_text = response.json()['result']
    
    import re
    json_match = re.search(r'\{.*\}', ai_text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group())
    else:
        raise ValueError("文心一言返回格式错误")


def get_rule_based_suggestions(app_name, app_desc, hot_words):
    """兜底方案：基于规则的SEO建议（不依赖AI）"""
    suggestions = []
    score = 0
    
    # 规则1：名称是否包含热词
    top_keywords = [w['keyword'] for w in hot_words[:10]]
    matched = [kw for kw in top_keywords if kw in app_name]
    if matched:
        score += 30
        suggestions.append(f"✅ 名称包含热词：{', '.join(matched)}")
    else:
        suggestions.append(f"❌ 名称未包含热词，建议加入：{top_keywords[0]}、{top_keywords[1]}")
    
    # 规则2：名称长度
    if 4 <= len(app_name) <= 8:
        score += 20
        suggestions.append("✅ 名称长度合适（4-8字）")
    else:
        suggestions.append("⚠️ 名称长度建议控制在4-8字")
    
    # 规则3：描述是否包含关键词
    if app_desc:
        matched_desc = [kw for kw in top_keywords if kw in app_desc]
        if matched_desc:
            score += 30
            suggestions.append(f"✅ 描述包含热词：{', '.join(matched_desc)}")
        else:
            suggestions.append(f"❌ 描述未包含热词，建议加入：{top_keywords[0]}")
    else:
        score += 15
        suggestions.append("⚠️ 未填写描述，无法评估")
    
    # 规则4：描述吸引力（简单判断）
    if app_desc and ('优惠' in app_desc or '免费' in app_desc or '2026' in app_desc):
        score += 20
        suggestions.append("✅ 描述包含吸引点击的词汇")
    else:
        suggestions.append("⚠️ 描述可增加'优惠'、'免费'等吸引词")
    
    return {
        'score': score,
        'suggestions': suggestions,
        'keyword_analysis': {
            'matched_keywords': matched if 'matched' in locals() else [],
            'missing_keywords': [kw for kw in top_keywords if kw not in app_name and kw not in (app_desc or '')]
        }
    }


# 测试代码
if __name__ == '__main__':
    # 测试AI调用（需要配置.env文件）
    print("测试SEO分析...")
    
    # 模拟数据
    mock_hot_words = [
        {'keyword': '小程序', 'trend': 'rising'},
        {'keyword': '优惠', 'trend': 'stable'},
        {'keyword': '2026最新', 'trend': 'rising'}
    ]
    
    # 调用分析
    result = analyze_seo(
        app_name='XX团购',
        app_desc='优质生鲜配送平台',
        hot_words=mock_hot_words
    )
    
    print(f"\nSEO评分：{result['score']}分")
    print("\n优化建议：")
    for i, sug in enumerate(result['suggestions'], 1):
        print(f"{i}. {sug}")
