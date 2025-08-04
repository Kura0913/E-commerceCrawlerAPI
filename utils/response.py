from flask import jsonify
from datetime import datetime

def success_response(data=None, message="Success"):
    """成功回應格式"""
    response = {
        "success": True,
        "message": message,
        "timestamp": datetime.now().isoformat()
    }
    if data is not None:
        response["data"] = data
    return jsonify(response)

def error_response(message="Error", status_code=400, error_code=None):
    """錯誤回應格式"""
    response = {
        "success": False,
        "message": message,
        "timestamp": datetime.now().isoformat()
    }
    if error_code:
        response["error_code"] = error_code
    return jsonify(response), status_code

def paginated_response(data, total, page=1, per_page=10):
    """分頁回應格式"""
    return success_response({
        "items": data,
        "pagination": {
            "total": total,
            "page": page,
            "per_page": per_page,
            "total_pages": (total + per_page - 1) // per_page
        }
    })