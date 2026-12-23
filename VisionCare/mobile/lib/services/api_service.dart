import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;
import 'package:open_filex/open_filex.dart';
import 'package:path_provider/path_provider.dart';

import '../config/api_config.dart';
import '../models/appointment_model.dart';
import '../models/notification_model.dart';
import '../models/patient_model.dart';
import '../models/report_model.dart';
import '../models/user_model.dart';
import 'storage_service.dart';

class ApiException implements Exception {
  ApiException(this.message, {this.statusCode});

  final String message;
  final int? statusCode;

  @override
  String toString() => message;
}

class ApiService {
  ApiService({StorageService? storage}) : _storage = storage ?? StorageService();

  final StorageService _storage;
  String get baseUrl => ApiConfig.baseUrl;

  Future<Map<String, String>> _headers({bool auth = true}) async {
    final headers = <String, String>{
      'Content-Type': 'application/json',
      'ngrok-skip-browser-warning': 'true',
    };
    if (auth) {
      final token = await _storage.readToken();
      if (token != null && token.isNotEmpty) {
        headers['Authorization'] = 'Bearer $token';
      }
    }
    return headers;
  }

  dynamic _decodeBody(http.Response response) {
    if (response.body.isEmpty) return null;
    return jsonDecode(response.body);
  }

  String _errorMessage(dynamic body, int statusCode) {
    if (body is Map && body['detail'] != null) {
      final detail = body['detail'];
      if (detail is String) return detail;
      if (detail is List && detail.isNotEmpty) {
        return detail.first['msg']?.toString() ?? 'Request failed ($statusCode)';
      }
    }
    return 'Request failed ($statusCode)';
  }

  Future<dynamic> _handle(http.Response response) async {
    final body = _decodeBody(response);
    if (response.statusCode >= 200 && response.statusCode < 300) {
      return body;
    }
    throw ApiException(_errorMessage(body, response.statusCode), statusCode: response.statusCode);
  }

  Future<Map<String, dynamic>> login(String email, String password) async {
    final response = await http.post(
      Uri.parse('$baseUrl/api/auth/login'),
      headers: await _headers(auth: false),
      body: jsonEncode({'email': email.trim(), 'password': password}),
    );
    return Map<String, dynamic>.from(await _handle(response) as Map);
  }

  Future<void> forgotPassword(String email, String newPassword) async {
    final response = await http.post(
      Uri.parse('$baseUrl/api/auth/forgot-password'),
      headers: await _headers(auth: false),
      body: jsonEncode({'email': email.trim(), 'new_password': newPassword}),
    );
    await _handle(response);
  }

  Future<Map<String, dynamic>> register({
    required String email,
    required String password,
    required String fullName,
    int? age,
    String? sex,
  }) async {
    final response = await http.post(
      Uri.parse('$baseUrl/api/auth/register'),
      headers: await _headers(auth: false),
      body: jsonEncode({
        'email': email.trim(),
        'password': password,
        'full_name': fullName.trim(),
        'role': 'PATIENT',
        if (age != null) 'age': age,
        if (sex != null && sex.isNotEmpty) 'sex': sex,
      }),
    );
    return Map<String, dynamic>.from(await _handle(response) as Map);
  }

  Future<UserModel> fetchMe() async {
    final response = await http.get(
      Uri.parse('$baseUrl/api/auth/me'),
      headers: await _headers(),
    );
    final body = await _handle(response);
    return UserModel.fromJson(Map<String, dynamic>.from(body as Map));
  }

  Future<PatientModel> fetchPatientProfile() async {
    final response = await http.get(
      Uri.parse('$baseUrl/api/patients/me'),
      headers: await _headers(),
    );
    final body = await _handle(response);
    return PatientModel.fromJson(Map<String, dynamic>.from(body as Map));
  }

  Future<List<ReportModel>> fetchMyReports() async {
    final response = await http.get(
      Uri.parse('$baseUrl/api/patients/me/reports'),
      headers: await _headers(),
    );
    final body = await _handle(response);
    final list = body as List<dynamic>;
    return list
        .map((item) => ReportModel.fromJson(Map<String, dynamic>.from(item as Map), baseUrl))
        .toList();
  }

  Future<ReportModel> fetchReport(int id) async {
    final response = await http.get(
      Uri.parse('$baseUrl/api/reports/$id'),
      headers: await _headers(),
    );
    final body = await _handle(response);
    return ReportModel.fromJson(Map<String, dynamic>.from(body as Map), baseUrl);
  }

  Future<List<AppointmentModel>> fetchMyAppointments() async {
    final response = await http.get(
      Uri.parse('$baseUrl/api/patients/me/appointments'),
      headers: await _headers(),
    );
    final body = await _handle(response);
    final list = body as List<dynamic>;
    return list
        .map((item) => AppointmentModel.fromJson(Map<String, dynamic>.from(item as Map)))
        .toList();
  }

  Future<List<NotificationModel>> fetchMyNotifications() async {
    final response = await http.get(
      Uri.parse('$baseUrl/api/patients/me/notifications'),
      headers: await _headers(),
    );
    final body = await _handle(response);
    final list = body as List<dynamic>;
    return list
        .map((item) => NotificationModel.fromJson(Map<String, dynamic>.from(item as Map)))
        .toList();
  }

  Future<void> markNotificationRead(int id) async {
    final response = await http.put(
      Uri.parse('$baseUrl/api/patients/me/notifications/$id/read'),
      headers: await _headers(),
    );
    await _handle(response);
  }

  Future<void> registerDeviceToken({
    required String token,
    String platform = 'android',
  }) async {
    final response = await http.post(
      Uri.parse('$baseUrl/api/patients/me/device-token'),
      headers: await _headers(),
      body: jsonEncode({'token': token, 'platform': platform}),
    );
    await _handle(response);
  }

  Future<void> unregisterDeviceToken({required String token}) async {
    final response = await http.delete(
      Uri.parse('$baseUrl/api/patients/me/device-token'),
      headers: await _headers(),
      body: jsonEncode({'token': token}),
    );
    await _handle(response);
  }

  Future<String> authenticatedMediaUrl(String pathOrUrl) async {
    if (pathOrUrl.isEmpty) return pathOrUrl;
    final token = await _storage.readToken();
    if (token == null || token.isEmpty) return pathOrUrl;
    final uri = pathOrUrl.startsWith('http')
        ? Uri.parse(pathOrUrl)
        : Uri.parse('$baseUrl$pathOrUrl');
    final params = Map<String, String>.from(uri.queryParameters);
    params['access_token'] = token;
    return uri.replace(queryParameters: params).toString();
  }

  Future<Map<String, dynamic>> sendTestPush() async {
    final response = await http.post(
      Uri.parse('$baseUrl/api/notifications/me/test-push'),
      headers: await _headers(),
    );
    return Map<String, dynamic>.from(await _handle(response) as Map);
  }

  String pdfDownloadUrl(int reportId) => '$baseUrl/api/reports/$reportId/download';

  Future<String> downloadAndOpenReportPdf(int reportId) async {
    final response = await http.get(
      Uri.parse(pdfDownloadUrl(reportId)),
      headers: await _headers(),
    );
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final body = _decodeBody(response);
      throw ApiException(_errorMessage(body, response.statusCode), statusCode: response.statusCode);
    }

    final dir = await getTemporaryDirectory();
    final file = File('${dir.path}/visioncare_report_$reportId.pdf');
    await file.writeAsBytes(response.bodyBytes);
    final result = await OpenFilex.open(file.path);
    if (result.type != ResultType.done) {
      throw ApiException('Could not open PDF on this device.');
    }
    return file.path;
  }
}
