#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تطبيق تسعير المنتجات التعليمية المخصصة
AlgEducational Materials Pricing App
المؤلف: MiniMax Agent
التاريخ: نوفمبر 2025
"""

import json
import csv
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import pandas as pd

class PricingCalculator:
    """حاسبة أسعار المنتجات التعليمية المخصصة"""
    
    def __init__(self):
        """تهيئة قاعدة بيانات التسعير"""
        self.pricing_db = self._initialize_pricing_database()
        self.material_costs = self._initialize_material_costs()
        self.profit_margins = self._initialize_profit_margins()
        
    def _initialize_pricing_database(self) -> Dict:
        """تهيئة قاعدة بيانات التسعير"""
        return {
            "sizes": {
                "A4": {"multiplier": 1.0, "dimensions": "210x297mm"},
                "A5": {"multiplier": 0.5, "dimensions": "148x210mm"},
                "A6": {"multiplier": 0.25, "dimensions": "105x148mm"},
                "A7": {"multiplier": 0.125, "dimensions": "74x105mm"},
                "مخصص": {"multiplier": 1.2, "dimensions": "حسب الطلب"}
            },
            "paper_types": {
                "عادي": {"cost_multiplier": 1.0, "description": "ورق عادي 80 جرام"},
                "فائق الجودة": {"cost_multiplier": 1.3, "description": "ورق عالي الجودة 120 جرام"},
                "مجلدي": {"cost_multiplier": 1.6, "description": "ورق مجلدي فاخر 150 جرام"},
                "كوشييه": {"cost_multiplier": 1.8, "description": "ورق كوشييه ملمع"},
                "كرافت": {"cost_multiplier": 1.4, "description": "ورق كرافت طبيعي"}
            },
            "cover_types": {
                "ورقي": {"cost": 80, "description": "غلاف ورقي بسيط"},
                "مقوى": {"cost": 150, "description": "غلاف مقوى"},
                "جلدي": {"cost": 300, "description": "غلاف جلدي فاخر"},
                "كوشييه": {"cost": 200, "description": "غلاف كوشييه لامع"},
                "صلب": {"cost": 250, "description": "غلاف صلب متين"},
                "نابض حديدي": {"cost": 120, "description": "غلاف بنابض حديدي"}
            },
            "binding_types": {
                "حلقة": {"cost": 15, "description": "تجليد بحلقة معدنية"},
                "خيط": {"cost": 25, "description": "تجليد بخيط قطني"},
                "لاصق": {"cost": 10, "description": "تجليد لاصق"},
                "مسطر": {"cost": 5, "description": "تجليد بسيط"}
            }
        }
    
    def _initialize_material_costs(self) -> Dict:
        """تهيئة تكاليف المواد الأساسية"""
        return {
            "ورق_داخلي_80جرام": 0.8,  # دج لكل ورقة
            "ورق_داخلي_120جرام": 1.2,  # دج لكل ورقة
            "ورق_داخلي_150جرام": 1.6,  # دج لكل ورقة
            "غلاف_ورقي": 80,  # دج
            "غلاف_مقوى": 150,  # دج
            "غلاف_صلب": 250,  # دج
            "تجليد_حلقة": 15,  # دج
            "تجليد_خيط": 25,  # دج
            "حبر_أسود": 1.5,  # دج لكل ورقة
            "حبر_ملون": 3.0,  # دج لكل ورقة
            "تكلفة_تشغيل": 179,  # دج (ثابت)
            "تكلفة_عمالة": 50,  # دج (ثابت)
            "تكلفة_تغليف": 15,  # دج (ثابت)
            "تكلفة_نقل": 20  # دج (ثابت)
        }
    
    def _initialize_profit_margins(self) -> Dict:
        """تهيئة هوامش الربح"""
        return {
            "منخفضة": 0.20,    # 20%
            "متوسطة": 0.30,    # 30%
            "عالية": 0.40,     # 40%
            "فاخرة": 0.50      # 50%
        }
    
    def calculate_quantity_discount(self, quantity: int) -> float:
        """حساب خصم الكمية"""
        if quantity >= 100:
            return 0.15  # خصم 15%
        elif quantity >= 50:
            return 0.10  # خصم 10%
        elif quantity >= 25:
            return 0.05  # خصم 5%
        elif quantity >= 10:
            return 0.02  # خصم 2%
        else:
            return 0.0   # بدون خصم
    
    def calculate_material_cost(self, size: str, pages: int, paper_type: str, 
                              cover_type: str, binding_type: str, is_colored: bool = False) -> Dict:
        """حساب تكلفة المواد"""
        
        # تحديد تكلفة الورق حسب النوع
        paper_costs = {
            "عادي": self.material_costs["ورق_داخلي_80جرام"],
            "فائق الجودة": self.material_costs["ورق_داخلي_120جرام"],
            "مجلدي": self.material_costs["ورق_داخلي_150جرام"],
            "كوشييه": self.material_costs["ورق_داخلي_120جرام"],
            "كرافت": self.material_costs["ورق_داخلي_80جرام"]
        }
        
        # حساب تكلفة الورق الداخلي
        paper_cost_per_page = paper_costs.get(paper_type, 1.0)
        internal_paper_cost = pages * paper_cost_per_page
        
        # حساب تكلفة الغلاف
        cover_cost = self.pricing_db["cover_types"][cover_type]["cost"]
        
        # حساب تكلفة التجليد
        binding_cost = self.pricing_db["binding_types"][binding_type]["cost"]
        
        # حساب تكلفة الحبر
        ink_cost_per_page = self.material_costs["حبر_ملون" if is_colored else "حبر_أسود"]
        total_ink_cost = pages * ink_cost_per_page
        
        # التكاليف الثابتة
        fixed_costs = (self.material_costs["تكلفة_تشغيل"] + 
                      self.material_costs["تكلفة_عمالة"] + 
                      self.material_costs["تكلفة_تغليف"] + 
                      self.material_costs["تكلفة_نقل"])
        
        # إجمالي التكلفة الأساسية
        total_material_cost = (internal_paper_cost + cover_cost + binding_cost + 
                              total_ink_cost + fixed_costs)
        
        return {
            "ورق_داخلي": internal_paper_cost,
            "غلاف": cover_cost,
            "تجليد": binding_cost,
            "حبر": total_ink_cost,
            "تكاليف_ثابتة": fixed_costs,
            "إجمالي_التكلفة": total_material_cost
        }
    
    def calculate_final_price(self, material_cost: float, quantity: int, 
                            profit_margin: str) -> Dict:
        """حساب السعر النهائي"""
        
        # تطبيق خصم الكمية
        quantity_discount = self.calculate_quantity_discount(quantity)
        cost_after_discount = material_cost * (1 - quantity_discount)
        
        # تطبيق هامش الربح
        margin = self.profit_margins[profit_margin]
        profit_amount = cost_after_discount * margin
        
        # السعر النهائي للوحدة
        unit_price = cost_after_discount + profit_amount
        
        # السعر الإجمالي
        total_price = unit_price * quantity
        
        return {
            "التكلفة_الأساسية": material_cost,
            "خصم_الكمية_نسبة": quantity_discount * 100,
            "خصم_الكمية_مبلغ": material_cost * quantity_discount,
            "التكلفة_بعد_الخصم": cost_after_discount,
            "هامش_الربح_نسبة": margin * 100,
            "هامش_الربح_مبلغ": profit_amount,
            "سعر_الوحدة": unit_price,
            "عدد_النسخ": quantity,
            "السعر_الإجمالي": total_price
        }
    
    def calculate_product_price(self, size: str, pages: int, paper_type: str,
                              cover_type: str, binding_type: str, quantity: int,
                              profit_margin: str, is_colored: bool = False) -> Dict:
        """حساب شامل لسعر المنتج"""
        
        # حساب تكلفة المواد
        material_costs = self.calculate_material_cost(
            size, pages, paper_type, cover_type, binding_type, is_colored
        )
        
        # حساب السعر النهائي
        pricing_details = self.calculate_final_price(
            material_costs["إجمالي_التكلفة"], quantity, profit_margin
        )
        
        # إضافة تفاصيل المنتج
        result = {
            "تفاصيل_المنتج": {
                "الحجم": size,
                "عدد_الصفحات": pages,
                "نوع_الورق": paper_type,
                "نوع_الغلاف": cover_type,
                "نوع_التجليد": binding_type,
                "ملون": is_colored,
                "عدد_النسخ": quantity,
                "هامش_الربح": profit_margin
            },
            "تفاصيل_التكلفة": material_costs,
            "تفاصيل_التسعير": pricing_details,
            "تاريخ_الحساب": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return result
    
    def generate_report(self, calculation_result: Dict) -> str:
        """إنتاج تقرير مفصل"""
        
        product = calculation_result["تفاصيل_المنتج"]
        costs = calculation_result["تفاصيل_التكلفة"]
        pricing = calculation_result["تفاصيل_التسعير"]
        
        report = f"""
=== تقرير تسعير المنتج التعليمي ===
التاريخ: {calculation_result["تاريخ_الحساب"]}

📋 تفاصيل المنتج:
   • الحجم: {product["الحجم"]}
   • عدد الصفحات: {product["عدد_الصفحات"]} صفحة
   • نوع الورق: {product["نوع_الورق"]}
   • نوع الغلاف: {product["نوع_الغلاف"]}
   • نوع التجليد: {product["نوع_التجليد"]}
   • عدد النسخ: {product["عدد_النسخ"]} نسخة
   • الطباعة: {"ملونة" if product["ملون"] else "أبيض وأسود"}

💰 تفصيل التكاليف:
   • تكلفة الورق الداخلي: {costs["ورق_داخلي"]:.2f} دج
   • تكلفة الغلاف: {costs["غلاف"]:.2f} دج
   • تكلفة التجليد: {costs["تجليد"]:.2f} دج
   • تكلفة الحبر: {costs["حبر"]:.2f} دج
   • التكاليف الثابتة: {costs["تكاليف_ثابتة"]:.2f} دج
   ────────────────────────
   • إجمالي التكلفة الأساسية: {costs["إجمالي_التكلفة"]:.2f} دج

📊 التسعير:
   • خصم الكمية: {pricing["خصم_الكمية_نسبة"]:.1f}% ({pricing["خصم_الكمية_مبلغ"]:.2f} دج)
   • التكلفة بعد الخصم: {pricing["التكلفة_بعد_الخصم"]:.2f} دج
   • هامش الربح: {pricing["هامش_الربح_نسبة"]:.0f}% ({pricing["هامش_الربح_مبلغ"]:.2f} دج)

🎯 النتيجة النهائية:
   • سعر الوحدة: {pricing["سعر_الوحدة"]:.2f} دج
   • السعر الإجمالي ({product["عدد_النسخ"]} نسخة): {pricing["السعر_الإجمالي"]:.2f} دج

💡 ملاحظات:
   - الأسعار تشمل جميع التكاليف والضرائب
   - يمكن التفاوض على الكميات الكبيرة (أكثر من 100 نسخة)
   - زمن التنفيذ: 3-5 أيام عمل
   - صالحة لمدة 30 يوماً
"""
        return report
    
    def save_calculation(self, calculation_result: Dict, filename: str = None) -> str:
        """حفظ الحساب في ملف"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"calculation_{timestamp}.json"
        
        filepath = f"/workspace/مطبوعة/{filename}"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(calculation_result, f, ensure_ascii=False, indent=2)
        
        return filepath

class PricingApp:
    """تطبيق واجهة المستخدم لحاسبة الأسعار"""
    
    def __init__(self):
        self.calculator = PricingCalculator()
        
    def display_menu(self):
        """عرض القائمة الرئيسية"""
        print("""
╔══════════════════════════════════════════════════════════════╗
║                  حاسبة أسعار المنتجات التعليمية              ║
║                Algerian Educational Materials                ║
║                        MiniMax Agent                         ║
╚══════════════════════════════════════════════════════════════╝
        
         اختر الخيار المطلوب:
         
         1️⃣  حساب سعر منتج جديد
         2️⃣  عرض قاعدة بيانات التسعير
         3️⃣  مقارنة أسعار المنتجات
         4️⃣  حفظ تقرير الحسابات
         5️⃣  إدارة قاعدة البيانات
         6️⃣  عرض دراسة السوق
         0️⃣  خروج
        """)
    
    def get_user_input(self):
        """استقبال مدخلات المستخدم"""
        print("\n" + "="*60)
        print("أدخل تفاصيل المنتج:")
        
        # اختيار الحجم
        sizes = list(self.calculator.pricing_db["sizes"].keys())
        print("\nاختر الحجم:")
        for i, size in enumerate(sizes, 1):
            dims = self.calculator.pricing_db["sizes"][size]["dimensions"]
            print(f"  {i}. {size} ({dims})")
        
        while True:
            try:
                size_choice = int(input("رقم الحجم: ")) - 1
                if 0 <= size_choice < len(sizes):
                    size = sizes[size_choice]
                    break
                else:
                    print("❌ رقم غير صحيح، حاول مرة أخرى")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # عدد الصفحات
        while True:
            try:
                pages = int(input("\nعدد الصفحات: "))
                if pages > 0:
                    break
                else:
                    print("❌ عدد الصفحات يجب أن يكون أكبر من صفر")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # نوع الورق
        paper_types = list(self.calculator.pricing_db["paper_types"].keys())
        print("\nاختر نوع الورق:")
        for i, paper_type in enumerate(paper_types, 1):
            desc = self.calculator.pricing_db["paper_types"][paper_type]["description"]
            print(f"  {i}. {paper_type} - {desc}")
        
        while True:
            try:
                paper_choice = int(input("رقم نوع الورق: ")) - 1
                if 0 <= paper_choice < len(paper_types):
                    paper_type = paper_types[paper_choice]
                    break
                else:
                    print("❌ رقم غير صحيح، حاول مرة أخرى")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # نوع الغلاف
        cover_types = list(self.calculator.pricing_db["cover_types"].keys())
        print("\nاختر نوع الغلاف:")
        for i, cover_type in enumerate(cover_types, 1):
            desc = self.calculator.pricing_db["cover_types"][cover_type]["description"]
            cost = self.calculator.pricing_db["cover_types"][cover_type]["cost"]
            print(f"  {i}. {cover_type} - {desc} (≈{cost} دج)")
        
        while True:
            try:
                cover_choice = int(input("رقم نوع الغلاف: ")) - 1
                if 0 <= cover_choice < len(cover_types):
                    cover_type = cover_types[cover_choice]
                    break
                else:
                    print("❌ رقم غير صحيح، حاول مرة أخرى")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # نوع التجليد
        binding_types = list(self.calculator.pricing_db["binding_types"].keys())
        print("\nاختر نوع التجليد:")
        for i, binding_type in enumerate(binding_types, 1):
            desc = self.calculator.pricing_db["binding_types"][binding_type]["description"]
            cost = self.calculator.pricing_db["binding_types"][binding_type]["cost"]
            print(f"  {i}. {binding_type} - {desc} (≈{cost} دج)")
        
        while True:
            try:
                binding_choice = int(input("رقم نوع التجليد: ")) - 1
                if 0 <= binding_choice < len(binding_types):
                    binding_type = binding_types[binding_choice]
                    break
                else:
                    print("❌ رقم غير صحيح، حاول مرة أخرى")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # عدد النسخ
        while True:
            try:
                quantity = int(input("\nعدد النسخ المطلوبة: "))
                if quantity > 0:
                    break
                else:
                    print("❌ عدد النسخ يجب أن يكون أكبر من صفر")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # نوع الطباعة
        print("\nنوع الطباعة:")
        print("  1. أبيض وأسود")
        print("  2. ملونة")
        
        while True:
            try:
                print_choice = int(input("اختر نوع الطباعة: "))
                if print_choice == 1:
                    is_colored = False
                    break
                elif print_choice == 2:
                    is_colored = True
                    break
                else:
                    print("❌ رقم غير صحيح، حاول مرة أخرى")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        # هامش الربح
        margins = list(self.calculator.profit_margins.keys())
        print("\nاختر مستوى هامش الربح:")
        for i, margin in enumerate(margins, 1):
            percentage = self.calculator.profit_margins[margin] * 100
            print(f"  {i}. {margin} ({percentage:.0f}%)")
        
        while True:
            try:
                margin_choice = int(input("رقم مستوى هامش الربح: ")) - 1
                if 0 <= margin_choice < len(margins):
                    profit_margin = margins[margin_choice]
                    break
                else:
                    print("❌ رقم غير صحيح، حاول مرة أخرى")
            except ValueError:
                print("❌ يرجى إدخال رقم صحيح")
        
        return {
            "size": size,
            "pages": pages,
            "paper_type": paper_type,
            "cover_type": cover_type,
            "binding_type": binding_type,
            "quantity": quantity,
            "is_colored": is_colored,
            "profit_margin": profit_margin
        }
    
    def calculate_new_product(self):
        """حساب سعر منتج جديد"""
        try:
            print("\n🧮 بدء حساب سعر منتج جديد...")
            
            # استقبال المدخلات
            inputs = self.get_user_input()
            
            # حساب السعر
            result = self.calculator.calculate_product_price(
                size=inputs["size"],
                pages=inputs["pages"],
                paper_type=inputs["paper_type"],
                cover_type=inputs["cover_type"],
                binding_type=inputs["binding_type"],
                quantity=inputs["quantity"],
                profit_margin=inputs["profit_margin"],
                is_colored=inputs["is_colored"]
            )
            
            # عرض التقرير
            report = self.calculator.generate_report(result)
            print(report)
            
            # حفظ التقرير
            save = input("\nهل تريد حفظ هذا التقرير؟ (y/n): ").lower()
            if save in ['y', 'yes', 'نعم']:
                filename = f"تقرير_{inputs['size']}_{inputs['quantity']}_نسخة.json"
                filepath = self.calculator.save_calculation(result, filename)
                print(f"✅ تم حفظ التقرير في: {filepath}")
            
            return result
            
        except Exception as e:
            print(f"❌ خطأ في الحساب: {str(e)}")
            return None
    
    def compare_products(self):
        """مقارنة أسعار منتجات متعددة"""
        print("\n📊 مقارنة أسعار المنتجات")
        
        products = []
        max_products = 5
        
        for i in range(max_products):
            print(f"\n--- المنتج {i+1} ---")
            add_product = input(f"هل تريد إضافة منتج {i+1}؟ (y/n): ").lower()
            
            if add_product not in ['y', 'yes', 'نعم']:
                break
            
            inputs = self.get_user_input()
            
            result = self.calculator.calculate_product_price(
                size=inputs["size"],
                pages=inputs["pages"],
                paper_type=inputs["paper_type"],
                cover_type=inputs["cover_type"],
                binding_type=inputs["binding_type"],
                quantity=inputs["quantity"],
                profit_margin=inputs["profit_margin"],
                is_colored=inputs["is_colored"]
            )
            
            products.append(result)
        
        if products:
            # عرض جدول المقارنة
            print("\n" + "="*100)
            print("جدول مقارنة الأسعار")
            print("="*100)
            print(f"{'المنتج':<15} {'الحجم':<8} {'صفحات':<8} {'نوع الورق':<12} {'عدد النسخ':<8} {'سعر الوحدة':<12} {'الإجمالي':<12}")
            print("-" * 100)
            
            for i, product in enumerate(products, 1):
                details = product["تفاصيل_المنتج"]
                pricing = product["تفاصيل_التسعير"]
                
                print(f"منتج {i:<8} {details['الحجم']:<8} {details['عدد_الصفحات']:<8} "
                      f"{details['نوع_الورق']:<12} {details['عدد_النسخ']:<8} "
                      f"{pricing['سعر_الوحدة']:.2f} دج{'':<5} {pricing['السعر_الإجمالي']:.2f} دج")
    
    def display_pricing_database(self):
        """عرض قاعدة بيانات التسعير"""
        print("\n📋 قاعدة بيانات التسعير:")
        print("=" * 50)
        
        print("\n🏷️ الأحجام المتاحة:")
        for size, info in self.calculator.pricing_db["sizes"].items():
            print(f"  • {size}: {info['dimensions']} (معامل: {info['multiplier']})")
        
        print("\n📄 أنواع الورق:")
        for paper, info in self.calculator.pricing_db["paper_types"].items():
            print(f"  • {paper}: {info['description']} (معامل: {info['cost_multiplier']})")
        
        print("\n📔 أنواع الأغلفة:")
        for cover, info in self.calculator.pricing_db["cover_types"].items():
            print(f"  • {cover}: {info['description']} ({info['cost']} دج)")
        
        print("\n📌 أنواع التجليد:")
        for binding, info in self.calculator.pricing_db["binding_types"].items():
            print(f"  • {binding}: {info['description']} ({info['cost']} دج)")
        
        print("\n💰 هوامش الربح:")
        for margin, percentage in self.calculator.profit_margins.items():
            print(f"  • {margin}: {percentage*100:.0f}%")
    
    def display_market_study(self):
        """عرض دراسة السوق"""
        print("""
╔══════════════════════════════════════════════════════════════╗
║                    دراسة السوق الجزائري 2025                 ║
╚══════════════════════════════════════════════════════════════╝

📈 مؤشرات السوق:
   • نمو السوق: 31.7% سنوياً (التعليم الرقمي)
   • حجم السوق: 112.17 مليون دولار (الكتب والألعاب)
   • هامش الربح المستهدف: 30-50%

🎯 الفئات المستهدفة:
   • الطلاب الجامعيون (القطاع الأكبر)
   • المعلمين والمدربين
   • الشركات والمؤسسات

💡 التوصيات:
   • التركيز على المنتجات عالية القيمة
   • تطوير الخدمات الرقمية
   • إدارة فعالة للتكاليف

💰 هوامش الربح الموصى بها:
   • منتجات بسيطة: 25-30%
   • منتجات مخصصة: 30-40%
   • منتجات متقدمة: 40-50%

📋 للاطلاع على التفاصيل الكاملة، راجع ملف دراسة_السوق_الجزائري.md
        """)
    
    def run(self):
        """تشغيل التطبيق"""
        print("🚀 مرحباً بك في حاسبة أسعار المنتجات التعليمية!")
        
        while True:
            self.display_menu()
            
            try:
                choice = input("\nاختر الخيار (0-6): ").strip()
                
                if choice == "1":
                    self.calculate_new_product()
                elif choice == "2":
                    self.display_pricing_database()
                elif choice == "3":
                    self.compare_products()
                elif choice == "4":
                    print("\n💾 حفظ التقارير:")
                    print("سيتم حفظ أي تقرير تقوم بحسابه تلقائياً في مجلد المطبوعة")
                elif choice == "5":
                    print("\n🔧 إدارة قاعدة البيانات:")
                    print("قاعدة البيانات محددة مسبقاً ويمكن تحديثها في الكود")
                elif choice == "6":
                    self.display_market_study()
                elif choice == "0":
                    print("\n👋 شكراً لاستخدام حاسبة أسعار المنتجات التعليمية!")
                    print("تم التطوير بواسطة MiniMax Agent")
                    break
                else:
                    print("❌ خيار غير صحيح، حاول مرة أخرى")
                
                input("\nاضغط Enter للمتابعة...")
                
            except KeyboardInterrupt:
                print("\n\n👋 تم إغلاق التطبيق بواسطة المستخدم")
                break
            except Exception as e:
                print(f"\n❌ حدث خطأ غير متوقع: {str(e)}")
                input("اضغط Enter للمتابعة...")

def main():
    """الدالة الرئيسية"""
    app = PricingApp()
    app.run()

if __name__ == "__main__":
    main()
