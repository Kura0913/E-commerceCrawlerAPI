from datetime import datetime
from typing import Dict, List, Optional

class Product:
    """商品資料模型"""
    
    def __init__(self, name: str, price: int, platform: str, 
                 url: str = "", image: str = "", description: str = ""):
        self.name = name
        self.price = price
        self.platform = platform.lower()
        self.url = url
        self.image = image
        self.description = description
        self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """轉換為字典格式"""
        return {
            "name": self.name,
            "price": self.price,
            "platform": self.platform,
            "url": self.url,
            "image": self.image,
            "description": self.description,
            "created_at": self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Product':
        """從字典建立 Product 實例"""
        return cls(
            name=data.get('name', ''),
            price=data.get('price', 0),
            platform=data.get('platform', ''),
            url=data.get('url', ''),
            image=data.get('image', ''),
            description=data.get('description', '')
        )

class ProductManager:
    """商品管理器 (暫時使用記憶體儲存)"""
    
    def __init__(self):
        self.products: List[Product] = []
        self._init_mock_data()
    
    def _init_mock_data(self):
        """初始化模擬資料"""
        mock_products = [
            Product("iPhone 15 Pro", 35900, "pchome", 
                   "https://24h.pchome.com.tw/prod/xxxxx", 
                   "https://example.com/iphone.jpg"),
            Product("Samsung Galaxy S24", 28900, "pchome",
                   "https://24h.pchome.com.tw/prod/yyyyy",
                   "https://example.com/samsung.jpg"),
            Product("iPhone 15 Pro", 35500, "shopee",
                   "https://shopee.tw/product/xxxxx",
                   "https://example.com/iphone2.jpg"),
            Product("iPhone 15 Pro", 36200, "momo",
                   "https://momo.com/product/xxxxx",
                   "https://example.com/iphone3.jpg"),
        ]
        self.products.extend(mock_products)
    
    def get_all_products(self) -> List[Dict]:
        """取得所有商品"""
        return [product.to_dict() for product in self.products]
    
    def get_products_by_platform(self, platform: str) -> List[Dict]:
        """取得特定平台商品"""
        filtered = [p for p in self.products if p.platform == platform.lower()]
        return [product.to_dict() for product in filtered]
    
    def search_products(self, keyword: str, platform: str = None, 
                       min_price: int = None, max_price: int = None) -> List[Dict]:
        """搜尋商品"""
        results = []
        keyword = keyword.lower()
        
        for product in self.products:
            # 平台篩選
            if platform and product.platform != platform.lower():
                continue
            
            # 關鍵字搜尋
            if keyword not in product.name.lower():
                continue
            
            # 價格篩選
            if min_price and product.price < min_price:
                continue
            if max_price and product.price > max_price:
                continue
            
            results.append(product.to_dict())
        
        return results
    
    def add_product(self, product: Product) -> bool:
        """新增商品"""
        self.products.append(product)
        return True

# 全域商品管理實例
product_manager = ProductManager()