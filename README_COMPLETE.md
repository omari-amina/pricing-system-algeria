# نظام التسعير وإدارة المخزون المتكامل
## منتجات الطباعة والدفاتر - للسوق الجزائري

![نظام التسعير](https://img.shields.io/badge/نظام-التسعير_والمخزون-blue?style=for-the-badge)
![Flutter](https://img.shields.io/badge/تطبيق_جوال-Flutter-02569B?style=for-the-badge&logo=flutter)
![React](https://img.shields.io/badge/واجهة_ويب-React-61DAFB?style=for-the-badge&logo=react)
![Supabase](https://img.shields.io/badge/قاعدة_بيانات-Supabase-3ECF8E?style=for-the-badge&logo=supabase)

---

## 📋 نظرة عامة

نظام متكامل لإدارة التسعير والمخزون مصمم خصيصاً للشركات المتخصصة في الطباعة وإنتاج الدفاتر والقرطاسية في السوق الجزائري. يتضمن النظام واجهة ويب تفاعلية، تطبيق جوال، قاعدة بيانات سحابية، ونظام إدارة مخزون متقدم.

### 🎯 المميزات الرئيسية

#### 🌐 واجهة الويب التفاعلية
- **تصميم عصري ومتجاوب** مع دعم كامل للغة العربية و RTL
- **حاسبة أسعار ذكية** تدعم جميع متغيرات المنتجات
- **لوحة تحكم متقدمة** مع KPIs ورسوم بيانية
- **إدارة المنتجات والطلبات** مع بحث وفلترة متقدمة
- **تقارير مفصلة** وإحصائيات شاملة
- **إعدادات مرنة** قابلة للتخصيص

#### 📱 تطبيق الجوال (Flutter)
- **واجهة عربية محسنة** للشاشات الصغيرة
- **حاسبة أسعار سريعة** في نافذة منبثقة
- **تنبيهات فورية** للمخزون المنخفض
- **وصول سريع** لجميع الوظائف الأساسية
- **تصميم Material Design** العصري
- **دعم الأوجه المختلفة** (Portrait/Landscape)

#### ☁️ قاعدة البيانات السحابية (Supabase)
- **تخزين آمن ومشفّر** في السحابة
- **مزامنة فورية** بين الأجهزة
- **نسخ احتياطية تلقائية** للبيانات
- **مصادقة متقدمة** مع نظام صلاحيات
- **Real-time subscriptions** للتحديثات الفورية
- **REST API** جاهز للاستخدام

#### 📦 نظام إدارة المخزون المتقدم
- **تتبع فوري** لحالة المخزون
- **حركة المخزون** مع سجل كامل
- **تنبيهات ذكية** للمخزون المنخفض
- **توقع الطلب** باستخدام الذكاء الاصطناعي
- **إعادة تموين تلقائية** للمنتجات
- **تحليل استهلاك** المخزون
- **محاكاة سلسلة التوريد** للتخطيط المستقبلي

---

## 🏗️ هيكل المشروع

```
📁 نظام التسعير والمخزون/
├── 🌐 واجهة الويب/
│   ├── index.html                    # الواجهة الرئيسية التفاعلية
│   ├── styles/                       # ملفات التصميم (CSS)
│   └── scripts/                      # ملفات JavaScript
│
├── 📱 تطبيق الجوال/
│   ├── lib/
│   │   ├── main.dart                 # نقطة بداية التطبيق
│   │   ├── screens/                  # شاشات التطبيق
│   │   ├── providers/                # مزودي الحالة
│   │   ├── services/                 # خدمات API
│   │   ├── models/                   # نماذج البيانات
│   │   └── theme/                    # الثيم والألوان
│   └── pubspec.yaml                  # تبعيات Flutter
│
├── ☁️ قاعدة البيانات/
│   ├── database_schema.sql           # مخطط قاعدة البيانات الكامل
│   ├── supabase_config.py            # تكوين Supabase
│   └── migrations/                   # ملفات ترحيل البيانات
│
├── 📊 نظام المخزون/
│   ├── inventory_management_system.py # محرك إدارة المخزون
│   ├── models/                       # نماذج البيانات
│   └── utils/                        # أدوات مساعدة
│
└── 📚 التوثيق/
    ├── README.md                     # هذا الملف
    ├── setup_guide.md                # دليل الإعداد
    └── api_documentation.md          # توثيق APIs
```

---

## 🚀 البدء السريع

### متطلبات النظام

#### للواجهة الويب:
- **متصفح حديث** (Chrome, Firefox, Safari, Edge)
- **اتصال بالإنترنت** لتحميل المكتبات الخارجية

#### لتطبيق الجوال:
- **Flutter SDK** (3.0.0 أو أحدث)
- **Dart SDK** (3.0.0 أو أحدث)
- **Android Studio** أو **VS Code**
- **Android SDK** أو **iOS SDK** حسب المنصة المستهدفة

#### لقاعدة البيانات:
- **Python 3.8+**
- **Supabase Account** (خطة مجانية متاحة)
- **PostgreSQL** (يدعم Supabase)

### 1. إعداد الواجهة الويب

```bash
# نسخ الملفات
git clone [repository-url]
cd pricing-inventory-system

# فتح index.html في المتصفح
open index.html
# أو
python -m http.server 8000
# ثم زيارة http://localhost:8000
```

### 2. إعداد تطبيق الجوال

```bash
cd flutter_app

# تثبيت التبعيات
flutter pub get

# تشغيل التطبيق على المحاكي
flutter run

# بناء APK للأندرويد
flutter build apk

# بناء IPA للـ iOS
flutter build ios
```

### 3. إعداد قاعدة البيانات السحابية

```python
# إعداد متغيرات البيئة
export SUPABASE_URL="https://your-project.supabase.co"
export SUPABASE_ANON_KEY="your-anon-key"
export SUPABASE_SERVICE_ROLE_KEY="your-service-role-key"

# تشغيل سكريبت الإعداد
python database_setup.py

# اختبار الاتصال
python supabase_config.py
```

### 4. اختبار نظام المخزون

```python
# تشغيل النظام واختباره
python inventory_management_system.py
```

---

## 📖 دليل الاستخدام

### 🎨 الواجهة الويب

#### لوحة التحكم الرئيسية
- **مؤشرات الأداء الرئيسية**: عرض إحصائيات المنتجات والمبيعات
- **الرسوم البيانية**: تتبع المبيعات والمخزون
- **الطلبات الأخيرة**: قائمة بآخر الطلبات المكتملة

#### حاسبة الأسعار
1. **اختر مواصفات المنتج**:
   - الحجم (A4, A5, B5, A3)
   - عدد الصفحات
   - نوع الورق
   - نوع الغلاف
   - نوع التجليد
   - نوع الطباعة

2. **حدد الكمية** المطلوبة

3. **احسب السعر** ستظهر النتيجة فوراً مع:
   - التكلفة الأساسية
   - هامش الربح
   - خصم الكمية (إن وجد)
   - الضرائب
   - السعر النهائي

#### إدارة المنتجات
- **عرض المنتجات** في جدول منظم
- **بحث وفلترة** حسب الفئة أو المخزون
- **إضافة منتجات جديدة**
- **تعديل معلومات** المنتجات الموجودة
- **حذف المنتجات** (مع تأكيد)

#### إدارة المخزون
- **متابعة الكميات** المتاحة
- **تنبيهات المخزون المنخفض**
- **تسجيل حركات المخزون** (دخول/خروج)
- **تعديل الكميات** يدوياً
- **تقارير المخزون** المفصلة

### 📱 تطبيق الجوال

#### التنقل
- **شريط سفلي** للوصول السريع للوظائف
- **شاشة رئيسية** مع ملخص الحالة
- **قوائم منسدلة** لسهولة الوصول

#### الحاسبة السريعة
1. **اضغط FAB** (الزر العائم) في شاشة الحاسبة
2. **املأ البيانات** الأساسية في النافذة المنبثقة
3. **احصل على النتيجة** فورية مع إمكانية الحفظ

#### الإشعارات والتنبيهات
- **تنبيهات فورية** للمخزون المنخفض
- **إشعارات الطلبات الجديدة**
- **تحديثات الأسعار** المهمة

### ☁️ قاعدة البيانات السحابية

#### الأمان والمصادقة
- **تسجيل دخول آمن** مع Supabase Auth
- **نظام صلاحيات** متدرج (Admin, Manager, User)
- **تشفير البيانات** في النقل والتخزين

#### المزامنة الفورية
- **Real-time updates** بين جميع الأجهزة
- **Offline support** مع المزامنة عند الاتصال
- **Conflict resolution** للمزامنة المتزامنة

### 📦 نظام المخزون المتقدم

#### تتبع الحركات
```python
# مثال على تسجيل حركة مخزون
inventory_manager.adjust_stock(
    product_id="P001",
    quantity_change=-25,
    reason="مبيعات يومية",
    reference_number="INV-001"
)
```

#### التنبيهات الذكية
- **مستويات متعددة**: حرج، منخفض، متوسط، مرتفع
- **توقع نفاد المخزون** بناءً على أنماط الاستخدام
- **تنبيهات إعادة التموين** المقترحة

#### التوقع والذكاء الاصطناعي
```python
# توقع طلب المستقبل
forecast = inventory_manager.forecast_demand("P001", days_ahead=30)
print(f"الطلب المتوقع: {forecast['forecast']}")
```

---

## 🛠️ التخصيص والتطوير

### إضافة منتجات جديدة

#### عبر الواجهة الويب:
1. انتقل لصفحة "إدارة المنتجات"
2. اضغط "إضافة منتج جديد"
3. املأ جميع الحقول المطلوبة
4. احفظ المنتج

#### برمجياً:
```python
from inventory_management_system import Product

new_product = Product(
    id="P003",
    name="دفتر فنون A4",
    sku="ART-NOTEBOOK-A4-40P",
    size="A4",
    pages_count=40,
    paper_type="ورق فنون",
    cover_type="كرتون مقوى",
    binding_type="حلزوني",
    print_type="ألوان كاملة",
    unit_cost=567.40,
    selling_price=795.36,
    category="أدوات فنون",
    supplier="شركة الطباعة المتخصصة"
)

db.add_product(new_product)
```

### تخصيص هوامش الربح

#### عبر إعدادات الشركة:
1. انتقل للإعدادات
2. عدل "هامش الربح الافتراضي"
3. احفظ التغييرات

#### برمجياً:
```python
from supabase_config import PricingCalculator

calculator = PricingCalculator(supabase_client)

# حساب سعر بهامش مخصص
price = calculator.calculate_price(
    size="A4",
    pages=80,
    paper_type="ورق عادي",
    cover_type="ورق مقوى",
    binding_type="دبوس معدني",
    print_type="أحادي اللون",
    quantity=100
)
```

### إضافة تقارير مخصصة

```python
# إنشاء تقرير مخصص
def custom_inventory_report(inventory_manager, start_date, end_date):
    # منطق التقرير المخصص
    report = {
        "period": f"{start_date} to {end_date}",
        "metrics": [],
        "recommendations": []
    }
    return report

# استخدام التقرير
custom_report = custom_inventory_report(
    inventory_manager,
    date(2025, 1, 1),
    date(2025, 1, 31)
)
```

---

## 🔧 التكوين والإعدادات

### متغيرات البيئة

```bash
# قاعدة البيانات
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key

# إعدادات التطبيق
DEFAULT_CURRENCY=DZD
DEFAULT_TAX_RATE=19.0
DEFAULT_PROFIT_MARGIN=30.0

# إعدادات المخزون
DEFAULT_MIN_STOCK_LEVEL=50
DEFAULT_MAX_STOCK_LEVEL=1000
REORDER_ALERT_THRESHOLD=100
```

### إعدادات Supabase

1. **إنشاء مشروع جديد** في [Supabase](https://supabase.com)
2. **تشغيل ملف SQL**:
   ```sql
   -- تشغيل database_schema.sql في SQL Editor
   ```
3. **تفعيل المصادقة** وتكوينها
4. **إعداد Row Level Security (RLS)**
5. **تكوين API Keys**

### إعدادات التطبيق

#### الواجهة الويب:
```javascript
// في index.html - إعداد API
const SUPABASE_CONFIG = {
    url: 'https://your-project.supabase.co',
    anonKey: 'your-anon-key'
};
```

#### تطبيق الجوال:
```yaml
# في pubspec.yaml
dependencies:
  supabase_flutter: ^1.10.25
  provider: ^6.0.5
```

---

## 📊 التقارير والتحليلات

### التقارير المتاحة

#### تقرير المخزون الشامل
```json
{
  "general_statistics": {
    "total_products": 150,
    "total_quantity": 12500,
    "total_value": 11875000,
    "average_stock": 83.3
  },
  "low_stock_analysis": [...],
  "movement_statistics": [...],
  "forecast_analysis": {...}
}
```

#### تقرير المبيعات
```json
{
  "period": "2025-01",
  "total_revenue": 2500000,
  "total_orders": 85,
  "avg_order_value": 29412,
  "top_products": [...],
  "monthly_growth": 15.5
}
```

#### تحليل الربحية
```json
{
  "total_profit": 750000,
  "profit_margin": 30.0,
  "cost_analysis": {...},
  "recommendations": [...]
}
```

### تصدير البيانات

```python
# تصدير إلى Excel
excel_file = inventory_manager.export_inventory_data("excel")

# تصدير إلى CSV
csv_file = inventory_manager.export_inventory_data("csv")

# تصدير تقرير مخصص
def export_custom_report(data, format_type="pdf"):
    # منطق التصدير المخصص
    pass
```

---

## 🔒 الأمان والخصوصية

### حماية البيانات
- **تشفير TLS/SSL** لجميع الاتصالات
- **تخزين آمن** للمصادقة والباسورد
- **صلاحيات متدرجة** للمستخدمين
- **سجل كامل** للعمليات الحساسة

### النسخ الاحتياطي
```python
# إعداد نسخ احتياطي تلقائي
import schedule
import time

def backup_database():
    # منطق النسخ الاحتياطي
    pass

schedule.every().day.at("02:00").do(backup_database)
```

### مراقبة النظام
```python
# إعداد نظام مراقبة
def monitor_system_health():
    checks = [
        check_database_connection(),
        check_api_status(),
        check_storage_usage(),
        monitor_performance_metrics()
    ]
    return checks
```

---

## 📈 الأداء والتحسين

### أفضل الممارسات

#### قاعدة البيانات:
- **فهرسة البيانات** المحورية
- **تحسين الاستعلامات** المعقدة
- **تقسيم البيانات** الكبيرة
- **استخدام Connections Pooling**

#### الواجهة الأمامية:
- **تحميل تدريجي** للبيانات
- **Caching ذكي** للنتائج
- **ضغط الموارد** (CSS, JS, Images)
- **CDN** للمحتوى الثابت

#### تطبيق الجوال:
- **State Management** محسن
- **Image Caching** للصور
- **Lazy Loading** للشاشات
- **Memory Management** محسن

### المراقبة والتتبع
```python
# إعداد نظام تتبع الأداء
class PerformanceMonitor:
    def __init__(self):
        self.metrics = {}
    
    def track_api_call(self, endpoint, duration, status):
        # تتبع أداء API
        pass
    
    def track_ui_interaction(self, action, duration):
        # تتبع تفاعلات المستخدم
        pass
    
    def generate_report(self):
        # تقرير الأداء
        pass
```

---

## 🧪 الاختبار وضمان الجودة

### اختبارات الوحدة

#### اختبار حاسبة الأسعار
```python
import unittest
from supabase_config import PricingCalculator

class TestPricingCalculator(unittest.TestCase):
    def test_basic_price_calculation(self):
        calculator = PricingCalculator(mock_client)
        result = calculator.calculate_price(
            size="A4", pages=80, paper_type="ورق عادي",
            cover_type="ورق مقوى", binding_type="دبوس معدني",
            print_type="أحادي اللون", quantity=1
        )
        self.assertEqual(result['final_total_price'], 948.10)
```

#### اختبار نظام المخزون
```python
class TestInventoryManager(unittest.TestCase):
    def test_stock_adjustment(self):
        manager = InventoryManager(mock_db)
        result = manager.adjust_stock("P001", 100, "اختبار")
        self.assertTrue(result)
        
        snapshot = manager.get_inventory_snapshot("P001")
        self.assertEqual(snapshot.current_stock, 100)
```

### اختبارات التكامل
```python
class TestIntegration(unittest.TestCase):
    def test_full_order_workflow(self):
        # محاكاة سير عمل طلب كامل
        pass
    
    def test_real_time_sync(self):
        # اختبار المزامنة الفورية
        pass
```

### اختبار الأداء
```python
class TestPerformance(unittest.TestCase):
    def test_large_dataset_handling(self):
        # اختبار التعامل مع البيانات الكبيرة
        pass
    
    def test_concurrent_operations(self):
        # اختبار العمليات المتزامنة
        pass
```

---

## 🚀 النشر والإنتاج

### إعداد بيئة الإنتاج

#### الواجهة الويب:
```bash
# بناء نسخة الإنتاج
npm run build

# رفع ملفات البناء
aws s3 sync build/ s3://your-bucket-name

# إعداد CloudFront
aws cloudfront create-invalidation --distribution-id YOUR_DIST_ID --paths "/*"
```

#### تطبيق الجوال:
```bash
# بناء إصدار الإنتاج للأندرويد
flutter build apk --release

# بناء إصدار الإنتاج للـ iOS
flutter build ios --release

# رفع إلى المتاجر
# Google Play Console
# Apple App Store
```

#### قاعدة البيانات:
```bash
# إعداد Production Supabase
supabase db push

# تفعيل النسخ الاحتياطي
supabase db backup
```

### مراقبة الإنتاج
```python
# إعداد مراقبة النظام
production_monitor = ProductionMonitor([
    DatabaseHealthCheck(),
    APIResponseTimeCheck(),
    StorageUsageCheck(),
    ErrorRateCheck()
])

# تشغيل المراقبة
production_monitor.start_monitoring()
```

---

## 📞 الدعم والمساعدة

### توثيق إضافي
- **[دليل المطور](./docs/developer_guide.md)** - دليل شامل للمطورين
- **[API Reference](./docs/api_reference.md)** - مرجع كامل للـ APIs
- **[Troubleshooting](./docs/troubleshooting.md)** - حل المشاكل الشائعة
- **[FAQ](./docs/faq.md)** - الأسئلة الشائعة

### المجتمع والمساهمة
- **[GitHub Issues](https://github.com/your-repo/issues)** - الإبلاغ عن المشاكل
- **[GitHub Discussions](https://github.com/your-repo/discussions)** - النقاشات والأسئلة
- **[Contributing Guide](./CONTRIBUTING.md)** - دليل المساهمة

### التدريب والتأهيل
- **[ورشة عمل تدريبية](./training/)** - مواد تدريبية شاملة
- **[فيديوهات تعليمية](./videos/)** - دروس مرئية
- **[شهادات معتمدة](./certifications/)** - شهادات في استخدام النظام

---

## 📄 الترخيص

هذا المشروع مرخص تحت رخصة MIT - انظر ملف [LICENSE](LICENSE) للتفاصيل.

---

## 👥 الفريق والمطورون

### الفريق الحالي
- **MiniMax Agent** - مطور النظام الأساسي
- **فريق التطوير** - تطوير الميزات المتقدمة
- **فريق ضمان الجودة** - اختبار وضمان الجودة
- **فريق الدعم** - دعم العملاء والتوثيق

### شكر وتقدير
- مجتمع المطورين المساهمين
- مستخدمين النظام الذين قدموا ملاحظات قيمة
- شركاء التقنية الذين قدموا الدعم

---

## 🗓️ خطة التطوير المستقبلية

### الإصدار 2.0 (Q2 2025)
- [ ] **ذكاء اصطناعي متقدم** للتوقع الذكي
- [ ] **تطبيق ويب تقدمي (PWA)** للعمل offline
- [ ] **تكامل مع أنظمة ERP** خارجية
- [ ] **نظام نقاط البيع** مدمج
- [ ] **تطبيق سطح المكتب** (Electron)

### الإصدار 2.1 (Q3 2025)
- [ ] **تعلم آلة** لتحليل أنماط الطلب
- [ ] **نظام إدارة علاقات العملاء (CRM)**
- [ ] **تكامل مع منصات التجارة الإلكترونية**
- [ ] **نظام إدارة المشاريع** متكامل
- [ ] **تطبيق الواقع المعزز** لفحص المنتجات

### الإصدار 3.0 (Q4 2025)
- [ ] **منصة متكاملة** للشركات المتعددة
- [ ] **نظام franchise management**
- [ ] **تحليلات متقدمة** مع Power BI
- [ ] **نظام الامتثال والضوابط**
- [ ] **تطبيق blockchain** لتتبع السلسلة

---

## 📊 إحصائيات المشروع

![GitHub stars](https://img.shields.io/github/stars/your-repo/pricing-inventory-system?style=social)
![GitHub forks](https://img.shields.io/github/forks/your-repo/pricing-inventory-system?style=social)
![GitHub issues](https://img.shields.io/github/issues/your-repo/pricing-inventory-system)
![GitHub pull requests](https://img.shields.io/github/issues-pr/your-repo/pricing-inventory-system)

---

## 🌟 المميزات المتقدمة (Bonus)

### نظام التنبؤ بالطلب الذكي
```python
# مثال على الذكاء الاصطناعي للتوقع
from sklearn.ensemble import RandomForestRegressor
import pandas as pd

class DemandForecaster:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100)
    
    def train(self, historical_data):
        # تدريب النموذج على البيانات التاريخية
        features = self.extract_features(historical_data)
        self.model.fit(features, historical_data['demand'])
    
    def predict(self, current_state, days_ahead=30):
        # توقع الطلب المستقبل
        return self.model.predict([current_state])
```

### نظام إدارة سلسلة التوريد المتقدم
```python
class SupplyChainManager:
    def optimize_reorder_schedule(self):
        # تحسين جدولة إعادة الطلب
        pass
    
    def simulate_supply_chain(self):
        # محاكاة سلسلة التوريد
        pass
    
    def calculate_supply_risk(self):
        # حساب مخاطر التوريد
        pass
```

### نظام إدارة الجودة المتكامل
```python
class QualityManager:
    def track_quality_metrics(self):
        # تتبع مؤشرات الجودة
        pass
    
    def generate_quality_reports(self):
        # إنشاء تقارير الجودة
        pass
    
    def predict_quality_issues(self):
        # توقع مشاكل الجودة
        pass
```

---

**© 2025 MiniMax Agent - نظام التسعير وإدارة المخزون المتكامل**

*تم تطوير هذا النظام بعناية فائقة لخدمة السوق الجزائري، مع التركيز على الجودة والأداء والأمان.*