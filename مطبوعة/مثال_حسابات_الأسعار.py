#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مثال توضيحي لحساب أسعار المنتجات التعليمية المخصصة
Demonstration Examples for Educational Materials Pricing
المؤلف: MiniMax Agent
"""

import sys
import os

# إضافة مسار المجلد الحالي للمكتبة
sys.path.append('/workspace/مطبوعة')

from تطبيق_تسعير_المنتجات import PricingCalculator

def demonstrate_pricing_examples():
    """أمثلة توضيحية لحساب أسعار المنتجات"""
    
    print("=" * 80)
    print("🔍 أمثلة توضيحية لحساب أسعار المنتجات التعليمية المخصصة")
    print("=" * 80)
    
    # إنشاء حاسبة الأسعار
    calculator = PricingCalculator()
    
    # قائمة الأمثلة
    examples = [
        {
            "اسم": "دفتر طالب بسيط",
            "الحجم": "A5",
            "عدد الصفحات": 80,
            "نوع الورق": "عادي",
            "نوع الغلاف": "ورقي",
            "نوع التجليد": "حلقة",
            "عدد النسخ": 25,
            "ملون": False,
            "هامش الربح": "متوسطة"
        },
        {
            "اسم": "دفتر جودة عالية",
            "الحجم": "A4",
            "عدد الصفحات": 120,
            "نوع الورق": "فائق الجودة",
            "نوع الغلاف": "مقوى",
            "نوع التجليد": "خيط",
            "عدد النسخ": 50,
            "ملون": True,
            "هامش الربح": "عالية"
        },
        {
            "اسم": "دفتر مخصص فاخر",
            "الحجم": "A5",
            "عدد الصفحات": 100,
            "نوع الورق": "مجلدي",
            "نوع الغلاف": "جلدي",
            "نوع التجليد": "خيط",
            "عدد النسخ": 10,
            "ملون": True,
            "هامش الربح": "فاخرة"
        },
        {
            "اسم": "كراسة ملاحظات بسيطة",
            "الحجم": "A6",
            "عدد الصفحات": 40,
            "نوع الورق": "كرافت",
            "نوع الغلاف": "ورقي",
            "نوع التجليد": "مسطر",
            "عدد النسخ": 100,
            "ملون": False,
            "هامش الربح": "منخفضة"
        },
        {
            "اسم": "دفتر تدريب شركات",
            "الحجم": "A4",
            "عدد الصفحات": 200,
            "نوع الورق": "فائق الجودة",
            "نوع الغلاف": "كوشييه",
            "نوع التجليد": "خيط",
            "عدد النسخ": 30,
            "ملون": True,
            "هامش الربح": "عالية"
        }
    ]
    
    results = []
    
    # حساب كل مثال
    for i, example in enumerate(examples, 1):
        print(f"\n{'='*60}")
        print(f"📋 مثال {i}: {example['اسم']}")
        print(f"{'='*60}")
        
        try:
            # حساب السعر
            result = calculator.calculate_product_price(
                size=example["الحجم"],
                pages=example["عدد الصفحات"],
                paper_type=example["نوع الورق"],
                cover_type=example["نوع الغلاف"],
                binding_type=example["نوع التجليد"],
                quantity=example["عدد النسخ"],
                profit_margin=example["هامش الربح"],
                is_colored=example["ملون"]
            )
            
            results.append(result)
            
            # عرض التقرير المفصل
            report = calculator.generate_report(result)
            print(report)
            
        except Exception as e:
            print(f"❌ خطأ في حساب {example['اسم']}: {str(e)}")
    
    # جدول مقارنة سريع
    print(f"\n{'='*100}")
    print("📊 جدول مقارنة سريع للأسعار")
    print(f"{'='*100}")
    print(f"{'المنتج':<25} {'الحجم':<8} {'صفحات':<8} {'نسخ':<6} {'سعر الوحدة':<12} {'الإجمالي':<15} {'هامش الربح':<10}")
    print("-" * 100)
    
    for result in results:
        details = result["تفاصيل_المنتج"]
        pricing = result["تفاصيل_التسعير"]
        
        product_name = details.get("اسم", f"منتج {results.index(result) + 1}")
        
        print(f"{product_name:<25} {details['الحجم']:<8} {details['عدد_الصفحات']:<8} "
              f"{details['عدد_النسخ']:<6} {pricing['سعر_الوحدة']:.2f} دج{'':<5} "
              f"{pricing['السعر_الإجمالي']:.2f} دج{'':<8} "
              f"{details['هامش_الربح']:<10}")
    
    return results

def analyze_profit_margins():
    """تحليل هوامش الربح"""
    
    print(f"\n{'='*80}")
    print("💰 تحليل هوامش الربح حسب نوع المنتج")
    print(f"{'='*80}")
    
    calculator = PricingCalculator()
    
    # منتجات مرجعية للمقارنة
    base_product = {
        "الحجم": "A5",
        "عدد الصفحات": 100,
        "نوع الورق": "عادي",
        "نوع الغلاف": "ورقي",
        "نوع التجليد": "حلقة",
        "عدد النسخ": 50,
        "ملون": False
    }
    
    margins = ["منخفضة", "متوسطة", "عالية", "فاخرة"]
    
    print(f"\n{'مستوى الربح':<12} {'هامش %':<8} {'سعر الوحدة':<12} {'الإجمالي':<15} {'الربح للوحدة':<12}")
    print("-" * 70)
    
    for margin in margins:
        result = calculator.calculate_product_price(
            size=base_product["الحجم"],
            pages=base_product["عدد الصفحات"],
            paper_type=base_product["نوع الورق"],
            cover_type=base_product["نوع الغلاف"],
            binding_type=base_product["نوع التجليد"],
            quantity=base_product["عدد النسخ"],
            profit_margin=margin,
            is_colored=base_product["ملون"]
        )
        
        pricing = result["تفاصيل_التسعير"]
        
        print(f"{margin:<12} {pricing['هامش_الربح_نسبة']:<8.0f} "
              f"{pricing['سعر_الوحدة']:.2f} دج{'':<5} "
              f"{pricing['السعر_الإجمالي']:.2f} دج{'':<8} "
              f"{pricing['هامش_الربح_مبلغ']:.2f} دج")

def quantity_discount_analysis():
    """تحليل خصم الكمية"""
    
    print(f"\n{'='*80}")
    print("🎯 تحليل خصم الكمية")
    print(f"{'='*80}")
    
    calculator = PricingCalculator()
    
    # منتج مرجعي
    base_product = {
        "الحجم": "A4",
        "عدد الصفحات": 100,
        "نوع الورق": "عادي",
        "نوع الغلاف": "ورقي",
        "نوع التجليد": "حلقة",
        "ملون": False,
        "هامش الربح": "متوسطة"
    }
    
    quantities = [5, 10, 25, 50, 100, 200, 500]
    
    print(f"\n{'عدد النسخ':<12} {'خصم %':<8} {'سعر الوحدة':<12} {'الإجمالي':<15} {'توفير':<12}")
    print("-" * 70)
    
    for quantity in quantities:
        result = calculator.calculate_product_price(
            size=base_product["الحجم"],
            pages=base_product["عدد الصفحات"],
            paper_type=base_product["نوع الورق"],
            cover_type=base_product["نوع الغلاف"],
            binding_type=base_product["نوع التجليد"],
            quantity=quantity,
            profit_margin=base_product["هامش الربح"],
            is_colored=base_product["ملون"]
        )
        
        pricing = result["تفاصيل_التسعير"]
        
        # حساب التوفير مقارنة بسعر 5 نسخ
        base_result = calculator.calculate_product_price(
            size=base_product["الحجم"],
            pages=base_product["عدد الصفحات"],
            paper_type=base_product["نوع الورق"],
            cover_type=base_product["نوع الغلاف"],
            binding_type=base_product["نوع التجليد"],
            quantity=5,
            profit_margin=base_product["هامش الربح"],
            is_colored=base_product["ملون"]
        )
        
        base_unit_price = base_result["تفاصيل_التسعير"]["سعر_الوحدة"]
        current_unit_price = pricing["سعر_الوحدة"]
        savings = base_unit_price - current_unit_price
        
        print(f"{quantity:<12} {pricing['خصم_الكمية_نسبة']:<8.0f} "
              f"{pricing['سعر_الوحدة']:.2f} دج{'':<5} "
              f"{pricing['السعر_الإجمالي']:.2f} دج{'':<8} "
              f"{savings:.2f} دج")

def material_cost_breakdown():
    """تفصيل تكاليف المواد"""
    
    print(f"\n{'='*80}")
    print("🧱 تفصيل تكاليف المواد حسب المنتج")
    print(f"{'='*80}")
    
    calculator = PricingCalculator()
    
    # منتجات مختلفة للمقارنة
    products = [
        {"اسم": "بسيط", "ورق": "عادي", "غلاف": "ورقي", "تجليد": "حلقة"},
        {"اسم": "متوسط", "ورق": "فائق الجودة", "غلاف": "مقوى", "تجليد": "خيط"},
        {"اسم": "فاخر", "ورق": "مجلدي", "غلاف": "جلدي", "تجليد": "خيط"}
    ]
    
    for product in products:
        print(f"\n📋 منتج {product['اسم']}:")
        print("-" * 50)
        
        result = calculator.calculate_product_price(
            size="A5",
            pages=100,
            paper_type=product["ورق"],
            cover_type=product["غلاف"],
            binding_type=product["تجليد"],
            quantity=50,
            profit_margin="متوسطة",
            is_colored=False
        )
        
        costs = result["تفاصيل_التكلفة"]
        
        print(f"  • ورق داخلي: {costs['ورق_داخلي']:.2f} دج ({costs['ورق_داخلي']/costs['إجمالي_التكلفة']*100:.1f}%)")
        print(f"  • غلاف: {costs['غلاف']:.2f} دج ({costs['غلاف']/costs['إجمالي_التكلفة']*100:.1f}%)")
        print(f"  • تجليد: {costs['تجليد']:.2f} دج ({costs['تجليد']/costs['إجمالي_التكلفة']*100:.1f}%)")
        print(f"  • حبر: {costs['حبر']:.2f} دج ({costs['حبر']/costs['إجمالي_التكلفة']*100:.1f}%)")
        print(f"  • تكاليف ثابتة: {costs['تكاليف_ثابتة']:.2f} دج ({costs['تكاليف_ثابتة']/costs['إجمالي_التكلفة']*100:.1f}%)")
        print(f"  ────────────────────────")
        print(f"  • المجموع: {costs['إجمالي_التكلفة']:.2f} دج")

def main():
    """الدالة الرئيسية للأمثلة"""
    
    print("🎯 مرحباً بك في الأمثلة التوضيحية!")
    print("سأعرض لك كيفية حساب أسعار المنتجات التعليمية المخصصة\n")
    
    # تشغيل جميع الأمثلة
    demonstrate_pricing_examples()
    analyze_profit_margins()
    quantity_discount_analysis()
    material_cost_breakdown()
    
    print(f"\n{'='*80}")
    print("✅ انتهت الأمثلة التوضيحية")
    print("💡 لتشغيل التطبيق التفاعلي، قم بتشغيل: python تطبيق_تسعير_المنتجات.py")
    print(f"{'='*80}")

if __name__ == "__main__":
    main()
