-- قاعدة بيانات نظام التسعير وإدارة المخزون
-- نظام قواعد بيانات Supabase PostgreSQL
-- تاريخ الإنشاء: 2025-01-22

-- إنشاء extension للUUID إذا لم يكن موجوداً
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- جدول الشركات/المستخدمين
CREATE TABLE companies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    address TEXT,
    logo_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT true
);

-- جدول المستخدمين
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    role VARCHAR(50) DEFAULT 'user' CHECK (role IN ('admin', 'manager', 'user')),
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    avatar_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP WITH TIME ZONE,
    is_active BOOLEAN DEFAULT true
);

-- جدول فئات المنتجات
CREATE TABLE product_categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول المواد الأولية
CREATE TABLE materials (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    type VARCHAR(100) NOT NULL, -- ورق، غلاف، حبر، إضافات
    unit VARCHAR(20) NOT NULL, -- kg, m, piece, etc.
    cost_per_unit DECIMAL(10,2) NOT NULL,
    supplier VARCHAR(255),
    description TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول المنتجات
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    category_id UUID REFERENCES product_categories(id),
    size VARCHAR(10) NOT NULL, -- A4, A5, B5, A3
    pages_count INTEGER NOT NULL,
    paper_material_id UUID REFERENCES materials(id),
    cover_material_id UUID REFERENCES materials(id),
    binding_type VARCHAR(50) NOT NULL,
    print_type VARCHAR(50) NOT NULL,
    weight_grams INTEGER, -- وزن المنتج
    dimensions_length DECIMAL(8,2),
    dimensions_width DECIMAL(8,2),
    color VARCHAR(50),
    description TEXT,
    base_cost DECIMAL(10,2), -- التكلفة الأساسية
    selling_price DECIMAL(10,2), -- السعر الأساسي
    min_stock_level INTEGER DEFAULT 50,
    max_stock_level INTEGER DEFAULT 1000,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول المخزون
CREATE TABLE inventory (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    current_stock INTEGER NOT NULL DEFAULT 0,
    reserved_stock INTEGER DEFAULT 0, -- المبلغ للحجوزات
    available_stock INTEGER GENERATED ALWAYS AS (current_stock - reserved_stock) STORED,
    location VARCHAR(100), -- موقع المخزون
    last_restock_date TIMESTAMP WITH TIME ZONE,
    last_count_date TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(product_id, location)
);

-- جدول العملاء
CREATE TABLE customers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    customer_type VARCHAR(20) DEFAULT 'individual' CHECK (customer_type IN ('individual', 'company', 'school', 'organization')),
    email VARCHAR(255),
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    postal_code VARCHAR(10),
    tax_number VARCHAR(50), -- الرقم الضريبي للشركات
    contact_person VARCHAR(255), -- الشخص المسؤول
    notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT true
);

-- جدول الأسعار المخصصة
CREATE TABLE custom_prices (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    customer_id UUID REFERENCES customers(id) ON DELETE CASCADE,
    price DECIMAL(10,2) NOT NULL,
    valid_from DATE NOT NULL,
    valid_until DATE,
    minimum_quantity INTEGER DEFAULT 1,
    discount_percentage DECIMAL(5,2) DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(product_id, customer_id, valid_from)
);

-- جدول الطلبات
CREATE TABLE orders (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    customer_id UUID REFERENCES customers(id),
    order_number VARCHAR(50) UNIQUE NOT NULL,
    order_date DATE NOT NULL,
    delivery_date DATE,
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'confirmed', 'in_progress', 'completed', 'cancelled', 'delivered')),
    total_amount DECIMAL(12,2) NOT NULL DEFAULT 0,
    discount_amount DECIMAL(10,2) DEFAULT 0,
    tax_amount DECIMAL(10,2) DEFAULT 0,
    final_amount DECIMAL(12,2) GENERATED ALWAYS AS (total_amount - discount_amount + tax_amount) STORED,
    notes TEXT,
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول تفاصيل الطلبات (منتجات الطلب)
CREATE TABLE order_items (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    order_id UUID REFERENCES orders(id) ON DELETE CASCADE,
    product_id UUID REFERENCES products(id),
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    total_price DECIMAL(10,2) GENERATED ALWAYS AS (quantity * unit_price) STORED,
    specifications JSONB, -- مواصفات مخصصة للمنتج
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول خصومات الكمية
CREATE TABLE quantity_discounts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    min_quantity INTEGER NOT NULL,
    max_quantity INTEGER, -- NULL يعني لا يوجد حد أعلى
    discount_percentage DECIMAL(5,2) NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(product_id, min_quantity)
);

-- جدول هوامش الربح
CREATE TABLE profit_margins (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    product_category_id UUID REFERENCES product_categories(id),
    product_id UUID REFERENCES products(id),
    margin_percentage DECIMAL(5,2) NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CHECK (
        (product_category_id IS NOT NULL AND product_id IS NULL) OR
        (product_category_id IS NULL AND product_id IS NOT NULL)
    )
);

-- جدول حركات المخزون
CREATE TABLE inventory_movements (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    product_id UUID REFERENCES products(id),
    order_id UUID REFERENCES orders(id),
    movement_type VARCHAR(20) NOT NULL CHECK (movement_type IN ('in', 'out', 'adjustment', 'transfer', 'count')),
    quantity INTEGER NOT NULL,
    quantity_before INTEGER NOT NULL,
    quantity_after INTEGER NOT NULL,
    reason VARCHAR(255),
    reference_number VARCHAR(100), -- رقم المرجع (طلب، فاتورة، إلخ)
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول النماذج المحفوظة
CREATE TABLE saved_templates (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    user_id UUID REFERENCES users(id),
    name VARCHAR(255) NOT NULL,
    specifications JSONB NOT NULL, -- المواصفات المحفوظة
    is_favorite BOOLEAN DEFAULT false,
    usage_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول إعدادات الشركة
CREATE TABLE company_settings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE UNIQUE,
    currency VARCHAR(3) DEFAULT 'DZD', -- العملة (دينار جزائري)
    default_profit_margin DECIMAL(5,2) DEFAULT 30.00,
    default_tax_rate DECIMAL(5,2) DEFAULT 19.00,
    default_quantity_discount DECIMAL(5,2) DEFAULT 10.00,
    invoice_prefix VARCHAR(10) DEFAULT 'INV',
    order_number_format VARCHAR(50) DEFAULT 'YYYY-####',
    business_hours JSONB, -- ساعات العمل
    contact_info JSONB, -- معلومات التواصل
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول التصنيفات والفلاتر
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    parent_id UUID REFERENCES categories(id),
    type VARCHAR(50) NOT NULL, -- size, paper_type, cover_type, binding_type
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- جدول التقارير المحفوظة
CREATE TABLE saved_reports (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    user_id UUID REFERENCES users(id),
    name VARCHAR(255) NOT NULL,
    report_type VARCHAR(50) NOT NULL, -- sales, inventory, profit, etc.
    filters JSONB, -- فلاتر التقرير
    is_scheduled BOOLEAN DEFAULT false,
    schedule_frequency VARCHAR(20), -- daily, weekly, monthly
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- إضافة البيانات الأولية

-- إدراج فئات المنتجات الأساسية
INSERT INTO product_categories (name, description) VALUES
('دفاتر الطلاب', 'دفاتر مخصصة للطلاب والطلبة'),
('مذكرات وملاحظات', 'دفاتر للملاحظات الشخصية'),
('دفاتر الكتابة اليدوية', 'دفاتر مخصصة للكتابة الجميلة'),
('أدوات فنون', 'دفاتر وأنشطة فنية');

-- إدراج المواد الأولية
INSERT INTO materials (name, type, unit, cost_per_unit, supplier) VALUES
('ورق A4 عادي', 'ورق', 'kg', 2.50, 'شركة الورق الوطنية'),
('ورق A4 نظيف', 'ورق', 'kg', 3.20, 'شركة الورق الوطنية'),
('ورق A4 فنون', 'ورق', 'kg', 4.50, 'شركة الورق المتخصصة'),
('غلاف ورقي مقوى', 'غلاف', 'piece', 15.00, 'مصنع التغليف'),
('غلاف كرتوني مقوى', 'غلاف', 'piece', 25.00, 'مصنع التغليف'),
('غلاف جلدي فاخر', 'غلاف', 'piece', 45.00, 'مصنع التغليف المتقدم'),
('دبوس معدني', 'إضافات', 'piece', 5.00, 'معدات التجليد'),
('حلزوني بلاستيكي', 'إضافات', 'piece', 15.00, 'معدات التجليد'),
('تجليد قماشي', 'إضافات', 'piece', 30.00, 'معدات التجليد المتقدم'),
('حبر أحادي اللون', 'حبر', 'ml', 1.20, 'شركة الطباعة'),
('حبر ملون جزئي', 'حبر', 'ml', 2.80, 'شركة الطباعة'),
('حبر ملون كامل', 'حبر', 'ml', 4.20, 'شركة الطباعة');

-- إدراج فئات التصنيف
INSERT INTO categories (name, slug, type) VALUES
('A4', 'a4', 'size'),
('A5', 'a5', 'size'),
('B5', 'b5', 'size'),
('A3', 'a3', 'size'),
('ورق عادي', 'regular_paper', 'paper_type'),
('ورق نظيف', 'clean_paper', 'paper_type'),
('ورق فنون', 'art_paper', 'paper_type'),
('ورق مرن', 'flexible_paper', 'paper_type'),
('ورق مقوى', 'paper_cover', 'cover_type'),
('كرتون مقوى', 'cardboard_cover', 'cover_type'),
('جلد فاخر', 'leather_cover', 'cover_type'),
('بلاستيك مقاوم', 'plastic_cover', 'cover_type'),
('دبوس معدني', 'metal_staple', 'binding_type'),
('حلزوني', 'spiral', 'binding_type'),
('تجليد قماشي', 'cloth_binding', 'binding_type'),
('غرزة', 'stitch', 'binding_type'),
('أحادي اللون', 'monochrome', 'print_type'),
('ألوان جزئية', 'partial_color', 'print_type'),
('ألوان كاملة', 'full_color', 'print_type');

-- إدراج المنتجات النموذجية
INSERT INTO products (name, category_id, size, pages_count, paper_material_id, cover_material_id, binding_type, print_type, base_cost, selling_price) VALUES
(
    'دفتر طالب A4', 
    (SELECT id FROM product_categories WHERE name = 'دفاتر الطلاب' LIMIT 1),
    'A4', 
    80,
    (SELECT id FROM materials WHERE name = 'ورق A4 عادي' LIMIT 1),
    (SELECT id FROM materials WHERE name = 'غلاف ورقي مقوى' LIMIT 1),
    'دبوس معدني',
    'أحادي اللون',
    663.60,
    948.10
),
(
    'دفتر ملاحظات B5', 
    (SELECT id FROM product_categories WHERE name = 'مذكرات وملاحظات' LIMIT 1),
    'B5', 
    100,
    (SELECT id FROM materials WHERE name = 'ورق A4 نظيف' LIMIT 1),
    (SELECT id FROM materials WHERE name = 'غلاف كرتوني مقوى' LIMIT 1),
    'حلزوني',
    'ألوان جزئية',
    890.50,
    1200.75
),
(
    'كتابة يدوية A4', 
    (SELECT id FROM product_categories WHERE name = 'دفاتر الكتابة اليدوية' LIMIT 1),
    'A4', 
    60,
    (SELECT id FROM materials WHERE name = 'ورق A4 فنون' LIMIT 1),
    (SELECT id FROM materials WHERE name = 'غلاف جلدي فاخر' LIMIT 1),
    'تجليد قماشي',
    'ألوان كاملة',
    1125.80,
    1542.03
),
(
    'مذكرة دراسية A5', 
    (SELECT id FROM product_categories WHERE name = 'دفاتر الطلاب' LIMIT 1),
    'A5', 
    120,
    (SELECT id FROM materials WHERE name = 'ورق A4 عادي' LIMIT 1),
    (SELECT id FROM materials WHERE name = 'غلاف ورقي مقوى' LIMIT 1),
    'دبوس معدني',
    'أحادي اللون',
    745.20,
    1008.02
),
(
    'دفتر فنون A4', 
    (SELECT id FROM product_categories WHERE name = 'أدوات فنون' LIMIT 1),
    'A4', 
    40,
    (SELECT id FROM materials WHERE name = 'ورق A4 فنون' LIMIT 1),
    (SELECT id FROM materials WHERE name = 'غلاف كرتوني مقوى' LIMIT 1),
    'حلزوني',
    'ألوان جزئية',
    567.40,
    795.36
);

-- إدراج البيانات في المخزون
INSERT INTO inventory (product_id, current_stock, location) 
SELECT id, 150, 'المستودع الرئيسي' FROM products WHERE name = 'دفتر طالب A4'
UNION ALL
SELECT id, 85, 'المستودع الرئيسي' FROM products WHERE name = 'دفتر ملاحظات B5'
UNION ALL
SELECT id, 45, 'المستودع الرئيسي' FROM products WHERE name = 'كتابة يدوية A4'
UNION ALL
SELECT id, 200, 'المستودع الرئيسي' FROM products WHERE name = 'مذكرة دراسية A5'
UNION ALL
SELECT id, 75, 'المستودع الرئيسي' FROM products WHERE name = 'دفتر فنون A4';

-- إدراج هوامش الربح الافتراضية
INSERT INTO profit_margins (product_category_id, margin_percentage) VALUES
((SELECT id FROM product_categories WHERE name = 'دفاتر الطلاب' LIMIT 1), 30.00),
((SELECT id FROM product_categories WHERE name = 'مذكرات وملاحظات' LIMIT 1), 35.00),
((SELECT id FROM product_categories WHERE name = 'دفاتر الكتابة اليدوية' LIMIT 1), 40.00),
((SELECT id FROM product_categories WHERE name = 'أدوات فنون' LIMIT 1), 25.00);

-- إدراج خصومات الكمية
INSERT INTO quantity_discounts (product_id, min_quantity, max_quantity, discount_percentage) 
SELECT id, 10, 50, 5.00 FROM products
UNION ALL
SELECT id, 51, 100, 10.00 FROM products
UNION ALL
SELECT id, 101, 500, 15.00 FROM products
UNION ALL
SELECT id, 501, NULL, 20.00 FROM products;

-- إنشاء فهارس لتحسين الأداء
CREATE INDEX idx_products_category ON products(category_id);
CREATE INDEX idx_products_size ON products(size);
CREATE INDEX idx_products_active ON products(is_active);
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_inventory_product ON inventory(product_id);
CREATE INDEX idx_inventory_stock_level ON inventory(current_stock);
CREATE INDEX idx_movements_product ON inventory_movements(product_id);
CREATE INDEX idx_movements_date ON inventory_movements(created_at);

-- إنشاء functions وtriggers للتحديث التلقائي

-- دالة تحديث updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- إنشاء triggers للتحديث التلقائي
CREATE TRIGGER update_companies_updated_at BEFORE UPDATE ON companies FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_products_updated_at BEFORE UPDATE ON products FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_inventory_updated_at BEFORE UPDATE ON inventory FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_customers_updated_at BEFORE UPDATE ON customers FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_orders_updated_at BEFORE UPDATE ON orders FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- دالة لحساب تكلفة المنتج تلقائياً
CREATE OR REPLACE FUNCTION calculate_product_cost(product_uuid UUID)
RETURNS DECIMAL AS $$
DECLARE
    total_cost DECIMAL(10,2) := 0;
    paper_cost DECIMAL(10,2);
    cover_cost DECIMAL(10,2);
BEGIN
    -- حساب تكلفة الورق
    SELECT cost_per_unit * (p.pages_count * 0.05) INTO paper_cost -- 0.05 kg per page estimate
    FROM materials m
    JOIN products p ON p.paper_material_id = m.id
    WHERE p.id = product_uuid;
    
    -- حساب تكلفة الغلاف
    SELECT cost_per_unit INTO cover_cost
    FROM materials m
    JOIN products p ON p.cover_material_id = m.id
    WHERE p.id = product_uuid;
    
    -- إضافة تكاليف إضافية (دبوس معدني وحبر)
    total_cost := COALESCE(paper_cost, 0) + COALESCE(cover_cost, 0) + 25.00; -- 25.00 للتكاليف الإضافية
    
    RETURN total_cost;
END;
$$ LANGUAGE plpgsql;

-- دالة لتحديث مخزون المنتج
CREATE OR REPLACE FUNCTION update_inventory_stock()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        IF NEW.movement_type = 'in' THEN
            UPDATE inventory 
            SET current_stock = current_stock + NEW.quantity,
                last_count_date = CURRENT_TIMESTAMP
            WHERE product_id = NEW.product_id;
        ELSIF NEW.movement_type = 'out' THEN
            UPDATE inventory 
            SET current_stock = current_stock - NEW.quantity,
                last_count_date = CURRENT_TIMESTAMP
            WHERE product_id = NEW.product_id;
        END IF;
        RETURN NEW;
    END IF;
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

-- إنشاء trigger لحركة المخزون
CREATE TRIGGER trigger_update_inventory_stock
    AFTER INSERT ON inventory_movements
    FOR EACH ROW
    EXECUTE FUNCTION update_inventory_stock();

-- إنشاء view للتقارير
CREATE VIEW inventory_status AS
SELECT 
    p.name as product_name,
    p.size,
    p.pages_count,
    i.current_stock,
    i.available_stock,
    i.reserved_stock,
    CASE 
        WHEN i.current_stock > 100 THEN 'مرتفع'
        WHEN i.current_stock > 50 THEN 'متوسط'
        ELSE 'منخفض'
    END as stock_level,
    p.selling_price,
    (i.current_stock * p.selling_price) as total_value
FROM products p
JOIN inventory i ON p.id = i.product_id
WHERE p.is_active = true;

-- إنشاء view لتقرير المبيعات
CREATE VIEW sales_report AS
SELECT 
    DATE_TRUNC('month', o.order_date) as month,
    COUNT(*) as total_orders,
    SUM(o.final_amount) as total_revenue,
    AVG(o.final_amount) as avg_order_value,
    COUNT(DISTINCT o.customer_id) as unique_customers
FROM orders o
WHERE o.status = 'completed'
GROUP BY DATE_TRUNC('month', o.order_date)
ORDER BY month DESC;

-- إعدادات الأمان (RLS)
ALTER TABLE companies ENABLE ROW LEVEL SECURITY;
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE customers ENABLE ROW LEVEL SECURITY;
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;
ALTER TABLE inventory ENABLE ROW LEVEL SECURITY;

-- سياسات الأمان (سياسة أساسية - يمكن تخصيصها حسب الحاجة)
CREATE POLICY "Users can view their company data" ON companies
    FOR ALL USING (auth.jwt() ->> 'company_id' = id::text);

CREATE POLICY "Users can view their data" ON users
    FOR ALL USING (auth.jwt() ->> 'company_id' = company_id::text);

-- Comments for documentation
COMMENT ON TABLE companies IS 'جدول الشركات والمؤسسات';
COMMENT ON TABLE users IS 'جدول المستخدمين والموظفين';
COMMENT ON TABLE products IS 'جدول المنتجات (دفاتر وقرطاسية)';
COMMENT ON TABLE inventory IS 'جدول المخزون والحركة';
COMMENT ON TABLE customers IS 'جدول العملاء (أفراد وشركات)';
COMMENT ON TABLE orders IS 'جدول الطلبات والفواتير';
COMMENT ON TABLE order_items IS 'جدول تفاصيل الطلبات';
COMMENT ON TABLE inventory_movements IS 'سجل حركات المخزون';

-- Export schema information
SELECT 
    schemaname,
    tablename,
    tableowner,
    hasindexes,
    hasrules,
    hastriggers
FROM pg_tables 
WHERE schemaname = 'public'
ORDER BY tablename;