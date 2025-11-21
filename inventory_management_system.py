"""
نظام إدارة المخزون المتكامل
منتجات الطباعة والدفاتر - للسوق الجزائري
تاريخ الإنشاء: 2025-01-22

يشمل:
1. إدارة المخزون الفوري (Real-time)
2. تتبع حركات المخزون
3. تنبيهات المخزون المنخفض
4. تقارير المخزون
5. إعادة التموين التلقائية
6. تحليل استهلاك المخزون
"""

import asyncio
import json
import logging
from datetime import datetime, date, timedelta
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict
from decimal import Decimal
import sqlite3
import pandas as pd
import numpy as np
from enum import Enum

# إعداد السجلات
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MovementType(Enum):
    """أنواع حركات المخزون"""
    IN = "in"           # دخول مخزون
    OUT = "out"         # خروج مخزون  
    ADJUSTMENT = "adjustment"  # تعديل
    TRANSFER = "transfer"      # نقل
    COUNT = "count"     # جرد
    DAMAGE = "damage"   # تلف
    RETURN = "return"   # إرجاع

class StockLevel(Enum):
    """مستويات المخزون"""
    CRITICAL = "critical"  # حرج (< 10)
    LOW = "low"           # منخفض (10-50)
    MEDIUM = "medium"     # متوسط (50-100)
    HIGH = "high"         # مرتفع (> 100)

@dataclass
class Product:
    """نموذج المنتج"""
    id: str
    name: str
    sku: str
    size: str
    pages_count: int
    paper_type: str
    cover_type: str
    binding_type: str
    print_type: str
    unit_cost: float
    selling_price: float
    category: str
    supplier: str
    description: Optional[str] = None
    barcode: Optional[str] = None
    is_active: bool = True
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

@dataclass
class InventoryMovement:
    """حركة المخزون"""
    id: str
    product_id: str
    movement_type: MovementType
    quantity: int
    quantity_before: int
    quantity_after: int
    unit_cost: float
    total_cost: float
    reason: str
    reference_number: Optional[str] = None
    user_id: Optional[str] = None
    location: Optional[str] = "المستودع الرئيسي"
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

@dataclass
class InventorySnapshot:
    """لقطة المخزون"""
    product_id: str
    current_stock: int
    reserved_stock: int
    available_stock: int
    min_stock_level: int
    max_stock_level: int
    reorder_point: int
    last_movement_date: datetime
    stock_level: StockLevel
    days_of_stock: float  # عدد أيام المخزون المتبقية
    value_of_stock: float

class InventoryDatabase:
    """قاعدة بيانات المخزون"""
    
    def __init__(self, db_path: str = "inventory.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """تهيئة قاعدة البيانات"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # جدول المنتجات
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS products (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    sku TEXT UNIQUE NOT NULL,
                    size TEXT NOT NULL,
                    pages_count INTEGER NOT NULL,
                    paper_type TEXT NOT NULL,
                    cover_type TEXT NOT NULL,
                    binding_type TEXT NOT NULL,
                    print_type TEXT NOT NULL,
                    unit_cost REAL NOT NULL,
                    selling_price REAL NOT NULL,
                    category TEXT NOT NULL,
                    supplier TEXT NOT NULL,
                    description TEXT,
                    barcode TEXT,
                    is_active BOOLEAN DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول المخزون
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS inventory (
                    product_id TEXT PRIMARY KEY,
                    current_stock INTEGER NOT NULL DEFAULT 0,
                    reserved_stock INTEGER NOT NULL DEFAULT 0,
                    min_stock_level INTEGER NOT NULL DEFAULT 50,
                    max_stock_level INTEGER NOT NULL DEFAULT 1000,
                    reorder_point INTEGER NOT NULL DEFAULT 100,
                    last_movement_date TIMESTAMP,
                    location TEXT DEFAULT 'المستودع الرئيسي',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products (id)
                )
            ''')
            
            # جدول حركات المخزون
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS inventory_movements (
                    id TEXT PRIMARY KEY,
                    product_id TEXT NOT NULL,
                    movement_type TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    quantity_before INTEGER NOT NULL,
                    quantity_after INTEGER NOT NULL,
                    unit_cost REAL NOT NULL,
                    total_cost REAL NOT NULL,
                    reason TEXT NOT NULL,
                    reference_number TEXT,
                    user_id TEXT,
                    location TEXT DEFAULT 'المستودع الرئيسي',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products (id)
                )
            ''')
            
            # جدول الموردين
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS suppliers (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    contact_person TEXT,
                    phone TEXT,
                    email TEXT,
                    address TEXT,
                    is_active BOOLEAN DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول أوامر الشراء
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS purchase_orders (
                    id TEXT PRIMARY KEY,
                    supplier_id TEXT NOT NULL,
                    order_number TEXT UNIQUE NOT NULL,
                    order_date DATE NOT NULL,
                    expected_delivery_date DATE,
                    status TEXT DEFAULT 'pending',
                    total_amount REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (supplier_id) REFERENCES suppliers (id)
                )
            ''')
            
            # جدول تفاصيل أوامر الشراء
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS purchase_order_items (
                    id TEXT PRIMARY KEY,
                    order_id TEXT NOT NULL,
                    product_id TEXT NOT NULL,
                    quantity_ordered INTEGER NOT NULL,
                    quantity_received INTEGER DEFAULT 0,
                    unit_cost REAL NOT NULL,
                    total_cost REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (order_id) REFERENCES purchase_orders (id),
                    FOREIGN KEY (product_id) REFERENCES products (id)
                )
            ''')
            
            # فهارس لتحسين الأداء
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_products_sku ON products (sku)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_inventory_stock ON inventory (current_stock)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_movements_product ON inventory_movements (product_id)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_movements_date ON inventory_movements (created_at)')
            
            conn.commit()
            logger.info("تم تهيئة قاعدة بيانات المخزون بنجاح")
    
    def add_product(self, product: Product):
        """إضافة منتج جديد"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # إضافة المنتج
            cursor.execute('''
                INSERT INTO products (
                    id, name, sku, size, pages_count, paper_type, cover_type,
                    binding_type, print_type, unit_cost, selling_price, category,
                    supplier, description, barcode, is_active
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                product.id, product.name, product.sku, product.size, product.pages_count,
                product.paper_type, product.cover_type, product.binding_type, product.print_type,
                product.unit_cost, product.selling_price, product.category, product.supplier,
                product.description, product.barcode, product.is_active
            ))
            
            # إضافة سجل في المخزون
            cursor.execute('''
                INSERT INTO inventory (product_id, current_stock)
                VALUES (?, 0)
            ''', (product.id,))
            
            conn.commit()
            logger.info(f"تم إضافة المنتج: {product.name}")
    
    def get_product(self, product_id: str) -> Optional[Dict]:
        """جلب منتج بالـ ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT p.*, i.current_stock, i.min_stock_level, i.max_stock_level, i.reorder_point
                FROM products p
                LEFT JOIN inventory i ON p.id = i.product_id
                WHERE p.id = ?
            ''', (product_id,))
            
            row = cursor.fetchone()
            if row:
                columns = [description[0] for description in cursor.description]
                return dict(zip(columns, row))
            return None
    
    def get_all_products(self, active_only: bool = True) -> List[Dict]:
        """جلب جميع المنتجات"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            query = '''
                SELECT p.*, i.current_stock, i.min_stock_level, i.max_stock_level, i.reorder_point
                FROM products p
                LEFT JOIN inventory i ON p.id = i.product_id
            '''
            
            if active_only:
                query += ' WHERE p.is_active = 1'
            
            cursor.execute(query)
            
            columns = [description[0] for description in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    def record_movement(self, movement: InventoryMovement):
        """تسجيل حركة مخزون"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # إدراج سجل الحركة
            cursor.execute('''
                INSERT INTO inventory_movements (
                    id, product_id, movement_type, quantity, quantity_before,
                    quantity_after, unit_cost, total_cost, reason, reference_number,
                    user_id, location
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                movement.id, movement.product_id, movement.movement_type.value,
                movement.quantity, movement.quantity_before, movement.quantity_after,
                movement.unit_cost, movement.total_cost, movement.reason,
                movement.reference_number, movement.user_id, movement.location
            ))
            
            # تحديث المخزون
            cursor.execute('''
                UPDATE inventory
                SET current_stock = ?, last_movement_date = CURRENT_TIMESTAMP, updated_at = CURRENT_TIMESTAMP
                WHERE product_id = ?
            ''', (movement.quantity_after, movement.product_id))
            
            conn.commit()
            logger.info(f"تم تسجيل حركة مخزون: {movement.product_id} - {movement.movement_type.value}")

class InventoryManager:
    """مدير المخزون الرئيسي"""
    
    def __init__(self, database: InventoryDatabase):
        self.db = database
        self.movement_counter = 0
    
    def get_inventory_snapshot(self, product_id: str) -> Optional[InventorySnapshot]:
        """جلب لقطة مخزون للمنتج"""
        product = self.db.get_product(product_id)
        if not product:
            return None
        
        current_stock = product['current_stock'] or 0
        min_stock = product['min_stock_level'] or 50
        max_stock = product['max_stock_level'] or 1000
        reorder_point = product['reorder_point'] or 100
        
        # تحديد مستوى المخزون
        if current_stock < 10:
            stock_level = StockLevel.CRITICAL
        elif current_stock < min_stock:
            stock_level = StockLevel.LOW
        elif current_stock < max_stock:
            stock_level = StockLevel.MEDIUM
        else:
            stock_level = StockLevel.HIGH
        
        # حساب أيام المخزون المتبقية (تبسيط - يحتاج بيانات استهلاك حقيقية)
        avg_daily_usage = 5  # افتراض استخدام يومي
        days_of_stock = current_stock / avg_daily_usage if avg_daily_usage > 0 else 0
        
        # قيمة المخزون
        value_of_stock = current_stock * product['unit_cost']
        
        # آخر حركة (من قاعدة البيانات)
        with sqlite3.connect(self.db.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT created_at FROM inventory_movements
                WHERE product_id = ? AND movement_type != 'count'
                ORDER BY created_at DESC LIMIT 1
            ''', (product_id,))
            
            row = cursor.fetchone()
            last_movement_date = datetime.fromisoformat(row[0]) if row else datetime.now()
        
        return InventorySnapshot(
            product_id=product_id,
            current_stock=current_stock,
            reserved_stock=0,
            available_stock=current_stock,
            min_stock_level=min_stock,
            max_stock_level=max_stock,
            reorder_point=reorder_point,
            last_movement_date=last_movement_date,
            stock_level=stock_level,
            days_of_stock=days_of_stock,
            value_of_stock=value_of_stock
        )
    
    def adjust_stock(self, product_id: str, quantity_change: int, reason: str, 
                    reference_number: Optional[str] = None, user_id: Optional[str] = None) -> bool:
        """تعديل كمية المخزون"""
        try:
            # جلب الحالة الحالية
            snapshot = self.get_inventory_snapshot(product_id)
            if not snapshot:
                logger.error(f"لم يتم العثور على المنتج: {product_id}")
                return False
            
            # حساب الكمية الجديدة
            new_quantity = snapshot.current_stock + quantity_change
            if new_quantity < 0:
                logger.error(f"لا يمكن أن تكون الكمية سالبة: {new_quantity}")
                return False
            
            # تحديد نوع الحركة
            movement_type = MovementType.IN if quantity_change > 0 else MovementType.OUT
            
            # إنشاء سجل الحركة
            self.movement_counter += 1
            movement_id = f"MOV_{datetime.now().strftime('%Y%m%d')}_{self.movement_counter:04d}"
            
            movement = InventoryMovement(
                id=movement_id,
                product_id=product_id,
                movement_type=movement_type,
                quantity=abs(quantity_change),
                quantity_before=snapshot.current_stock,
                quantity_after=new_quantity,
                unit_cost=snapshot.value_of_stock / snapshot.current_stock if snapshot.current_stock > 0 else 0,
                total_cost=abs(quantity_change) * (snapshot.value_of_stock / snapshot.current_stock if snapshot.current_stock > 0 else 0),
                reason=reason,
                reference_number=reference_number,
                user_id=user_id
            )
            
            # تسجيل الحركة
            self.db.record_movement(movement)
            
            logger.info(f"تم تعديل المخزون: {product_id} - {quantity_change:+d}")
            return True
            
        except Exception as e:
            logger.error(f"خطأ في تعديل المخزون: {e}")
            return False
    
    def bulk_adjust_stock(self, adjustments: List[Dict[str, Any]]) -> Dict[str, int]:
        """تعديل مجمع للمخزون"""
        results = {"success": 0, "failed": 0}
        
        for adjustment in adjustments:
            try:
                product_id = adjustment.get("product_id")
                quantity_change = adjustment.get("quantity_change", 0)
                reason = adjustment.get("reason", "تعديل جماعي")
                
                if self.adjust_stock(product_id, quantity_change, reason):
                    results["success"] += 1
                else:
                    results["failed"] += 1
                    
            except Exception as e:
                logger.error(f"خطأ في التعديل الجماعي: {e}")
                results["failed"] += 1
        
        logger.info(f"انتهى التعديل الجماعي: نجح {results['success']}، فشل {results['failed']}")
        return results
    
    def get_low_stock_products(self, threshold: Optional[int] = None) -> List[Dict]:
        """جلب المنتجات ذات المخزون المنخفض"""
        products = self.db.get_all_products()
        low_stock_products = []
        
        for product in products:
            snapshot = self.get_inventory_snapshot(product['id'])
            if snapshot:
                check_threshold = threshold or product['min_stock_level']
                if snapshot.current_stock <= check_threshold:
                    low_stock_products.append({
                        **product,
                        "current_stock": snapshot.current_stock,
                        "stock_level": snapshot.stock_level.value,
                        "days_of_stock": snapshot.days_of_stock,
                        "value_of_stock": snapshot.value_of_stock,
                        "needs_restock": snapshot.current_stock < snapshot.reorder_point
                    })
        
        return low_stock_products
    
    def get_inventory_report(self, start_date: date, end_date: date) -> Dict[str, Any]:
        """إنشاء تقرير المخزون لفترة محددة"""
        with sqlite3.connect(self.db.db_path) as conn:
            # إحصائيات عامة
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT 
                    COUNT(*) as total_products,
                    SUM(current_stock) as total_quantity,
                    SUM(current_stock * p.unit_cost) as total_value,
                    AVG(current_stock) as avg_stock
                FROM inventory i
                JOIN products p ON i.product_id = p.id
                WHERE p.is_active = 1
            ''')
            
            general_stats = dict(zip([desc[0] for desc in cursor.description], cursor.fetchone()))
            
            # حركات الفترة
            cursor.execute('''
                SELECT 
                    movement_type,
                    SUM(quantity) as total_quantity,
                    SUM(total_cost) as total_value
                FROM inventory_movements
                WHERE date(created_at) BETWEEN ? AND ?
                GROUP BY movement_type
            ''', (start_date.isoformat(), end_date.isoformat()))
            
            movement_stats = [dict(zip([desc[0] for desc in cursor.description], row)) 
                            for row in cursor.fetchall()]
            
            # المنتجات الأكثر حركة
            cursor.execute('''
                SELECT 
                    p.name,
                    SUM(ABS(im.quantity)) as total_movements
                FROM inventory_movements im
                JOIN products p ON im.product_id = p.id
                WHERE date(im.created_at) BETWEEN ? AND ?
                GROUP BY p.id, p.name
                ORDER BY total_movements DESC
                LIMIT 10
            ''', (start_date.isoformat(), end_date.isoformat()))
            
            top_movements = [dict(zip([desc[0] for desc in cursor.description], row)) 
                           for row in cursor.fetchall()]
        
        return {
            "report_period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat()
            },
            "general_statistics": {
                "total_products": general_stats['total_products'] or 0,
                "total_quantity": general_stats['total_quantity'] or 0,
                "total_value": general_stats['total_value'] or 0,
                "average_stock": round(general_stats['avg_stock'] or 0, 2)
            },
            "movement_statistics": movement_stats,
            "top_movement_products": top_movements,
            "generated_at": datetime.now().isoformat()
        }
    
    def forecast_demand(self, product_id: str, days_ahead: int = 30) -> Dict[str, Any]:
        """توقع طلب المستقبل للمنتج"""
        with sqlite3.connect(self.db.db_path) as conn:
            cursor = conn.cursor()
            
            # جلب البيانات التاريخية لحركة الخروج
            cursor.execute('''
                SELECT 
                    date(created_at) as movement_date,
                    SUM(quantity) as daily_out
                FROM inventory_movements
                WHERE product_id = ? AND movement_type = 'out'
                    AND created_at >= date('now', '-90 days')
                GROUP BY date(created_at)
                ORDER BY movement_date
            ''', (product_id,))
            
            historical_data = [dict(zip([desc[0] for desc in cursor.description], row)) 
                             for row in cursor.fetchall()]
            
            if not historical_data:
                return {"error": "لا توجد بيانات تاريخية كافية"}
            
            # حساب المتوسط والانحراف المعياري
            daily_outs = [row['daily_out'] for row in historical_data]
            avg_daily_out = np.mean(daily_outs)
            std_daily_out = np.std(daily_outs)
            
            # توقع الطلب
            forecasted_demand = []
            for day in range(1, days_ahead + 1):
                forecast_date = datetime.now() + timedelta(days=day)
                forecasted_quantity = max(0, avg_daily_out + (np.random.normal(0, std_daily_out)))
                forecasted_demand.append({
                    "date": forecast_date.date().isoformat(),
                    "forecasted_demand": round(forecasted_quantity, 2),
                    "confidence_interval": [
                        round(max(0, avg_daily_out - 1.96 * std_daily_out), 2),
                        round(avg_daily_out + 1.96 * std_daily_out, 2)
                    ]
                })
            
            return {
                "product_id": product_id,
                "forecast_period": {
                    "start_date": datetime.now().date().isoformat(),
                    "end_date": (datetime.now() + timedelta(days=days_ahead)).date().isoformat()
                },
                "historical_analysis": {
                    "data_points": len(historical_data),
                    "average_daily_demand": round(avg_daily_out, 2),
                    "demand_variability": round(std_daily_out, 2),
                    "trend": "مستقر"  # يمكن تحسينه بتحليل الاتجاه
                },
                "forecast": forecasted_demand,
                "recommendations": self._generate_recommendations(product_id, avg_daily_out, days_ahead)
            }
    
    def _generate_recommendations(self, product_id: str, avg_daily_demand: float, forecast_days: int) -> List[str]:
        """توليد توصيات إدارة المخزون"""
        snapshot = self.get_inventory_snapshot(product_id)
        if not snapshot:
            return []
        
        recommendations = []
        
        # توصية إعادة الطلب
        if snapshot.current_stock <= snapshot.reorder_point:
            recommended_order_quantity = max(
                snapshot.max_stock_level - snapshot.current_stock,
                int(avg_daily_demand * 14)  # طلب يكفي لأسبوعين
            )
            recommendations.append(
                f"يوصى بطلب {recommended_order_quantity} وحدة لإعادة تموين المخزون"
            )
        
        # توصية تقليل الطلب
        if snapshot.stock_level == StockLevel.CRITICAL:
            recommendations.append(
                "المخزون في مستوى حرج - يفضل تعليق المبيعات أو التسعير العاجل"
            )
        
        # توصية تحليل الطلب
        if snapshot.days_of_stock < 7:
            recommendations.append(
                "المخزون سينفد خلال أقل من أسبوع - يفضل مراجعة أنماط الطلب"
            )
        
        return recommendations
    
    def export_inventory_data(self, format_type: str = "excel") -> str:
        """تصدير بيانات المخزون"""
        products = self.db.get_all_products()
        
        # إضافة معلومات المخزون
        for product in products:
            snapshot = self.get_inventory_snapshot(product['id'])
            if snapshot:
                product['current_stock'] = snapshot.current_stock
                product['stock_level'] = snapshot.stock_level.value
                product['days_of_stock'] = round(snapshot.days_of_stock, 1)
                product['value_of_stock'] = round(snapshot.value_of_stock, 2)
        
        # إنشاء DataFrame
        df = pd.DataFrame(products)
        
        # تصدير حسب النوع المطلوب
        if format_type.lower() == "excel":
            filename = f"inventory_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            df.to_excel(filename, index=False, sheet_name="مخزون المنتجات")
            logger.info(f"تم تصدير التقرير إلى Excel: {filename}")
            return filename
            
        elif format_type.lower() == "csv":
            filename = f"inventory_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            logger.info(f"تم تصدير التقرير إلى CSV: {filename}")
            return filename
        
        else:
            raise ValueError(f"نوع التصدير غير مدعوم: {format_type}")

class ReorderSystem:
    """نظام إعادة الطلب التلقائي"""
    
    def __init__(self, inventory_manager: InventoryManager):
        self.manager = inventory_manager
    
    def check_and_generate_reorders(self) -> List[Dict[str, Any]]:
        """فحص المنتجات وتوليد أوامر إعادة الطلب"""
        low_stock_products = self.manager.get_low_stock_products()
        
        reorder_recommendations = []
        
        for product in low_stock_products:
            if product.get('needs_restock', False):
                current_stock = product['current_stock']
                max_stock = product['max_stock_level']
                recommended_quantity = max_stock - current_stock
                
                reorder_recommendations.append({
                    "product_id": product['id'],
                    "product_name": product['name'],
                    "current_stock": current_stock,
                    "recommended_order_quantity": recommended_quantity,
                    "estimated_cost": recommended_quantity * product['unit_cost'],
                    "priority": "عالية" if current_stock < 10 else "متوسطة",
                    "supplier": product['supplier'],
                    "reason": "إعادة تموين المخزون المنخفض"
                })
        
        return reorder_recommendations
    
    def simulate_supply_chain(self, days_ahead: int = 30) -> Dict[str, Any]:
        """محاكاة سلسلة التوريد للتخطيط المستقبلي"""
        all_products = self.manager.db.get_all_products()
        supply_simulation = {
            "simulation_period": f"{days_ahead} يوم",
            "products_at_risk": [],
            "supply_recommendations": [],
            "cost_analysis": {},
            "generated_at": datetime.now().isoformat()
        }
        
        total_restock_cost = 0
        high_risk_products = 0
        
        for product in all_products:
            snapshot = self.manager.get_inventory_snapshot(product['id'])
            if not snapshot:
                continue
            
            # توقع نفاد المخزون
            daily_demand = max(1, snapshot.current_stock / max(1, snapshot.days_of_stock))
            days_until_stockout = snapshot.current_stock / daily_demand
            
            if days_until_stockout <= days_ahead:
                high_risk_products += 1
                
                # حساب كمية إعادة الطلب
                target_stock = max(snapshot.max_stock_level, int(daily_demand * days_ahead * 1.5))
                reorder_quantity = max(0, target_stock - snapshot.current_stock)
                
                if reorder_quantity > 0:
                    restock_cost = reorder_quantity * product['unit_cost']
                    total_restock_cost += restock_cost
                    
                    supply_simulation["products_at_risk"].append({
                        "product_id": product['id'],
                        "product_name": product['name'],
                        "current_stock": snapshot.current_stock,
                        "days_until_stockout": round(days_until_stockout, 1),
                        "recommended_restock": reorder_quantity,
                        "restock_cost": round(restock_cost, 2),
                        "risk_level": "عالية" if days_until_stockout < 7 else "متوسطة"
                    })
        
        supply_simulation["cost_analysis"] = {
            "total_products_at_risk": high_risk_products,
            "total_restock_cost": round(total_restock_cost, 2),
            "average_cost_per_product": round(total_restock_cost / max(1, high_risk_products), 2)
        }
        
        return supply_simulation

# مثال على الاستخدام
def main():
    """دالة رئيسية للاختبار"""
    print("🚀 بدء تشغيل نظام إدارة المخزون المتكامل")
    
    # إنشاء قاعدة البيانات
    db = InventoryDatabase("test_inventory.db")
    
    # إنشاء مدير المخزون
    inventory_manager = InventoryManager(db)
    
    # إضافة منتجات تجريبية
    sample_products = [
        Product(
            id="P001",
            name="دفتر طالب A4",
            sku="NOTEBOOK-A4-80P",
            size="A4",
            pages_count=80,
            paper_type="ورق عادي",
            cover_type="ورق مقوى",
            binding_type="دبوس معدني",
            print_type="أحادي اللون",
            unit_cost=663.60,
            selling_price=948.10,
            category="دفاتر الطلاب",
            supplier="شركة الطباعة الوطنية"
        ),
        Product(
            id="P002",
            name="دفتر ملاحظات B5",
            sku="NOTEBOOK-B5-100P",
            size="B5",
            pages_count=100,
            paper_type="ورق نظيف",
            cover_type="كرتون مقوى",
            binding_type="حلزوني",
            print_type="ألوان جزئية",
            unit_cost=890.50,
            selling_price=1200.75,
            category="مذكرات وملاحظات",
            supplier="شركة الطباعة الوطنية"
        )
    ]
    
    # إضافة المنتجات
    # حذف البيانات السابقة للاختبار
    with sqlite3.connect("test_inventory.db") as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products")
        cursor.execute("DELETE FROM inventory")
        conn.commit()
    
    for product in sample_products:
        db.add_product(product)
    
    # محاكاة حركات المخزون
    print("\n📦 محاكاة حركات المخزون...")
    
    # إضافة مخزون
    inventory_manager.adjust_stock("P001", 150, "استلام طلب شراء", "PO-001")
    inventory_manager.adjust_stock("P002", 85, "استلام طلب شراء", "PO-002")
    
    # خروج مبيعات
    inventory_manager.adjust_stock("P001", -25, "مبيعات يومية", "INV-001")
    inventory_manager.adjust_stock("P002", -10, "مبيعات يومية", "INV-002")
    
    # فحص حالة المخزون
    print("\n📊 حالة المخزون الحالية:")
    for product in sample_products:
        snapshot = inventory_manager.get_inventory_snapshot(product.id)
        if snapshot:
            print(f"  {product.name}: {snapshot.current_stock} قطعة ({snapshot.stock_level.value})")
    
    # جلب المنتجات ذات المخزون المنخفض
    print("\n⚠️ المنتجات ذات المخزون المنخفض:")
    low_stock = inventory_manager.get_low_stock_products()
    for product in low_stock:
        print(f"  - {product['name']}: {product['current_stock']} قطعة")
    
    # إنشاء تقرير المخزون
    print("\n📈 إنشاء تقرير المخزون...")
    end_date = date.today()
    start_date = end_date - timedelta(days=30)
    
    report = inventory_manager.get_inventory_report(start_date, end_date)
    print(f"  إجمالي المنتجات: {report['general_statistics']['total_products']}")
    print(f"  إجمالي القيمة: {report['general_statistics']['total_value']:.2f} دج")
    
    # توقع الطلب
    print("\n🔮 توقع طلب المستقبل...")
    forecast = inventory_manager.forecast_demand("P001", 30)
    if "forecast" in forecast:
        print(f"  توقع الطلب خلال 30 يوم: {sum(day['forecasted_demand'] for day in forecast['forecast']):.0f} قطعة")
    
    # فحص إعادة الطلب
    print("\n🔄 فحص أوامر إعادة الطلب...")
    reorder_system = ReorderSystem(inventory_manager)
    reorder_recs = reorder_system.check_and_generate_reorders()
    print(f"  عدد المنتجات التي تحتاج إعادة طلب: {len(reorder_recs)}")
    
    # محاكاة سلسلة التوريد
    print("\n⛓️ محاكاة سلسلة التوريد...")
    supply_sim = reorder_system.simulate_supply_chain(30)
    print(f"  المنتجات المعرضة للخطر: {supply_sim['cost_analysis']['total_products_at_risk']}")
    print(f"  تكلفة إعادة التموين الإجمالية: {supply_sim['cost_analysis']['total_restock_cost']:.2f} دج")
    
    # تصدير البيانات
    print("\n💾 تصدير بيانات المخزون...")
    excel_file = inventory_manager.export_inventory_data("excel")
    csv_file = inventory_manager.export_inventory_data("csv")
    print(f"  ملف Excel: {excel_file}")
    print(f"  ملف CSV: {csv_file}")
    
    print("\n✅ انتهى تشغيل نظام إدارة المخزون بنجاح!")
    
    return {
        "database": db,
        "inventory_manager": inventory_manager,
        "reorder_system": reorder_system,
        "reports": {
            "inventory_status": [inventory_manager.get_inventory_snapshot(p.id) for p in sample_products],
            "low_stock_products": low_stock,
            "reorder_recommendations": reorder_recs,
            "supply_chain_simulation": supply_sim
        }
    }

if __name__ == "__main__":
    # تشغيل الاختبار
    results = main()
    
    # عرض النتائج
    print(f"\n🎯 ملخص النتائج:")
    print(f"  قاعدة البيانات: {results['database'].db_path}")
    print(f"  إجمالي المنتجات: {len(results['reports']['inventory_status'])}")
    print(f"  منتجات مخزون منخفض: {len(results['reports']['low_stock_products'])}")
    print(f"  توصيات إعادة الطلب: {len(results['reports']['reorder_recommendations'])}")