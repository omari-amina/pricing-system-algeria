/*
تطبيق الجوال - نظام التسعير وإدارة المخزون
تطوير بـ Flutter للسوق الجزائري
تاريخ الإنشاء: 2025-01-22
*/

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';
import 'package:supabase_flutter/supabase_flutter.dart';

// صفحات التطبيق
import 'screens/dashboard_screen.dart';
import 'screens/pricing_calculator_screen.dart';
import 'screens/products_screen.dart';
import 'screens/orders_screen.dart';
import 'screens/inventory_screen.dart';
import 'screens/reports_screen.dart';
import 'screens/settings_screen.dart';

// مزود البيانات والمزود الحالة
import 'providers/app_provider.dart';
import 'providers/pricing_provider.dart';
import 'providers/inventory_provider.dart';
import 'providers/auth_provider.dart';

// خدمات API
import 'services/supabase_service.dart';
import 'services/api_service.dart';

// نماذج البيانات
import 'models/models.dart';

// الثيم والألوان
import 'theme/app_theme.dart';
import 'utils/constants.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  
  // تهيئة Supabase
  await Supabase.initialize(
    url: 'https://your-project.supabase.co',
    anonKey: 'your-anon-key',
  );
  
  // تعيين اتجاه التطبيق للعربية
  SystemChrome.setPreferredOrientations([
    DeviceOrientation.portraitUp,
    DeviceOrientation.portraitDown,
  ]);
  
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => AuthProvider()),
        ChangeNotifierProvider(create: (_) => AppProvider()),
        ChangeNotifierProvider(create: (_) => PricingProvider()),
        ChangeNotifierProvider(create: (_) => InventoryProvider()),
      ],
      child: Consumer<AppProvider>(
        builder: (context, appProvider, child) {
          return MaterialApp(
            title: 'نظام التسعير وإدارة المخزون',
            debugShowCheckedModeBanner: false,
            
            // الثيم الأساسي
            theme: appTheme,
            
            // دعم اللغة العربية واتجاه RTL
            locale: const Locale('ar', 'DZ'),
            supportedLocales: const [
              Locale('ar', 'DZ'), // العربية (الجزائر)
              Locale('ar', 'SA'), // العربية (السعودية)
              Locale('ar', 'AE'), // العربية (الإمارات)
            ],
            localizationsDelegates: const [
              // TODO: إضافة مفوضات الترجمة
            ],
            
            // الصفحة الرئيسية
            home: const MainShell(),
            
            // المسارات (إذا كان هناك نظام تنقل متقدم)
            routes: {
              '/dashboard': (context) => const DashboardScreen(),
              '/pricing': (context) => const PricingCalculatorScreen(),
              '/products': (context) => const ProductsScreen(),
              '/orders': (context) => const OrdersScreen(),
              '/inventory': (context) => const InventoryScreen(),
              '/reports': (context) => const ReportsScreen(),
              '/settings': (context) => const SettingsScreen(),
            },
          );
        },
      ),
    );
  }
}

class MainShell extends StatefulWidget {
  const MainShell({super.key});

  @override
  State<MainShell> createState() => _MainShellState();
}

class _MainShellState extends State<MainShell> {
  int _currentIndex = 0;
  
  // الصفحات المتاحة
  late final List<Widget> _screens;
  
  @override
  void initState() {
    super.initState();
    _screens = [
      const DashboardScreen(),
      const PricingCalculatorScreen(),
      const ProductsScreen(),
      const OrdersScreen(),
      const InventoryScreen(),
      const ReportsScreen(),
    ];
  }
  
  @override
  Widget build(BuildContext context) {
    final appProvider = Provider.of<AppProvider>(context);
    
    return Scaffold(
      appBar: AppBar(
        title: Text(_getScreenTitle(_currentIndex)),
        centerTitle: true,
        backgroundColor: AppColors.primary,
        foregroundColor: Colors.white,
        elevation: 0,
        actions: [
          // إشعارات التنبيه
          IconButton(
            icon: const Icon(Icons.notifications_outlined),
            onPressed: () => _showNotifications(context),
          ),
          
          // زر الإعدادات
          IconButton(
            icon: const Icon(Icons.settings_outlined),
            onPressed: () => Navigator.pushNamed(context, '/settings'),
          ),
        ],
      ),
      
      // المحتوى الرئيسي
      body: IndexedStack(
        index: _currentIndex,
        children: _screens,
      ),
      
      // شريط التنقل السفلي
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: _currentIndex,
        onTap: (index) {
          setState(() {
            _currentIndex = index;
          });
          
          // تحديث عنوان الصفحة
          appProvider.setCurrentScreen(_getScreenTitle(index));
        },
        type: BottomNavigationBarType.fixed,
        backgroundColor: Colors.white,
        selectedItemColor: AppColors.primary,
        unselectedItemColor: Colors.grey[600]!,
        selectedLabelStyle: const TextStyle(
          fontWeight: FontWeight.w600,
          fontSize: 12,
        ),
        unselectedLabelStyle: const TextStyle(
          fontSize: 12,
        ),
        items: const [
          BottomNavigationBarItem(
            icon: Icon(Icons.dashboard_outlined),
            activeIcon: Icon(Icons.dashboard),
            label: 'لوحة التحكم',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.calculate_outlined),
            activeIcon: Icon(Icons.calculate),
            label: 'حاسبة الأسعار',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.inventory_2_outlined),
            activeIcon: Icon(Icons.inventory_2),
            label: 'المنتجات',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.shopping_cart_outlined),
            activeIcon: Icon(Icons.shopping_cart),
            label: 'الطلبات',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.warehouse_outlined),
            activeIcon: Icon(Icons.warehouse),
            label: 'المخزون',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.analytics_outlined),
            activeIcon: Icon(Icons.analytics),
            label: 'التقارير',
          ),
        ],
      ),
      
      // زر إجراء عائم (FAB) للحاسبة السريعة
      floatingActionButton: _currentIndex == 1 ? 
        FloatingActionButton(
          onPressed: () => _showQuickCalculator(context),
          backgroundColor: AppColors.primary,
          child: const Icon(Icons.add, color: Colors.white),
        ) : null,
    );
  }
  
  String _getScreenTitle(int index) {
    switch (index) {
      case 0:
        return 'لوحة التحكم';
      case 1:
        return 'حاسبة الأسعار';
      case 2:
        return 'إدارة المنتجات';
      case 3:
        return 'الطلبات';
      case 4:
        return 'إدارة المخزون';
      case 5:
        return 'التقارير';
      default:
        return 'نظام التسعير';
    }
  }
  
  void _showQuickCalculator(BuildContext context) {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => const QuickCalculatorBottomSheet(),
    );
  }
  
  void _showNotifications(BuildContext context) {
    // عرض الإشعارات والتنبيهات
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(
        content: Text('لا توجد إشعارات جديدة'),
        duration: Duration(seconds: 2),
      ),
    );
  }
}

// صفحت الحاسبة السريعة في الأسفل
class QuickCalculatorBottomSheet extends StatefulWidget {
  const QuickCalculatorBottomSheet({super.key});

  @override
  State<QuickCalculatorBottomSheet> createState() => _QuickCalculatorBottomSheetState();
}

class _QuickCalculatorBottomSheetState extends State<QuickCalculatorBottomSheet> {
  final _formKey = GlobalKey<FormState>();
  final _pagesController = TextEditingController();
  final _quantityController = TextEditingController();
  
  String _selectedSize = 'A4';
  String _selectedPaperType = 'ورق عادي';
  String _selectedCoverType = 'ورق مقوى';
  String _selectedBindingType = 'دبوس معدني';
  String _selectedPrintType = 'أحادي اللون';
  
  double _calculatedPrice = 0.0;
  bool _isCalculating = false;
  
  // خيارات القوائم المنسدلة
  final List<String> _sizeOptions = ['A4', 'A5', 'B5', 'A3'];
  final List<String> _paperTypeOptions = ['ورق عادي', 'ورق نظيف', 'ورق فنون', 'ورق مرن'];
  final List<String> _coverTypeOptions = ['ورق مقوى', 'كرتون مقوى', 'جلد فاخر', 'بلاستيك مقاوم'];
  final List<String> _bindingTypeOptions = ['دبوس معدني', 'حلزوني', 'تجليد قماشي', 'غرزة'];
  final List<String> _printTypeOptions = ['أحادي اللون', 'ألوان جزئية', 'ألوان كاملة'];
  
  @override
  void dispose() {
    _pagesController.dispose();
    _quantityController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return Container(
      height: MediaQuery.of(context).size.height * 0.9,
      decoration: const BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.vertical(top: Radius.circular(20)),
      ),
      padding: const EdgeInsets.all(24),
      child: Form(
        key: _formKey,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // مقبض السحب
            Container(
              width: 40,
              height: 4,
              margin: const EdgeInsets.only(bottom: 24),
              decoration: BoxDecoration(
                color: Colors.grey[300],
                borderRadius: BorderRadius.circular(2),
              ),
            ),
            
            // العنوان
            Text(
              'حاسبة الأسعار السريعة',
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                fontWeight: FontWeight.bold,
                color: AppColors.primary,
              ),
            ),
            
            const SizedBox(height: 24),
            
            // النموذج
            Expanded(
              child: SingleChildScrollView(
                child: Column(
                  children: [
                    // حجم المنتج
                    _buildDropdownField(
                      label: 'حجم المنتج',
                      value: _selectedSize,
                      options: _sizeOptions,
                      onChanged: (value) => setState(() => _selectedSize = value!),
                    ),
                    
                    const SizedBox(height: 16),
                    
                    // عدد الصفحات
                    TextFormField(
                      controller: _pagesController,
                      keyboardType: TextInputType.number,
                      decoration: const InputDecoration(
                        labelText: 'عدد الصفحات',
                        hintText: 'أدخل عدد الصفحات',
                        border: OutlineInputBorder(),
                      ),
                      validator: (value) {
                        if (value == null || value.isEmpty) {
                          return 'يرجى إدخال عدد الصفحات';
                        }
                        if (int.tryParse(value) == null) {
                          return 'يرجى إدخال رقم صحيح';
                        }
                        return null;
                      },
                    ),
                    
                    const SizedBox(height: 16),
                    
                    // نوع الورق
                    _buildDropdownField(
                      label: 'نوع الورق',
                      value: _selectedPaperType,
                      options: _paperTypeOptions,
                      onChanged: (value) => setState(() => _selectedPaperType = value!),
                    ),
                    
                    const SizedBox(height: 16),
                    
                    // نوع الغلاف
                    _buildDropdownField(
                      label: 'نوع الغلاف',
                      value: _selectedCoverType,
                      options: _coverTypeOptions,
                      onChanged: (value) => setState(() => _selectedCoverType = value!),
                    ),
                    
                    const SizedBox(height: 16),
                    
                    // نوع التجليد
                    _buildDropdownField(
                      label: 'نوع التجليد',
                      value: _selectedBindingType,
                      options: _bindingTypeOptions,
                      onChanged: (value) => setState(() => _selectedBindingType = value!),
                    ),
                    
                    const SizedBox(height: 16),
                    
                    // نوع الطباعة
                    _buildDropdownField(
                      label: 'نوع الطباعة',
                      value: _selectedPrintType,
                      options: _printTypeOptions,
                      onChanged: (value) => setState(() => _selectedPrintType = value!),
                    ),
                    
                    const SizedBox(height: 16),
                    
                    // عدد النسخ
                    TextFormField(
                      controller: _quantityController,
                      keyboardType: TextInputType.number,
                      decoration: const InputDecoration(
                        labelText: 'عدد النسخ',
                        hintText: 'أدخل عدد النسخ',
                        border: OutlineInputBorder(),
                      ),
                      validator: (value) {
                        if (value == null || value.isEmpty) {
                          return 'يرجى إدخال عدد النسخ';
                        }
                        if (int.tryParse(value) == null) {
                          return 'يرجى إدخال رقم صحيح';
                        }
                        return null;
                      },
                    ),
                    
                    const SizedBox(height: 24),
                    
                    // زر الحساب
                    SizedBox(
                      width: double.infinity,
                      height: 50,
                      child: ElevatedButton(
                        onPressed: _calculatePrice,
                        style: ElevatedButton.styleFrom(
                          backgroundColor: AppColors.primary,
                          foregroundColor: Colors.white,
                        ),
                        child: _isCalculating 
                          ? const SizedBox(
                              width: 20,
                              height: 20,
                              child: CircularProgressIndicator(
                                strokeWidth: 2,
                                valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
                              ),
                            )
                          : const Text(
                              'حساب السعر',
                              style: TextStyle(
                                fontSize: 16,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                      ),
                    ),
                    
                    const SizedBox(height: 24),
                    
                    // عرض النتيجة
                    if (_calculatedPrice > 0) _buildResultCard(),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
  
  Widget _buildDropdownField({
    required String label,
    required String value,
    required List<String> options,
    required ValueChanged<String?> onChanged,
  }) {
    return DropdownButtonFormField<String>(
      value: value,
      decoration: InputDecoration(
        labelText: label,
        border: const OutlineInputBorder(),
      ),
      items: options.map((option) {
        return DropdownMenuItem<String>(
          value: option,
          child: Text(option),
        );
      }).toList(),
      onChanged: onChanged,
    );
  }
  
  Widget _buildResultCard() {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      child: Container(
        padding: const EdgeInsets.all(20),
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(12),
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [
              AppColors.primary.withOpacity(0.1),
              AppColors.primary.withOpacity(0.05),
            ],
          ),
        ),
        child: Column(
          children: [
            Text(
              'السعر النهائي',
              style: TextStyle(
                fontSize: 16,
                color: Colors.grey[600],
                fontWeight: FontWeight.w500,
              ),
            ),
            const SizedBox(height: 8),
            Text(
              '${_calculatedPrice.toStringAsFixed(2)} دج',
              style: const TextStyle(
                fontSize: 32,
                fontWeight: FontWeight.bold,
                color: AppColors.primary,
              ),
            ),
            const SizedBox(height: 16),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: [
                Column(
                  children: [
                    Text(
                      'سعر الوحدة',
                      style: TextStyle(
                        fontSize: 12,
                        color: Colors.grey[600],
                      ),
                    ),
                    Text(
                      '${(_calculatedPrice / int.parse(_quantityController.text)).toStringAsFixed(2)} دج',
                      style: const TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ],
                ),
                Container(
                  width: 1,
                  height: 40,
                  color: Colors.grey[300],
                ),
                Column(
                  children: [
                    Text(
                      'الكمية',
                      style: TextStyle(
                        fontSize: 12,
                        color: Colors.grey[600],
                      ),
                    ),
                    Text(
                      _quantityController.text,
                      style: const TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ],
                ),
              ],
            ),
            const SizedBox(height: 16),
            Row(
              children: [
                Expanded(
                  child: OutlinedButton(
                    onPressed: () {
                      Navigator.pop(context);
                      // الانتقال للصفحة الكاملة للحاسبة
                      Navigator.push(
                        context,
                        MaterialPageRoute(
                          builder: (context) => const PricingCalculatorScreen(),
                        ),
                      );
                    },
                    child: const Text('حاسبة مفصلة'),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: ElevatedButton(
                    onPressed: () {
                      // حفظ النموذج
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(
                          content: Text('تم حفظ النموذج بنجاح'),
                        ),
                      );
                    },
                    child: const Text('حفظ النموذج'),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
  
  void _calculatePrice() async {
    if (!_formKey.currentState!.validate()) return;
    
    setState(() {
      _isCalculating = true;
    });
    
    try {
      // محاكاة حساب السعر (يجب ربطه مع API)
      await Future.delayed(const Duration(seconds: 1));
      
      final pages = int.parse(_pagesController.text);
      final quantity = int.parse(_quantityController.text);
      
      // حساب بسيط للتوضيح (يمكن ربطه مع API حقيقي)
      double basePrice = _getBasePrice();
      double paperMultiplier = _getPaperMultiplier();
      double coverMultiplier = _getCoverMultiplier();
      double bindingMultiplier = _getBindingMultiplier();
      double printMultiplier = _getPrintMultiplier();
      
      double unitPrice = basePrice * paperMultiplier * coverMultiplier * bindingMultiplier * printMultiplier;
      double totalPrice = unitPrice * quantity;
      
      setState(() {
        _calculatedPrice = totalPrice;
      });
      
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('خطأ في الحساب: $e'),
          backgroundColor: Colors.red,
        ),
      );
    } finally {
      setState(() {
        _isCalculating = false;
      });
    }
  }
  
  double _getBasePrice() {
    switch (_selectedSize) {
      case 'A4':
        return 100.0;
      case 'A5':
        return 85.0;
      case 'B5':
        return 90.0;
      case 'A3':
        return 150.0;
      default:
        return 100.0;
    }
  }
  
  double _getPaperMultiplier() {
    switch (_selectedPaperType) {
      case 'ورق عادي':
        return 1.0;
      case 'ورق نظيف':
        return 1.6;
      case 'ورق فنون':
        return 2.4;
      case 'ورق مرن':
        return 3.0;
      default:
        return 1.0;
    }
  }
  
  double _getCoverMultiplier() {
    switch (_selectedCoverType) {
      case 'ورق مقوى':
        return 1.0;
      case 'كرتون مقوى':
        return 1.67;
      case 'جلد فاخر':
        return 3.0;
      case 'بلاستيك مقاوم':
        return 2.33;
      default:
        return 1.0;
    }
  }
  
  double _getBindingMultiplier() {
    switch (_selectedBindingType) {
      case 'دبوس معدني':
        return 1.0;
      case 'حلزوني':
        return 3.0;
      case 'تجليد قماشي':
        return 6.0;
      case 'غرزة':
        return 2.0;
      default:
        return 1.0;
    }
  }
  
  double _getPrintMultiplier() {
    switch (_selectedPrintType) {
      case 'أحادي اللون':
        return 1.0;
      case 'ألوان جزئية':
        return 2.67;
      case 'ألوان كاملة':
        return 4.0;
      default:
        return 1.0;
    }
  }
}