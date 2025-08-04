import os

class Config:
    """應用程式設定"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    
    # 爬蟲設定
    CRAWL_DELAY = 1  # 爬蟲延遲秒數
    MAX_RETRY = 3    # 最大重試次數
    TIMEOUT = 30     # 請求超時時間
    
    # 支援的平台
    SUPPORTED_PLATFORMS = ['pchome', 'shopee', 'momo']
    
    # 資料庫設定 (未來使用)
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///crawler.db'