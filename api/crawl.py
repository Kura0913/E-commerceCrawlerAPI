from flask import Blueprint, request
from utils.response import success_response, error_response
from utils.validators import validate_platform
from datetime import datetime
import time

crawl_bp = Blueprint('crawl', __name__)

@crawl_bp.route('/crawl', methods=['POST'])
def trigger_crawl():
    """手動觸發爬蟲"""
    try:
        data = request.get_json() or {}
        platform = data.get('platform', 'all').lower()
        keyword = data.get('keyword', '').strip()
        
        # 驗證平台
        if platform != 'all' and not validate_platform(platform):
            from flask import current_app
            supported = current_app.config['SUPPORTED_PLATFORMS']
            return error_response(
                f"不支援的平台: {platform}",
                400,
                {"supported_platforms": supported + ['all']}
            )
        
        # 模擬爬蟲處理 (之後會替換成真實爬蟲)
        from flask import current_app
        crawl_delay = current_app.config.get('CRAWL_DELAY', 1)
        time.sleep(crawl_delay)
        
        # 決定要爬取的平台
        if platform == 'all':
            from flask import current_app
            target_platforms = current_app.config['SUPPORTED_PLATFORMS']
        else:
            target_platforms = [platform]
        
        # 模擬爬取結果
        crawl_results = {}
        total_items = 0
        
        for plat in target_platforms:
            # 模擬每個平台爬到的商品數量
            items_count = __import__('random').randint(3, 10)
            crawl_results[plat] = {
                "status": "success",
                "items_found": items_count,
                "execution_time": round(__import__('random').uniform(0.5, 2.0), 2)
            }
            total_items += items_count
        
        return success_response({
            "crawl_id": f"crawl_{int(time.time())}",
            "target_platform": platform,
            "keyword": keyword or "all",
            "platforms_crawled": target_platforms,
            "total_items_found": total_items,
            "results": crawl_results,
            "started_at": datetime.now().isoformat(),
            "completed_at": datetime.now().isoformat()
        }, "爬蟲作業完成")
    
    except Exception as e:
        return error_response(f"爬蟲執行失敗: {str(e)}", 500)

@crawl_bp.route('/crawl/status')
def crawl_status():
    """查詢爬蟲狀態 (預留功能)"""
    return success_response({
        "service_status": "running",
        "supported_platforms": ["pchome", "shopee", "momo"],
        "last_crawl": "2024-08-04T10:30:00",
        "next_scheduled_crawl": "2024-08-04T11:00:00"
    }, "爬蟲服務狀態正常")