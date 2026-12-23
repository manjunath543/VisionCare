# VisionCare Patient Mobile App

Flutter patient portal for the VisionCare retinal screening system. Connects to the existing FastAPI backend — **no AI model is bundled in this app**. All RetinaSense inference runs on the server.

## Screens

| Screen | Route | Description |
|--------|-------|-------------|
| Splash | `/` | Checks stored JWT |
| Login | `/login` | Patient sign-in |
| Register | `/register` | Self-registration |
| Home (Dashboard) | `/home` | Latest report, stats, quick links |
| Profile | `/profile` | Account details & logout |
| My Reports | `/reports` | All screening reports |
| Report Details | `/report-detail` | Prediction, confidence, PDF |
| Notifications | `/notifications` | Clinic messages |
| Appointments | `/appointments` | Scheduled visits |
| Precautions | `/precautions` | Eye-care guidance |

## Prerequisites

1. [Flutter SDK](https://docs.flutter.dev/get-started/install) (3.3+)
2. VisionCare FastAPI backend running on port **8000**

## Setup

```powershell
cd C:\Users\Admin\VisionCare\mobile
.\setup.bat
flutter run
```

Or manually:

```powershell
flutter create . --project-name visioncare_patient --org com.visioncare
flutter pub get
flutter run
```

## API base URL

Default: `http://10.0.2.2:8000` (Android emulator)

| Target | URL |
|--------|-----|
| Android emulator | `http://10.0.2.2:8000` |
| iOS simulator | `http://127.0.0.1:8000` |
| Physical device | `http://<YOUR_PC_LAN_IP>:8000` |

```powershell
flutter run --dart-define=API_BASE_URL=http://192.168.1.10:8000
```

### Android cleartext HTTP

After `flutter create`, add to `android/app/src/main/AndroidManifest.xml` inside `<application>`:

```xml
android:usesCleartextTraffic="true"
```

## Patient workflow

```
Login → Dashboard → Latest Report → Report Details → prediction / confidence / PDF
```

## Test accounts

Use a **PATIENT** account (admin accounts are blocked on mobile). Register via the app or use credentials from the admin console.

## Backend endpoints

- `POST /api/auth/login` · `POST /api/auth/register`
- `GET /api/auth/me` · `GET /api/patients/me`
- `GET /api/patients/me/reports` · `GET /api/reports/{id}` · `GET /api/reports/{id}/download`
- `GET /api/patients/me/appointments` · `GET /api/patients/me/notifications`
