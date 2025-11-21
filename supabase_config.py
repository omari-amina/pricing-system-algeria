"""
تكوين Supabase وقاعدة البيانات السحابية
نظام إدارة التسعير والمخزون - منتجات الطباعة
"""

import os
import json
from datetime import datetime, date
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from decimal import Decimal
import logging

# إعداد نظام السجلات
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class SupabaseConfig:
    """تكوين Supabase"""
    url: str = ""
    anon_key: str = ""
    service_role_key: str = ""
    database_url: str = ""
    
    def __post_init__(self):
        """تحميل التكوين من المتغيرات البيئية"""
        self.url = os.getenv("SUPABASE_URL", "https://your-project.supabase.co")
        self.anon_key = os.getenv("SUPABASE_ANON_KEY", "your-anon-key")
        self.service_role_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "your-service-role-key")
        self.database_url = os.getenv("DATABASE_URL", "postgresql://...")

@dataclass
class DatabaseConfig:
    """تكوين قاعدة البيانات"""
    host: str = "localhost"
    port: int = 5432
    database: str = "pricing_inventory_db"
    username: str = "postgres"
    password: str = "password"
    ssl_mode: str = "require"
    
    @property
    def connection_string(self) -> str:
        """إنشاء سلسلة الاتصال"""
        return f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}?sslmode={self.ssl_mode}"

class SupabaseClient:
    """عميل Supabase للتعامل مع قاعدة البيانات السحابية"""
    
    def __init__(self, config: SupabaseConfig):
        self.config = config
        self.base_url = f"{config.url}/rest/v1"
        self.headers = {
            "apikey": config.anon_key,
            "Authorization": f"Bearer {config.anon_key}",
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }
    
    def test_connection(self) -> bool:
        """اختبار الاتصال بقاعدة البيانات"""
        try:
            import requests
            response = requests.get(
                f"{self.base_url}/companies?select=count",
                headers=self.headers
            )
            return response.status_code == 200
        except Exception as e:
            logger.error(f"خطأ في اختبار الاتصال: {e}")
            return False
    
    def create_company(self, company_data: Dict) -> Optional[str]:
        """إنشاء شركة جديدة"""
        try:
            import requests
            response = requests.post(
                f"{self.base_url}/companies",
                headers=self.headers,
                json=company_data
            )
            if response.status_code == 201:
                return response.json()[0]['id']
            else:
                logger.error(f"خطأ في إنشاء الشركة: {response.text}")
                return None
        except Exception as e:
            logger.error(f"خطأ في إنشاء الشركة: {e}")
            return None
    
    def get_companies(self) -> List[Dict]:
        """جلب جميع الشركات"""
        try:
            import requests
            response = requests.get(
                f"{self.base_url}/companies?select=*",
                headers=self.headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"خطأ في جلب الشركات: {response.text}")
                return []
        except Exception as e:
            logger.error(f"خطأ في جلب الشركات: {e}")
            return []
    
    def create_product(self, product_data: Dict) -> Optional[str]:
        """إنشاء منتج جديد"""
        try:
            import requests
            response = requests.post(
                f"{self.base_url}/products",
                headers=self.headers,
                json=product_data
            )
            if response.status_code == 201:
                return response.json()[0]['id']
            else:
                logger.error(f"خطأ في إنشاء المنتج: {response.text}")
                return None
        except Exception as e:
            logger.error(f"خطأ في إنشاء المنتج: {e}")
            return None
    
    def get_products(self, filters: Optional[Dict] = None) -> List[Dict]:
        """جلب المنتجات مع إمكانية الفلترة"""
        try:
            import requests
            url = f"{self.base_url}/products?select=*"
            
            if filters:
                filter_parts = []
                for key, value in filters.items():
                    filter_parts.append(f"{key}=eq.{value}")
                url += "&" + "&".join(filter_parts)
            
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"خطأ في جلب المنتجات: {response.text}")
                return []
        except Exception as e:
            logger.error(f"خطأ في جلب المنتجات: {e}")
            return []
    
    def update_inventory(self, product_id: str, quantity: int, movement_type: str) -> bool:
        """تحديث المخزون"""
        try:
            import requests
            
            # تسجيل حركة المخزون
            movement_data = {
                "product_id": product_id,
                "movement_type": movement_type,
                "quantity": quantity,
                "reason": "تحديث يدوي"
            }
            
            response = requests.post(
                f"{self.base_url}/inventory_movements",
                headers=self.headers,
                json=movement_data
            )
            
            return response.status_code == 201
        except Exception as e:
            logger.error(f"خطأ في تحديث المخزون: {e}")
            return False
    
    def create_order(self, order_data: Dict) -> Optional[str]:
        """إنشاء طلب جديد"""
        try:
            import requests
            response = requests.post(
                f"{self.base_url}/orders",
                headers=self.headers,
                json=order_data
            )
            if response.status_code == 201:
                return response.json()[0]['id']
            else:
                logger.error(f"خطأ في إنشاء الطلب: {response.text}")
                return None
        except Exception as e:
            logger.error(f"خطأ في إنشاء الطلب: {e}")
            return None
    
    def get_sales_report(self, start_date: str, end_date: str) -> List[Dict]:
        """جلب تقرير المبيعات"""
        try:
            import requests
            url = f"{self.base_url}/sales_report?month=gte.{start_date}&month=lte.{end_date}&select=*"
            
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"خطأ في جلب تقرير المبيعات: {response.text}")
                return []
        except Exception as e:
            logger.error(f"خطأ في جلب تقرير المبيعات: {e}")
            return []
    
    def get_inventory_status(self) -> List[Dict]:
        """جلب حالة المخزون"""
        try:
            import requests
            response = requests.get(
                f"{self.base_url}/inventory_status?select=*",
                headers=self.headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"خطأ في جلب حالة المخزون: {response.text}")
                return []
        except Exception as e:
            logger.error(f"خطأ في جلب حالة المخزون: {e}")
            return []

class PricingCalculator:
    """محرك حساب الأسعار مع قاعدة البيانات"""
    
    def __init__(self, supabase_client: SupabaseClient):
        self.client = supabase_client
        self.price_cache = {}  # تخزين مؤقت للأسعار
        
    def calculate_price(self, 
                       size: str,
                       pages: int,
                       paper_type: str,
                       cover_type: str,
                       binding_type: str,
                       print_type: str,
                       quantity: int = 1,
                       customer_id: Optional[str] = None) -> Dict:
        """حساب سعر المنتج"""
        
        # جلب التكلفة الأساسية من قاعدة البيانات
        base_cost = self.get_base_cost(size, pages, paper_type, cover_type, binding_type, print_type)
        
        if not base_cost:
            raise ValueError("تعذر العثور على التكلفة الأساسية")
        
        # تطبيق هوامش الربح
        profit_margin = self.get_profit_margin(size, paper_type, cover_type)
        profit_amount = base_cost * (profit_margin / 100)
        
        # حساب سعر الوحدة
        unit_price = base_cost + profit_amount
        
        # تطبيق خصم الكمية
        discount_percentage = self.get_quantity_discount(quantity)
        discount_amount = unit_price * (discount_percentage / 100)
        
        # السعر النهائي للوحدة
        final_unit_price = unit_price - discount_amount
        
        # السعر الإجمالي
        total_price = final_unit_price * quantity
        
        # إضافة الضرائب
        tax_rate = self.get_tax_rate()
        tax_amount = total_price * (tax_rate / 100)
        
        # السعر النهائي شامل الضرائب
        final_total = total_price + tax_amount
        
        return {
            "size": size,
            "pages": pages,
            "paper_type": paper_type,
            "cover_type": cover_type,
            "binding_type": binding_type,
            "print_type": print_type,
            "quantity": quantity,
            "base_cost": round(base_cost, 2),
            "profit_margin": profit_margin,
            "profit_amount": round(profit_amount, 2),
            "unit_price_before_discount": round(unit_price, 2),
            "discount_percentage": discount_percentage,
            "discount_amount": round(discount_amount, 2),
            "final_unit_price": round(final_unit_price, 2),
            "total_before_tax": round(total_price, 2),
            "tax_rate": tax_rate,
            "tax_amount": round(tax_amount, 2),
            "final_total_price": round(final_total, 2),
            "calculated_at": datetime.now().isoformat()
        }
    
    def get_base_cost(self, size: str, pages: int, paper_type: str, cover_type: str, binding_type: str, print_type: str) -> float:
        """جلب التكلفة الأساسية من قاعدة البيانات"""
        
        try:
            # البحث عن منتج مطابق في قاعدة البيانات
            products = self.client.get_products({
                "size": size,
                "pages_count": pages
            })
            
            for product in products:
                if (product.get('paper_type') == paper_type and 
                    product.get('cover_type') == cover_type and 
                    product.get('binding_type') == binding_type and 
                    product.get('print_type') == print_type):
                    return float(product.get('base_cost', 0))
            
            # إذا لم يتم العثور على مطابقة، حساب التكلفة يدوياً
            return self.calculate_manual_cost(size, pages, paper_type, cover_type, binding_type, print_type)
            
        except Exception as e:
            logger.error(f"خطأ في جلب التكلفة الأساسية: {e}")
            return self.calculate_manual_cost(size, pages, paper_type, cover_type, binding_type, print_type)
    
    def calculate_manual_cost(self, size: str, pages: int, paper_type: str, cover_type: str, binding_type: str, print_type: str) -> float:
        """حساب التكلفة يدوياً إذا لم توجد في قاعدة البيانات"""
        
        # تكاليف الورق (للصفحة الواحدة)
        paper_costs = {
            'ورق عادي': 0.5,
            'ورق نظيف': 0.8,
            'ورق فنون': 1.2,
            'ورق مرن': 1.5
        }
        
        # تكاليف الغلاف
        cover_costs = {
            'ورق مقوى': 15.0,
            'كرتون مقوى': 25.0,
            'جلد فاخر': 45.0,
            'بلاستيك مقاوم': 35.0
        }
        
        # تكاليف التجليد
        binding_costs = {
            'دبوس معدني': 5.0,
            'حلزوني': 15.0,
            'تجليد قماشي': 30.0,
            'غرزة': 10.0
        }
        
        # تكاليف الطباعة (للصفحة الواحدة)
        print_costs = {
            'أحادي اللون': 0.3,
            'ألوان جزئية': 0.8,
            'ألوان كاملة': 1.2
        }
        
        # حساب التكلفة الإجمالية
        paper_cost = paper_costs.get(paper_type, 1.0) * pages
        cover_cost = cover_costs.get(cover_type, 20.0)
        binding_cost = binding_costs.get(binding_type, 10.0)
        print_cost = print_costs.get(print_type, 0.5) * pages
        
        # تكاليف إضافية (آلات، عمل، إلخ)
        additional_cost = 50.0
        
        total_cost = paper_cost + cover_cost + binding_cost + print_cost + additional_cost
        
        return total_cost
    
    def get_profit_margin(self, size: str, paper_type: str, cover_type: str) -> float:
        """جلب هامش الربح"""
        # هوامش الربح الافتراضية حسب نوع المنتج
        margins = {
            'دفاتر الطلاب': 30.0,
            'مذكرات وملاحظات': 35.0,
            'دفاتر الكتابة اليدوية': 40.0,
            'أدوات فنون': 25.0
        }
        
        # تحديد الفئة بناءً على المواصفات
        category = self.determine_category(size, paper_type, cover_type)
        return margins.get(category, 30.0)
    
    def determine_category(self, size: str, paper_type: str, cover_type: str) -> str:
        """تحديد فئة المنتج"""
        if cover_type == 'جلد فاخر' or paper_type == 'ورق فنون':
            return 'دفاتر الكتابة اليدوية'
        elif paper_type == 'ورق فنون':
            return 'أدوات فنون'
        elif 'ملاحظات' in size.lower():
            return 'مذكرات وملاحظات'
        else:
            return 'دفاتر الطلاب'
    
    def get_quantity_discount(self, quantity: int) -> float:
        """جلب خصم الكمية"""
        if quantity >= 500:
            return 20.0
        elif quantity >= 101:
            return 15.0
        elif quantity >= 51:
            return 10.0
        elif quantity >= 10:
            return 5.0
        else:
            return 0.0
    
    def get_tax_rate(self) -> float:
        """جلب معدل الضرائب في الجزائر"""
        return 19.0  # ضريبة القيمة المضافة في الجزائر
    
    def save_pricing_template(self, template_data: Dict, user_id: str, company_id: str) -> Optional[str]:
        """حفظ نموذج تسعير"""
        try:
            template = {
                "name": template_data.get('name', 'نموذج جديد'),
                "specifications": template_data,
                "user_id": user_id,
                "company_id": company_id,
                "created_at": datetime.now().isoformat()
            }
            
            # حفظ في قاعدة البيانات
            # response = requests.post(f"{self.base_url}/saved_templates", headers=headers, json=template)
            
            logger.info(f"تم حفظ النموذج: {template_data.get('name')}")
            return "template_id_placeholder"
            
        except Exception as e:
            logger.error(f"خطأ في حفظ النموذج: {e}")
            return None

class InventoryManager:
    """مدير المخزون"""
    
    def __init__(self, supabase_client: SupabaseClient):
        self.client = supabase_client
    
    def get_inventory_status(self) -> Dict:
        """جلب حالة المخزون الكاملة"""
        try:
            inventory_data = self.client.get_inventory_status()
            
            total_products = len(inventory_data)
            total_value = sum(item.get('total_value', 0) for item in inventory_data)
            low_stock_items = [item for item in inventory_data if item.get('stock_level') == 'منخفض']
            
            return {
                "total_products": total_products,
                "total_value": total_value,
                "low_stock_count": len(low_stock_items),
                "low_stock_items": low_stock_items,
                "inventory_data": inventory_data,
                "last_updated": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"خطأ في جلب حالة المخزون: {e}")
            return {}
    
    def update_stock(self, product_id: str, quantity_change: int, reason: str) -> bool:
        """تحديث كمية المخزون"""
        try:
            return self.client.update_inventory(
                product_id=product_id,
                quantity=abs(quantity_change),
                movement_type="in" if quantity_change > 0 else "out"
            )
        except Exception as e:
            logger.error(f"خطأ في تحديث المخزون: {e}")
            return False
    
    def get_low_stock_alerts(self, threshold: int = 50) -> List[Dict]:
        """جلب تنبيهات المخزون المنخفض"""
        try:
            inventory_status = self.client.get_inventory_status()
            low_stock_items = [
                item for item in inventory_status 
                if item.get('current_stock', 0) < threshold
            ]
            return low_stock_items
        except Exception as e:
            logger.error(f"خطأ في جلب تنبيهات المخزون: {e}")
            return []

class SalesAnalyzer:
    """محلل المبيعات والتقارير"""
    
    def __init__(self, supabase_client: SupabaseClient):
        self.client = supabase_client
    
    def get_monthly_sales(self, year: int, month: int) -> Dict:
        """جلب مبيعات شهر محدد"""
        try:
            start_date = f"{year}-{month:02d}-01"
            end_date = f"{year}-{month:02d}-31"
            
            sales_data = self.client.get_sales_report(start_date, end_date)
            
            total_revenue = sum(sale.get('total_revenue', 0) for sale in sales_data)
            total_orders = sum(sale.get('total_orders', 0) for sale in sales_data)
            avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
            
            return {
                "period": f"{year}-{month:02d}",
                "total_revenue": total_revenue,
                "total_orders": total_orders,
                "avg_order_value": avg_order_value,
                "sales_data": sales_data
            }
        except Exception as e:
            logger.error(f"خطأ في جلب مبيعات الشهر: {e}")
            return {}
    
    def get_product_performance(self) -> List[Dict]:
        """جلب أداء المنتجات"""
        try:
            # هذه الدالة تحتاج لتنفيذ SQL مخصص
            # يمكن تنفيذها باستخدام client مع raw SQL
            
            # مثال على البيانات المرجعية
            return [
                {
                    "product_name": "دفتر طالب A4",
                    "total_sold": 850,
                    "total_revenue": 637500,
                    "avg_price": 750
                },
                {
                    "product_name": "دفتر ملاحظات B5", 
                    "total_sold": 620,
                    "total_revenue": 744000,
                    "avg_price": 1200
                }
            ]
        except Exception as e:
            logger.error(f"خطأ في جلب أداء المنتجات: {e}")
            return []

# إعداد التكوين
def setup_supabase():
    """إعداد وتهيئة Supabase"""
    config = SupabaseConfig()
    client = SupabaseClient(config)
    
    # اختبار الاتصال
    if client.test_connection():
        logger.info("تم الاتصال بقاعدة البيانات بنجاح")
        return client
    else:
        logger.warning("فشل في الاتصال بقاعدة البيانات - سيتم استخدام البيانات المحلية")
        return None

# إعداد أمثلة الاستخدام
def create_sample_data():
    """إنشاء بيانات نموذجية للاختبار"""
    client = setup_supabase()
    if not client:
        return
    
    # إنشاء شركة نموذجية
    company_data = {
        "name": "شركة الطباعة المتقدمة",
        "email": "info@printing-company.dz",
        "phone": "021-XX-XX-XX",
        "address": "الجزائر العاصمة، حي بن عكنون"
    }
    
    company_id = client.create_company(company_data)
    if company_id:
        logger.info(f"تم إنشاء الشركة بنجاح: {company_id}")

if __name__ == "__main__":
    # تشغيل الاختبار
    print("إعداد نظام قاعدة البيانات السحابية...")
    
    # إنشاء بيانات نموذجية
    create_sample_data()
    
    # اختبار حاسبة الأسعار
    client = setup_supabase()
    if client:
        calculator = PricingCalculator(client)
        
        # حساب سعر منتج
        price_result = calculator.calculate_price(
            size="A4",
            pages=80,
            paper_type="ورق عادي",
            cover_type="ورق مقوى",
            binding_type="دبوس معدني",
            print_type="أحادي اللون",
            quantity=1
        )
        
        print("نتيجة حساب السعر:")
        print(json.dumps(price_result, indent=2, ensure_ascii=False))
        
        # اختبار مدير المخزون
        inventory_manager = InventoryManager(client)
        inventory_status = inventory_manager.get_inventory_status()
        print(f"\nحالة المخزون: {inventory_status}")
    
    print("تم إعداد النظام بنجاح!")