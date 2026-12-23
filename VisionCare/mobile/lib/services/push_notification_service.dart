import 'dart:io';

import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_messaging/firebase_messaging.dart';
import 'package:flutter/material.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';

import '../firebase_options.dart';
import '../screens/report_detail_screen.dart';
import '../screens/reports_screen.dart';
import 'api_service.dart';

/// Top-level background handler (must be a top-level or static function).
@pragma('vm:entry-point')
Future<void> firebaseMessagingBackgroundHandler(RemoteMessage message) async {
  try {
    await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  } catch (_) {
    // Soft-fail: background isolate may already be initialized.
  }
  debugPrint('FCM background: ${message.messageId} type=${message.data['type']}');
}

class PushNotificationService {
  PushNotificationService._();

  static final PushNotificationService instance = PushNotificationService._();

  final FlutterLocalNotificationsPlugin _local = FlutterLocalNotificationsPlugin();
  final GlobalKey<NavigatorState> navigatorKey = GlobalKey<NavigatorState>();

  ApiService? _api;
  bool _ready = false;
  bool _handlersBound = false;

  static const AndroidNotificationChannel _channel = AndroidNotificationChannel(
    'visioncare_reports',
    'VisionCare Reports',
    description: 'Alerts when a retinal screening report is ready',
    importance: Importance.high,
  );

  bool get isReady => _ready;

  /// Initialize Firebase + local notifications. Never throws — app still runs without FCM.
  Future<bool> initialize({required ApiService api}) async {
    _api = api;
    if (_ready) return true;

    try {
      await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
    } catch (e, st) {
      debugPrint('Firebase init skipped/failed: $e\n$st');
      _ready = false;
      return false;
    }

    FirebaseMessaging.onBackgroundMessage(firebaseMessagingBackgroundHandler);

    await _setupLocalNotifications();
    await _requestPermission();

    if (!_handlersBound) {
      FirebaseMessaging.onMessage.listen(_onForegroundMessage);
      FirebaseMessaging.onMessageOpenedApp.listen(_handleMessageNavigation);
      final initial = await FirebaseMessaging.instance.getInitialMessage();
      if (initial != null) {
        WidgetsBinding.instance.addPostFrameCallback((_) {
          _handleMessageNavigation(initial);
        });
      }
      FirebaseMessaging.instance.onTokenRefresh.listen((token) async {
        await _registerTokenWithBackend(token);
      });
      _handlersBound = true;
    }

    _ready = true;
    return true;
  }

  Future<void> _setupLocalNotifications() async {
    const androidInit = AndroidInitializationSettings('@mipmap/ic_launcher');
    const iosInit = DarwinInitializationSettings();
    await _local.initialize(
      const InitializationSettings(android: androidInit, iOS: iosInit),
      onDidReceiveNotificationResponse: (response) {
        final payload = response.payload;
        if (payload == null || payload.isEmpty) {
          navigatorKey.currentState?.pushNamed(ReportsScreen.routeName);
          return;
        }
        final id = int.tryParse(payload);
        if (id != null) {
          navigatorKey.currentState?.pushNamed(
            ReportDetailScreen.routeName,
            arguments: id,
          );
        } else {
          navigatorKey.currentState?.pushNamed(ReportsScreen.routeName);
        }
      },
    );

    final androidPlugin = _local.resolvePlatformSpecificImplementation<
        AndroidFlutterLocalNotificationsPlugin>();
    await androidPlugin?.createNotificationChannel(_channel);
  }

  Future<void> _requestPermission() async {
    final messaging = FirebaseMessaging.instance;
    await messaging.requestPermission(alert: true, badge: true, sound: true);
    if (Platform.isAndroid) {
      await _local
          .resolvePlatformSpecificImplementation<AndroidFlutterLocalNotificationsPlugin>()
          ?.requestNotificationsPermission();
    }
  }

  Future<void> _onForegroundMessage(RemoteMessage message) async {
    final notification = message.notification;
    final title = notification?.title ?? 'VisionCare Report Ready';
    final body = notification?.body ??
        'Your retinal screening report is ready. Open the VisionCare app to view it.';
    final reportId = message.data['report_id']?.toString() ?? '';

    await _local.show(
      message.hashCode,
      title,
      body,
      NotificationDetails(
        android: AndroidNotificationDetails(
          _channel.id,
          _channel.name,
          channelDescription: _channel.description,
          importance: Importance.high,
          priority: Priority.high,
          icon: '@mipmap/ic_launcher',
        ),
        iOS: const DarwinNotificationDetails(),
      ),
      payload: reportId,
    );
  }

  void _handleMessageNavigation(RemoteMessage message) {
    final type = message.data['type']?.toString();
    final reportId = int.tryParse(message.data['report_id']?.toString() ?? '');
    final nav = navigatorKey.currentState;
    if (nav == null) return;

    if (type == 'report_ready' && reportId != null && reportId > 0) {
      nav.pushNamed(ReportDetailScreen.routeName, arguments: reportId);
    } else {
      nav.pushNamed(ReportsScreen.routeName);
    }
  }

  /// Call after patient login / session restore.
  Future<void> registerCurrentDevice() async {
    if (!_ready) {
      final ok = await initialize(api: _api ?? ApiService());
      if (!ok) return;
    }
    try {
      final token = await FirebaseMessaging.instance.getToken();
      if (token == null || token.isEmpty) {
        debugPrint('FCM getToken returned empty');
        return;
      }
      await _registerTokenWithBackend(token);
    } catch (e) {
      debugPrint('FCM token registration failed: $e');
    }
  }

  Future<void> _registerTokenWithBackend(String token) async {
    final api = _api;
    if (api == null) return;
    try {
      await api.registerDeviceToken(
        token: token,
        platform: Platform.isIOS ? 'ios' : 'android',
      );
      debugPrint('Device token registered with VisionCare backend');
    } catch (e) {
      debugPrint('Backend device-token register failed: $e');
    }
  }

  Future<void> unregisterCurrentDevice() async {
    if (!_ready) return;
    try {
      final token = await FirebaseMessaging.instance.getToken();
      if (token != null && token.isNotEmpty && _api != null) {
        await _api!.unregisterDeviceToken(token: token);
      }
      await FirebaseMessaging.instance.deleteToken();
    } catch (e) {
      debugPrint('FCM unregister failed: $e');
    }
  }
}
