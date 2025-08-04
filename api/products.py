from flask import Blueprint, request
from utils.response import success_response, error_response
from utils.validators import validate_platform
from models.product import product_manager

products_bp = Blueprint('products', __name__)

@products_bp.route('/products')
def get_all_products():
    """取得所有商品"""
    try:
        products = product_manager.get_all_products()
        return success_response({
            "total": len(products),
            "products": products
        }, "成功取得所有商品")
    except Exception as e:
        return error_response(f"取得商品失敗: {str(e)}", 500)

@products_bp.route('/products/<platform>')
def get_products_by_platform(platform):
    """取得特定平台商品"""
    try:
        if not validate_platform(platform):
            from flask import current_app
            supported = current_app.config['SUPPORTED_PLATFORMS']
            return error_response(
                f"不支援的平台: {platform}",
                400,
                {"supported_platforms": supported}
            )
        
        products = product_manager.get_products_by_platform(platform)
        return success_response({
            "platform": platform.lower(),
            "total": len(products),
            "products": products
        }, f"成功取得 {platform} 商品")
    
    except Exception as e:
        return error_response(f"取得商品失敗: {str(e)}", 500)