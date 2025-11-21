# 🚀 دليل النشر السريع على Vercel

## الخطوات السريعة (10 دقائق)

### 1. تحضير الملفات
```bash
# إنشاء مجلد جديد
mkdir pricing-system
cd pricing-system

# نسخ الملفات التالية:
# - index.html (الملف الرئيسي)
# - package.json
# - vercel.json
```

### 2. إنشاء مستودع GitHub
1. اذهب إلى [GitHub.com](https://github.com) → "New repository"
2. الاسم: `pricing-system-algeria`
3. اختر "Public" → "Create repository"

### 3. رفع الملفات
```bash
git init
git add .
git commit -m "Initial commit: نظام تسعير المنتجات للسوق الجزائري"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/pricing-system-algeria.git
git push -u origin main
```

### 4. النشر على Vercel
1. اذهب إلى [Vercel.com](https://vercel.com) → "Sign Up with GitHub"
2. "New Project" → اختر مستودعك
3. "Deploy" → انتظر 2-3 دقائق
4. ✅ ستحصل على رابط مثل: `https://pricing-system-algeria.vercel.app`

## 🔧 إعداد Supabase (اختياري)

### إنشاء مشروع Supabase
1. اذهب إلى [Supabase.com](https://supabase.com)
2. "New Project" → اختر اسم: `pricing-system-db`
3. أنشئ قاعدة البيانات من `database_schema.sql`

### إضافة المتغيرات البيئية في Vercel
```
VITE_SUPABASE_URL: https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY: your-anon-key-here
```

## 📊 المتابعة والتحديثات

### التحديث التلقائي
```bash
# بعد تعديل أي ملف:
git add .
git commit -m "تحديث المحتوى"
git push
# Vercel ينشر تلقائياً خلال دقائق
```

### الرابط النهائي
سيكون على شكل: `https://pricing-system-algeria.vercel.app`

## ⚡ نصائح مهمة

### المجاني تماماً
- ✅ 100GB bandwidth شهرياً
- ✅ SSL مجاني
- ✅ CDN سريع
- ✅ نطاق عالمي

### البدء السريع
1. انشر `index.html` فقط أولاً
2. اختبر الوظائف الأساسية
3. أضف Supabase لاحقاً

### الدعم
- [وثائق Vercel](https://vercel.com/docs)
- [المشاكل الشائعة](VERCEL_DEPLOYMENT_GUIDE.md)

---

**🎯 النتيجة**: موقع يعمل مجاناً على الإنترنت خلال 10 دقائق!