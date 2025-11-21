# دليل النشر على Vercel مجاناً - نظام تسعير المنتجات

## نظرة عامة
Vercel هي منصة استضافة مجانية ممتازة للمشاريع التفاعلية، تدعم React وJavaScript وتوفر SSL مجاني وCDN سريع.

## المتطلبات
- حساب GitHub مجاني
- حساب Vercel مجاني (يمكنك التسجيل بـ GitHub)
- المشروع الحالي (index.html وجميع الملفات)

## الخطوات التفصيلية

### الخطوة 1: تحضير المشروع

#### إنشاء مجلد المشروع
```bash
# إنشاء مجلد جديد للمشروع
mkdir pricing-system
cd pricing-system
```

#### نسخ الملفات
قم بنسخ جميع الملفات التالية إلى مجلد `pricing-system`:
- `index.html` (الملف الرئيسي)
- جميع ملفات CSS و JavaScript
- `database_schema.sql` (للمعلومات)
- `supabase_config.py` (للمعلومات)
- ملف `README.md` إذا كان موجود

#### إنشاء ملف package.json (اختياري لكن مُفضل)
```json
{
  "name": "pricing-system",
  "version": "1.0.0",
  "description": "نظام تسعير المنتجات للسوق الجزائري",
  "main": "index.html",
  "scripts": {
    "dev": "echo 'Static site - use live server or deploy to Vercel'"
  },
  "keywords": ["pricing", "products", "algeria", "arabic", "inventory"],
  "author": "MiniMax Agent",
  "license": "MIT"
}
```

### الخطوة 2: رفع المشروع إلى GitHub

#### إنشاء مستودع جديد
1. اذهب إلى [GitHub](https://github.com)
2. انقر على "+" في أعلى يمين الصفحة
3. اختر "New repository"
4. اسم المستودع: `pricing-system-algeria`
5. اختر "Public" (للاستفادة من المجاني)
6. لا تقم بإنشاء README الآن
7. انقر "Create repository"

#### رفع الملفات
```bash
# في مجلد المشروع، قم بتشغيل:
git init
git add .
git commit -m "Initial commit: نظام تسعير المنتجات للسوق الجزائري"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/pricing-system-algeria.git
git push -u origin main
```

استبدل `YOUR-USERNAME` باسم مستخدم GitHub الخاص بك.

### الخطوة 3: النشر على Vercel

#### ربط حساب Vercel بـ GitHub
1. اذهب إلى [Vercel](https://vercel.com)
2. انقر "Sign Up"
3. اختر "Continue with GitHub"
4. قم بتفويض Vercel للوصول إلى GitHub

#### إنشاء مشروع جديد
1. في لوحة تحكم Vercel، انقر "New Project"
2. اختر مستودع `pricing-system-algeria` من القائمة
3. انقر "Import"

#### إعدادات النشر
```
Project Name: pricing-system-algeria
Framework Preset: React (أو Generic إذا لم يكن محدد)
Build Command: (اتركه فارغاً للموقع الثابت)
Output Directory: (اتركه فارغاً للموقع الثابت)
Install Command: (اتركه فارغاً للموقع الثابت)
```

#### إعداد المتغيرات البيئية (اختياري)
إذا كنت تستخدم Supabase:
1. انتقل إلى تبويب "Environment Variables"
2. أضف:
   - `VITE_SUPABASE_URL`: URL مشروع Supabase
   - `VITE_SUPABASE_ANON_KEY`: مفتاح Supabase العام

#### النشر
1. انقر "Deploy"
2. انتظر ~2-3 دقائق
3. ستحصل على رابط مثل: `https://pricing-system-algeria.vercel.app`

## التحديثات التلقائية

### النشر من GitHub
```bash
# بعد تعديل الملفات:
git add .
git commit -m "تحديث المشروع"
git push
# Vercel سيقوم بالنشر التلقائي خلال دقائق
```

### النشر اليدوي السريع
1. اذهب إلى مشروعك في Vercel Dashboard
2. انقر "Deployments"
3. اختر أحدث نشر
4. انقر "Redeploy"

## الميزات المتقدمة

### النطاق المخصص (اختياري)
1. اذهب إلى إعدادات المشروع
2. انقر "Domains"
3. أضف نطاقك المخصص
4. اتبع تعليمات DNS

### فحص الأداء
- اذهب إلى "Analytics" في لوحة التحكم
- راقب سرعة الموقع وزيارات المستخدمين

## حل المشاكل الشائعة

### خطأ Build Failed
```bash
# تأكد من وجود ملف package.json صحيح
# أو احذف Build Command من إعدادات Vercel
```

### أخطاء Supabase
```javascript
// تأكد من إعداد المتغيرات البيئية بشكل صحيح
const supabaseUrl = import.meta.env.VITE_SUPABASE_URL;
const supabaseKey = import.meta.env.VITE_SUPABASE_ANON_KEY;
```

### ملفات مفقودة
تأكد من أن `index.html` في الجذر الرئيسي للمستودع

## الخطة المقترحة للاستخدام

### المرحلة الأولى: النشر الأساسي
1. نشر index.html الحالي كما هو
2. اختبار الوظائف الأساسية
3. الحصول على رابط للاستخدام

### المرحلة الثانية: التحسينات
1. إضافة Supabase الحقيقي
2. تخصيص النطاق
3. إضافة Analytics

### المرحلة الثالثة: التوسع
1. نشر على نطاق مخصص
2. إضافة المزيد من الوظائف
3. مراقبة الأداء

## التكاليف
- **المجاني تماماً**: 100GB bandwidth شهرياً
- **الحدود**: 1 domain مخصص
- **السرعة**: CDN عالمي سريع
- **الأمان**: SSL مجاني

## الدعم والمساعدة
- [وثائق Vercel الرسمية](https://vercel.com/docs)
- [مجتمع Vercel](https://github.com/vercel/vercel/discussions)

## ملاحظات مهمة
1. **البيانات**: البيانات ستكون عامة (مفتوحة المصدر)
2. **الأمان**: استخدم Supabase للأمان في البيانات الحساسة
3. **النسخ الاحتياطي**: احتفظ بنسخة احتياطية من الكود
4. **المتابعة**: راقب Analytics لفهم استخدام الموقع

---

**مؤلف**: MiniMax Agent  
**تاريخ الإنشاء**: 2025-11-22  
**آخر تحديث**: 2025-11-22