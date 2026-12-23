// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for English (`en`).
class AppLocalizationsEn extends AppLocalizations {
  AppLocalizationsEn([String locale = 'en']) : super(locale);

  @override
  String get appTitle => 'VisionCare Patient';

  @override
  String get patientPortal => 'Patient Portal';

  @override
  String get welcomeBack => 'Welcome back';

  @override
  String get signInSubtitle =>
      'Sign in to view your retinal screening reports.';

  @override
  String get email => 'Email';

  @override
  String get password => 'Password';

  @override
  String get emailRequired => 'Email is required';

  @override
  String get passwordRequired => 'Password is required';

  @override
  String get signIn => 'Sign in';

  @override
  String get signingIn => 'Signing in…';

  @override
  String get createPatientAccount => 'Create a patient account';

  @override
  String get register => 'Register';

  @override
  String get registerSubtitle =>
      'Create your patient account to access screening reports.';

  @override
  String get fullName => 'Full name';

  @override
  String get nameRequired => 'Name is required';

  @override
  String get passwordMinChars => 'Password (min 8 chars)';

  @override
  String get passwordMinLength => 'Password must be at least 8 characters';

  @override
  String get ageOptional => 'Age (optional)';

  @override
  String get age => 'Age';

  @override
  String get gender => 'Gender';

  @override
  String get female => 'Female';

  @override
  String get male => 'Male';

  @override
  String get other => 'Other';

  @override
  String get creatingAccount => 'Creating account…';

  @override
  String get phone => 'Phone';

  @override
  String get patientId => 'Patient ID';

  @override
  String get home => 'Home';

  @override
  String get dashboard => 'Dashboard';

  @override
  String get welcome => 'Welcome';

  @override
  String get hello => 'Hello,';

  @override
  String get patient => 'Patient';

  @override
  String get dashboardBlurb =>
      'Your retinal screening results are reviewed by clinic staff using RetinaSense AI on the server.';

  @override
  String get reports => 'Reports';

  @override
  String get myReports => 'My Reports';

  @override
  String get reportDetails => 'Report Details';

  @override
  String get appointments => 'Appointments';

  @override
  String get notifications => 'Notifications';

  @override
  String get precautions => 'Precautions';

  @override
  String get profile => 'Profile';

  @override
  String get settings => 'Settings';

  @override
  String get language => 'Language';

  @override
  String get logout => 'Logout';

  @override
  String get refresh => 'Refresh';

  @override
  String get loadingDashboard => 'Loading your dashboard…';

  @override
  String get loadingReports => 'Loading reports…';

  @override
  String get loadingReport => 'Loading report…';

  @override
  String get loadingNotifications => 'Loading notifications…';

  @override
  String get loadingAppointments => 'Loading appointments…';

  @override
  String get unreadNotifications => 'Unread notifications';

  @override
  String get latestReport => 'Latest Report';

  @override
  String get allReports => 'All reports';

  @override
  String get noReportsYet => 'No reports yet';

  @override
  String get noReportsHint =>
      'After your clinic uploads and analyzes a retina scan, your report will appear here.';

  @override
  String get noReportsAvailable => 'No screening reports available yet.';

  @override
  String get noNotifications => 'No notifications yet.';

  @override
  String get noAppointments =>
      'No appointments scheduled. Contact your clinic to book a visit.';

  @override
  String confidencePercent(String value) {
    return '$value% confidence';
  }

  @override
  String get viewPredictionPdf => 'View prediction & PDF';

  @override
  String get quickAccess => 'Quick access';

  @override
  String get myReportsSubtitle => 'View all screening PDFs';

  @override
  String get appointmentsSubtitle => 'Upcoming clinic visits';

  @override
  String get notificationsSubtitle => 'Messages from your clinic';

  @override
  String get precautionsSubtitle => 'Eye care guidance';

  @override
  String get profileSubtitle => 'Your account details';

  @override
  String get prediction => 'Prediction';

  @override
  String get confidence => 'Confidence';

  @override
  String get recommendation => 'Recommendation';

  @override
  String get date => 'Date';

  @override
  String get viewReport => 'View Report';

  @override
  String get downloadReport => 'Download Report';

  @override
  String get viewPdfReport => 'View PDF report';

  @override
  String get openingPdf => 'Opening PDF…';

  @override
  String get viewPrecautions => 'View precautions';

  @override
  String get classProbabilities => 'Class probabilities';

  @override
  String get reportNotFound => 'Report not found';

  @override
  String get diseaseNormal => 'Normal';

  @override
  String get diseaseDiabeticRetinopathy => 'Diabetic Retinopathy';

  @override
  String get diseaseGlaucoma => 'Glaucoma';

  @override
  String get diseaseCataract => 'Cataract';

  @override
  String get diseaseAmd => 'AMD';

  @override
  String get reportReady => 'Report Ready';

  @override
  String get reportReadyTitle => 'VisionCare Report Ready';

  @override
  String get reportReadyBody =>
      'Your retinal screening report is ready. Open the VisionCare app to view it.';

  @override
  String get appointmentScheduled => 'Appointment Scheduled';

  @override
  String get appointmentCancelled => 'Appointment Cancelled';

  @override
  String get clinicVisit => 'Clinic visit';

  @override
  String get doctorName => 'Doctor';

  @override
  String get reason => 'Reason';

  @override
  String get appointmentCompleted => 'Completed';

  @override
  String get appointmentTimeLabel => 'Time';

  @override
  String get appointmentDateLabel => 'Date';

  @override
  String get markRead => 'Read';

  @override
  String get eyeHealthGuidance => 'Eye health guidance';

  @override
  String basedOn(String disease) {
    return 'Based on: $disease';
  }

  @override
  String get medicalDisclaimer =>
      'These precautions are general educational guidance. Always follow instructions from your eye care professional. VisionCare screening results support clinical review and are not a final diagnosis.';

  @override
  String get languageEnglish => 'English';

  @override
  String get languageKannada => 'ಕನ್ನಡ';

  @override
  String get languageHindi => 'हिन्दी';

  @override
  String get languageSaved => 'Language updated';

  @override
  String get patientsOnly => 'This app is for patient accounts only.';

  @override
  String get tipNormal1 =>
      'Continue routine comprehensive eye exams every 1–2 years.';

  @override
  String get tipNormal2 =>
      'Protect eyes from UV light with sunglasses outdoors.';

  @override
  String get tipNormal3 =>
      'Maintain healthy blood pressure and blood sugar levels.';

  @override
  String get tipNormal4 =>
      'Avoid smoking, which increases long-term eye disease risk.';

  @override
  String get tipDr1 => 'Schedule a dilated eye exam at least once a year.';

  @override
  String get tipDr2 =>
      'Keep blood glucose, blood pressure, and cholesterol under control.';

  @override
  String get tipDr3 =>
      'Report sudden vision changes, floaters, or blurred vision immediately.';

  @override
  String get tipDr4 =>
      'Follow your endocrinologist and ophthalmologist care plan.';

  @override
  String get tipGlaucoma1 => 'Use prescribed eye drops exactly as directed.';

  @override
  String get tipGlaucoma2 =>
      'Attend all follow-up pressure checks and visual field tests.';

  @override
  String get tipGlaucoma3 =>
      'Avoid activities that sharply increase eye pressure without medical advice.';

  @override
  String get tipGlaucoma4 =>
      'Inform family members — glaucoma can run in families.';

  @override
  String get tipCataract1 =>
      'Use brighter lighting for reading and close work.';

  @override
  String get tipCataract2 => 'Wear anti-glare sunglasses in bright sunlight.';

  @override
  String get tipCataract3 =>
      'Discuss surgical options when vision affects daily activities.';

  @override
  String get tipCataract4 => 'Do not drive if glare or blur makes it unsafe.';

  @override
  String get tipAmd1 =>
      'Take AREDS2 supplements only if recommended by your eye doctor.';

  @override
  String get tipAmd2 =>
      'Use an Amsler grid weekly to monitor central vision changes.';

  @override
  String get tipAmd3 =>
      'Eat leafy greens, fish, and colourful vegetables regularly.';

  @override
  String get tipAmd4 => 'Seek urgent care for sudden central vision loss.';

  @override
  String get tipGeneric1 =>
      'Follow your ophthalmologist\'s personalised advice.';

  @override
  String get tipGeneric2 => 'Attend all scheduled follow-up appointments.';

  @override
  String get tipGeneric3 =>
      'Report any sudden vision changes to your clinic immediately.';
}
