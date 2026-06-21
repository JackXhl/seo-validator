def calculate_seo_score(app_name, app_desc, hot_words):
    """
    基于规则计算SEO评分（0-100）
    返回：{'score': 85, 'details': {...}}
    """
    score = 0
    details = {
        'name_keyword_match': {'score': 0, 'max': 30, 'detail': ''},
        'name_length': {'score': 0, 'max': 20, 'detail': ''},
        'desc_keyword_match': {'score': 0, 'max': 30, 'detail': ''},
        'desc_attractiveness': {'score': 0, 'max': 20, 'detail': ''}
    }
    
    # 提取热词列表
    top_keywords = [w['keyword'] for w in hot_words[:10]]
    
    # ===== 1. 名称是否包含热词（权重30%） =====
    matched_name = [kw for kw in top_keywords if kw in app_name]
    if matched_name:
        # 匹配越多分数越高（最多30分）
        match_ratio = len(matched_name) / len(top_keywords)
        details['name_keyword_match']['score'] = min(30, int(match_ratio * 50))
        details['name_keyword_match']['detail'] = f"名称包含热词：{', '.join(matched_name)}"
    else:
        details['name_keyword_match']['detail'] = f"名称未包含热词，建议加入：{top_keywords[0]}、{top_keywords[1]}"
    
    score += details['name_keyword_match']['score']
    
    # ===== 2. 名称长度是否合适（权重20%） =====
    name_len = len(app_name)
    if 4 <= name_len <= 8:
        details['name_length']['score'] = 20
        details['name_length']['detail'] = f"✅ 名称长度合适（{name_len}字，4-8字最佳）"
    elif 2 <= name_len < 4:
        details['name_length']['score'] = 10
        details['name_length']['detail'] = f"⚠️ 名称偏短（{name_len}字），建议4-8字"
    else:
        details['name_length']['score'] = 5
        details['name_length']['detail'] = f"⚠️ 名称偏长（{name_len}字），建议4-8字"
    
    score += details['name_length']['score']
    
    # ===== 3. 描述是否包含关键词（权重30%） =====
    if app_desc:
        matched_desc = [kw for kw in top_keywords if kw in app_desc]
        if matched_desc:
            match_ratio = len(matched_desc) / len(top_keywords)
            details['desc_keyword_match']['score'] = min(30, int(match_ratio * 50))
            details['desc_keyword_match']['detail'] = f"✅ 描述包含热词：{', '.join(matched_desc)}"
        else:
            details['desc_keyword_match']['detail'] = f"❌ 描述未包含热词，建议加入：{top_keywords[0]}、{top_keywords[1]}"
    else:
        details['desc_keyword_match']['detail'] = "⚠️ 未填写描述，无法评估关键词匹配"
    
    score += details['desc_keyword_match']['score']
    
    # ===== 4. 描述是否吸引人点击（权重20%） =====
    if app_desc:
        attractive_words = ['优惠', '免费', '2026', '最新', '推荐', '热销', '新品']
        matched_attractive = [w for w in attractive_words if w in app_desc]
        
        if matched_attractive:
            details['desc_attractiveness']['score'] = 20
            details['desc_attractiveness']['detail'] = f"✅ 描述包含吸引点击的词汇：{', '.join(matched_attractive)}"
        else:
            details['desc_attractiveness']['score'] = 10
            details['desc_attractiveness']['detail'] = f"⚠️ 描述可增加吸引词，如：{attractive_words[0]}、{attractive_words[1]}"
    else:
        details['desc_attractiveness']['detail'] = "⚠️ 未填写描述，无法评估吸引力"
    
    score += details['desc_attractiveness']['score']
    
    # 返回结果
    return {
        'score': score,
        'details': details,
        'top_keywords': top_keywords[:10]
    }


# 测试代码
if __name__ == '__main__':
    # 模拟热词数据
    mock_hot_words = [
        {'keyword': '小程序', 'trend': 'rising'},
        {'keyword': '优惠', 'trend': 'stable'},
        {'keyword': '2026最新', 'trend': 'rising'},
        {'keyword': '免费', 'trend': 'stable'},
        {'keyword': '社区团购', 'trend': 'rising'}
    ]
    
    # 测试用例1：好名称
    print("测试用例1：名称='XX优惠小程序'，描述='2026最新优惠平台'")
    result1 = calculate_seo_score('XX优惠小程序', '2026最新优惠平台', mock_hot_words)
    print(f"SEO评分：{result1['score']}/100")
    for key, val in result1['details'].items():
        print(f"  - {val['detail']}")
    
    print("\n" + "="*50 + "\n")
    
    # 测试用例2：差名称
    print("测试用例2：名称='XX'，描述='优质平台'")
    result2 = calculate_seo_score('XX', '优质平台', mock_hot_words)
    print(f"SEO评分：{result2['score']}/100")
    for key, val in result2['details'].items():
        print(f"  - {val['detail']}")
