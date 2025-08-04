from flask import Blueprint, request
from utils.response import success_response, error_response
from models.product import product_manager
from collections import defaultdict

compare_bp = Blueprint('compare', __name__)

@compare_bp.route('/compare')
def compare_prices():
    """比較商品價格"""
    try:
        keyword = request.args.get('keyword', '').strip()
        
        if not keyword or len(keyword) < 2:
            return error_response("請提供至少 2 個字元的搜尋關鍵字", 400)
        
        # 搜尋所有相關商品
        all_products = product_manager.search_products(keyword)
        
        if not all_products:
            return success_response({
                "keyword": keyword,
                "total_products": 0,
                "comparisons": []
            }, "未找到相關商品")
        
        # 按商品名稱分組
        product_groups = defaultdict(list)
        for product in all_products:
            # 使用商品名稱作為分組依據
            product_name = product['name'].lower().strip()
            product_groups[product_name].append(product)
        
        # 生成比價結果
        comparisons = []
        for product_name, products in product_groups.items():
            if len(products) > 1:  # 只比較有多個平台的商品
                # 按價格排序
                products.sort(key=lambda x: x['price'])
                
                price_diff = products[-1]['price'] - products[0]['price']
                price_diff_percent = (price_diff / products[0]['price']) * 100
                
                comparisons.append({
                    "product_name": products[0]['name'],  # 使用原始名稱
                    "platforms_count": len(products),
                    "lowest_price": products[0]['price'],
                    "highest_price": products[-1]['price'],
                    "price_difference": price_diff,
                    "price_difference_percent": round(price_diff_percent, 2),
                    "best_deal": {
                        "platform": products[0]['platform'],
                        "price": products[0]['price'],
                        "url": products[0]['url']
                    },
                    "all_platforms": products
                })
        
        # 按價差排序 (價差大的排前面)
        comparisons.sort(key=lambda x: x['price_difference'], reverse=True)
        
        return success_response({
            "keyword": keyword,
            "total_products": len(comparisons),
            "total_items_found": len(all_products),
            "comparisons": comparisons
        }, f"比價完成，找到 {len(comparisons)} 個可比較的商品")
    
    except Exception as e:
        return error_response(f"比價失敗: {str(e)}", 500)