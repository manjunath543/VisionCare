import 'package:flutter/foundation.dart';

import '../models/patient_model.dart';
import '../models/user_model.dart';
import '../services/api_service.dart';
import '../services/push_notification_service.dart';
import '../services/storage_service.dart';

enum AuthStatus { unknown, authenticated, unauthenticated }

class AuthProvider extends ChangeNotifier {
  AuthProvider({
    ApiService? api,
    StorageService? storage,
  })  : _api = api ?? ApiService(),
        _storage = storage ?? StorageService();

  final ApiService _api;
  final StorageService _storage;

  AuthStatus status = AuthStatus.unknown;
  UserModel? user;
  PatientModel? patient;
  String? error;

  Future<void> bootstrap() async {
    final token = await _storage.readToken();
    if (token == null || token.isEmpty) {
      status = AuthStatus.unauthenticated;
      notifyListeners();
      return;
    }
    try {
      await _loadProfile();
      status = AuthStatus.authenticated;
      await PushNotificationService.instance.registerCurrentDevice();
    } catch (_) {
      await _storage.clearToken();
      status = AuthStatus.unauthenticated;
      user = null;
      patient = null;
    }
    notifyListeners();
  }

  Future<void> login(String email, String password) async {
    error = null;
    final data = await _api.login(email, password);
    final role = data['role'] as String? ?? '';
    if (role != 'PATIENT') {
      throw Exception('This app is for patient accounts only.');
    }
    await _storage.saveToken(data['access_token'] as String);
    await _loadProfile();
    status = AuthStatus.authenticated;
    await PushNotificationService.instance.registerCurrentDevice();
    notifyListeners();
  }

  Future<void> register({
    required String email,
    required String password,
    required String fullName,
    int? age,
    String? sex,
  }) async {
    error = null;
    final data = await _api.register(
      email: email,
      password: password,
      fullName: fullName,
      age: age,
      sex: sex,
    );
    await _storage.saveToken(data['access_token'] as String);
    await _loadProfile();
    status = AuthStatus.authenticated;
    await PushNotificationService.instance.registerCurrentDevice();
    notifyListeners();
  }

  Future<void> _loadProfile() async {
    user = await _api.fetchMe();
    patient = await _api.fetchPatientProfile();
  }

  Future<void> refreshProfile() async {
    await _loadProfile();
    notifyListeners();
  }

  Future<void> logout() async {
    await PushNotificationService.instance.unregisterCurrentDevice();
    await _storage.clearToken();
    user = null;
    patient = null;
    status = AuthStatus.unauthenticated;
    notifyListeners();
  }

  ApiService get api => _api;
}
