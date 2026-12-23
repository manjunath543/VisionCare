# Firebase Cloud Messaging — VisionCare

Push flow: **Admin generates report → backend saves PDF → FCM + in-app row → patient phone**.

Notification text (no PHI):

- **Title:** VisionCare Report Ready  
- **Body:** Your retinal screening report is ready. Open the VisionCare app to view it.

## 1. Create a Firebase project

1. Open [Firebase Console](https://console.firebase.google.com/) → Add project (`visioncare` or similar).
2. Enable **Cloud Messaging**.
3. Add an **Android app** with package name: `com.visioncare.visioncare_patient`
4. Download `google-services.json` → replace  
   `mobile/android/app/google-services.json`
5. (Optional) Run FlutterFire to refresh Dart options:

```powershell
cd C:\Users\Admin\VisionCare\mobile
dart pub global activate flutterfire_cli
flutterfire configure --project=YOUR_PROJECT_ID
```

That overwrites `lib/firebase_options.dart` with real keys.

## 2. Backend service account

1. Firebase Console → Project settings → **Service accounts** → Generate new private key.
2. Save the JSON as:

`C:\Users\Admin\VisionCare\backend\firebase-service-account.json`

3. Set in `backend/.env`:

```env
FIREBASE_CREDENTIALS_PATH=C:\Users\Admin\VisionCare\backend\firebase-service-account.json
FCM_ENABLED=true
```

4. Install dependency:

```powershell
cd C:\Users\Admin\VisionCare\backend
.\.venv\Scripts\Activate.ps1
pip install "firebase-admin>=6.5.0"
```

Restart uvicorn after changing `.env`.

## 3. Rebuild the patient app

```powershell
cd C:\Users\Admin\VisionCare\mobile
$env:JAVA_HOME = "D:\jdk-17\jdk-17.0.20.1+1"
$env:GRADLE_USER_HOME = "D:\.gradle"
flutter pub get
flutter run -d ZA2232WQP3
```

Ensure `lib/config/api_config.dart` points at your PC LAN IP (same Wi‑Fi as the phone).

## 4. End-to-end test

1. Log in as patient on the phone (`patientdemo@visioncare.com`).
2. Confirm backend has a row in `device_tokens` for that patient (or call `POST /api/patients/me/device-token` is invoked automatically after login).
3. In admin web, generate a report for that patient **or** call:

```http
POST /api/notifications/me/test-push
Authorization: Bearer <patient_jwt>
```

Admin-only test (any patient id):

```http
POST /api/notifications/test-report-ready
Authorization: Bearer <admin_jwt>
{ "patient_id": 1, "report_id": null }
```

4. Phone should show:
   - System push: *VisionCare Report Ready*
   - In-app list under Notifications
5. Tap notification → Reports / report detail (when `report_id` is present).

## Soft-fail behavior

- Missing Firebase config → report generation still succeeds; in-app notification is saved; push is skipped (`skipped: firebase_not_configured`).
- Placeholder `google-services.json` → app builds/runs but FCM token registration will fail until real Firebase files are installed.
