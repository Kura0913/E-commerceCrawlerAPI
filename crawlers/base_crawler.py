import requests
from abc import ABC, abstractmethod
from typing import List, Dict
import time
import random
from fake_useragent import UserAgent

class BaseCrawler(ABC):
    """基礎爬蟲抽象類別"""
    
    def __init__(self):
        self.session = requests.Session()
        self.ua = UserAgent()
        self.session.headers.update({
            'User-Agent': self.ua.random
        })
    
    def _get_random_delay(self, min_delay=1, max_delay=3):
        """隨機延遲，避免被偵測"""
        return random.uniform(min_delay, max_delay)
    
    def _make_request(self, url: str, **kwargs) -> requests.Response:
        """發送 HTTP 請求"""
        try:
            # 隨機延遲
            time.sleep(self._get_random_delay())
            
            response = self.session.get(url, timeout=30, **kwargs)
            response.raise_for_status()
            return response
        
        except requests.exceptions.RequestException as e:
            print(f"請求失敗: {url}, 錯誤: {e}")
            raise
    
    @abstractmethod
    def search_products(self, keyword: str, limit: int = 10) -> List[Dict]:
        """搜尋商品 - 子類別必須實作"""
        pass
    
    @abstractmethod
    def get_product_detail(self, product_url: str) -> Dict:
        """取得商品詳細資訊 - 子類別必須實作"""
        pass