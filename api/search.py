from flask import Blueprint, request
from utils.response import success_response, error_response
from utils.validators import validate_search_params, validate_platform
from models.product import product_manager

search_bp = Blueprint('search', __name__)

@search_bp.route('/search')
def search_products():
    """搜尋商品"""
    try:
        # 取得搜尋參數
        keyword = request.args.get('keyword', '').strip()
        platform = request.args.get('platform', '').strip()
        min_price = request.args.get('min_price', type=int)
        max_price = request.args.get('max_price', type=int)
        
        # 驗證參數
        validation_errors = validate_search_params(keyword, min_price, max_price)
        if validation_errors:
            return error_response(
                "搜尋參數錯誤",
                400,
                {"validation_errors": validation_errors}
            )
        
        # 驗證平台 (如果有提供)
        if platform and not validate_platform(platform):
            from flask import current_app
            supported = current_app.config['SUPPORTED_PLATFORMS']
            return error_response(
                f"不支援的平台: {platform}",
                400,
                {"supported_platforms": supported}
            )
        
        # 執行搜尋
        results = product_manager.search_products(
            keyword=keyword,
            platform=platform if platform else None,
            min_price=min_price,
            max_price=max_price
        )
        
        return success_response({
            "keyword": keyword,
            "filters": {
                "platform": platform or "all",
                "min_price": min_price,
                "max_price": max_price
            },
            "total": len(results),
            "products": results
        }, f"搜尋完成，找到 {len(results)} 個商品")
    
    except Exception as e:
        return error_response(f"搜尋失敗: {str(e)}", 500)