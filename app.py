from flask import Flask
from api.products import products_bp
from api.search import search_bp
from api.crawl import crawl_bp
from api.compare import compare_bp
from config import Config

def create_app():
    """應用程式工廠函數"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # 註冊藍圖 (Blueprints)
    app.register_blueprint(products_bp, url_prefix='/api')
    app.register_blueprint(search_bp, url_prefix='/api')
    app.register_blueprint(crawl_bp, url_prefix='/api')
    app.register_blueprint(compare_bp, url_prefix='/api')
    
    # 首頁路由
    @app.route('/')
    def home():
        from utils.response import success_response
        return success_response({
            "message": "爬蟲 API 服務",
            "version": "2.0.0",
            "endpoints": {
                "GET /api/products": "取得所有商品",
                "GET /api/products/<platform>": "取得特定平台商品",
                "GET /api/search": "搜尋商品",
                "GET /api/compare": "比價功能",
                "POST /api/crawl": "觸發爬蟲"
            }
        })
    
    return app

if __name__ == '__main__':
    app = create_app()
    print("🚀 Flask 爬蟲 API v2.0 啟動中...")
    app.run(debug=True, host='0.0.0.0', port=5000)