/// Backend base URL for the VisionCare FastAPI server.
///
/// - Android emulator: `http://10.0.2.2:8000`
/// - iOS simulator / desktop: `http://127.0.0.1:8000`
/// - Physical device: use your PC's LAN IP, e.g. `http://192.168.1.10:8000`
///
/// Override at build time:
/// `flutter run --dart-define=API_BASE_URL=http://192.168.1.10:8000`
class ApiConfig {
  /// Physical phone default = this PC's Wi‑Fi IP.
  /// Override anytime with: flutter run --dart-define=API_BASE_URL=http://YOUR_IP:8000
  static const String baseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'https://liquefy-whomever-glacial.ngrok-free.dev',
  );
}

