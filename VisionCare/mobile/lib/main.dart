import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';

import 'providers/auth_provider.dart';
import 'providers/locale_provider.dart';
import 'screens/home_screen.dart';
import 'screens/language_screen.dart';
import 'screens/login_screen.dart';
import 'screens/notifications_screen.dart';
import 'screens/precautions_screen.dart';
import 'screens/profile_screen.dart';
import 'screens/register_screen.dart';
import 'screens/report_detail_screen.dart';
import 'screens/reports_screen.dart';
import 'screens/splash_screen.dart';
import 'services/api_service.dart';
import 'services/push_notification_service.dart';
import 'theme/app_theme.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final api = ApiService();
  final localeProvider = LocaleProvider();
  await localeProvider.load();
  await PushNotificationService.instance.initialize(api: api);
  runApp(VisionCareApp(api: api, localeProvider: localeProvider));
}

class VisionCareApp extends StatelessWidget {
  const VisionCareApp({
    super.key,
    required this.api,
    required this.localeProvider,
  });

  final ApiService api;
  final LocaleProvider localeProvider;

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider.value(value: localeProvider),
        ChangeNotifierProvider(create: (_) => AuthProvider(api: api)),
      ],
      child: Consumer<LocaleProvider>(
        builder: (context, locales, _) {
          return MaterialApp(
            title: 'VisionCare Patient',
            debugShowCheckedModeBanner: false,
            theme: AppTheme.light(),
            locale: locales.locale,
            supportedLocales: AppLocalizations.supportedLocales,
            localizationsDelegates: AppLocalizations.localizationsDelegates,
            navigatorKey: PushNotificationService.instance.navigatorKey,
            initialRoute: SplashScreen.routeName,
            routes: {
              SplashScreen.routeName: (_) => const SplashScreen(),
              LoginScreen.routeName: (_) => const LoginScreen(),
              RegisterScreen.routeName: (_) => const RegisterScreen(),
              HomeScreen.routeName: (_) => const HomeScreen(),
              ProfileScreen.routeName: (_) => const ProfileScreen(),
              ReportsScreen.routeName: (_) => const ReportsScreen(),
              ReportDetailScreen.routeName: (_) => const ReportDetailScreen(),
              NotificationsScreen.routeName: (_) => const NotificationsScreen(),
              AppointmentsScreen.routeName: (_) => const AppointmentsScreen(),
              PrecautionsScreen.routeName: (_) => const PrecautionsScreen(),
              LanguageScreen.routeName: (_) => const LanguageScreen(),
            },
          );
        },
      ),
    );
  }
}
