from flask import current_app

def validate_platform(platform):
    """驗證平台是否支援"""
    supported = current_app.config['SUPPORTED_PLATFORMS']
    return platform.lower() in supported

def validate_search_params(keyword, min_price=None, max_price=None):
    """驗證搜尋參數"""
    errors = []
    
    if not keyword or len(keyword.strip()) < 2:
        errors.append("關鍵字至少需要 2 個字元")
    
    if min_price is not None and min_price < 0:
        errors.append("最低價格不能小於 0")
    
    if max_price is not None and max_price < 0:
        errors.append("最高價格不能小於 0")
    
    if min_price and max_price and min_price > max_price:
        errors.append("最低價格不能大於最高價格")
    
    return errors