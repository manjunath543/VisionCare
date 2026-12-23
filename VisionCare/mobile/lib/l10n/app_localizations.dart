import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/intl.dart' as intl;

import 'app_localizations_en.dart';
import 'app_localizations_hi.dart';
import 'app_localizations_kn.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of AppLocalizations
/// returned by `AppLocalizations.of(context)`.
///
/// Applications need to include `AppLocalizations.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'l10n/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: AppLocalizations.localizationsDelegates,
///   supportedLocales: AppLocalizations.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the AppLocalizations.supportedLocales
/// property.
abstract class AppLocalizations {
  AppLocalizations(String locale)
      : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations)!;
  }

  static const LocalizationsDelegate<AppLocalizations> delegate =
      _AppLocalizationsDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegates.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[
    delegate,
    ...GlobalMaterialLocalizations.delegates,
  ];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[
    Locale('en'),
    Locale('hi'),
    Locale('kn')
  ];

  /// No description provided for @appTitle.
  ///
  /// In en, this message translates to:
  /// **'VisionCare Patient'**
  String get appTitle;

  /// No description provided for @patientPortal.
  ///
  /// In en, this message translates to:
  /// **'Patient Portal'**
  String get patientPortal;

  /// No description provided for @welcomeBack.
  ///
  /// In en, this message translates to:
  /// **'Welcome back'**
  String get welcomeBack;

  /// No description provided for @signInSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Sign in to view your retinal screening reports.'**
  String get signInSubtitle;

  /// No description provided for @email.
  ///
  /// In en, this message translates to:
  /// **'Email'**
  String get email;

  /// No description provided for @password.
  ///
  /// In en, this message translates to:
  /// **'Password'**
  String get password;

  /// No description provided for @emailRequired.
  ///
  /// In en, this message translates to:
  /// **'Email is required'**
  String get emailRequired;

  /// No description provided for @passwordRequired.
  ///
  /// In en, this message translates to:
  /// **'Password is required'**
  String get passwordRequired;

  /// No description provided for @signIn.
  ///
  /// In en, this message translates to:
  /// **'Sign in'**
  String get signIn;

  /// No description provided for @signingIn.
  ///
  /// In en, this message translates to:
  /// **'Signing in…'**
  String get signingIn;

  /// No description provided for @createPatientAccount.
  ///
  /// In en, this message translates to:
  /// **'Create a patient account'**
  String get createPatientAccount;

  /// No description provided for @register.
  ///
  /// In en, this message translates to:
  /// **'Register'**
  String get register;

  /// No description provided for @registerSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Create your patient account to access screening reports.'**
  String get registerSubtitle;

  /// No description provided for @fullName.
  ///
  /// In en, this message translates to:
  /// **'Full name'**
  String get fullName;

  /// No description provided for @nameRequired.
  ///
  /// In en, this message translates to:
  /// **'Name is required'**
  String get nameRequired;

  /// No description provided for @passwordMinChars.
  ///
  /// In en, this message translates to:
  /// **'Password (min 8 chars)'**
  String get passwordMinChars;

  /// No description provided for @passwordMinLength.
  ///
  /// In en, this message translates to:
  /// **'Password must be at least 8 characters'**
  String get passwordMinLength;

  /// No description provided for @ageOptional.
  ///
  /// In en, this message translates to:
  /// **'Age (optional)'**
  String get ageOptional;

  /// No description provided for @age.
  ///
  /// In en, this message translates to:
  /// **'Age'**
  String get age;

  /// No description provided for @gender.
  ///
  /// In en, this message translates to:
  /// **'Gender'**
  String get gender;

  /// No description provided for @female.
  ///
  /// In en, this message translates to:
  /// **'Female'**
  String get female;

  /// No description provided for @male.
  ///
  /// In en, this message translates to:
  /// **'Male'**
  String get male;

  /// No description provided for @other.
  ///
  /// In en, this message translates to:
  /// **'Other'**
  String get other;

  /// No description provided for @creatingAccount.
  ///
  /// In en, this message translates to:
  /// **'Creating account…'**
  String get creatingAccount;

  /// No description provided for @phone.
  ///
  /// In en, this message translates to:
  /// **'Phone'**
  String get phone;

  /// No description provided for @patientId.
  ///
  /// In en, this message translates to:
  /// **'Patient ID'**
  String get patientId;

  /// No description provided for @home.
  ///
  /// In en, this message translates to:
  /// **'Home'**
  String get home;

  /// No description provided for @dashboard.
  ///
  /// In en, this message translates to:
  /// **'Dashboard'**
  String get dashboard;

  /// No description provided for @welcome.
  ///
  /// In en, this message translates to:
  /// **'Welcome'**
  String get welcome;

  /// No description provided for @hello.
  ///
  /// In en, this message translates to:
  /// **'Hello,'**
  String get hello;

  /// No description provided for @patient.
  ///
  /// In en, this message translates to:
  /// **'Patient'**
  String get patient;

  /// No description provided for @dashboardBlurb.
  ///
  /// In en, this message translates to:
  /// **'Your retinal screening results are reviewed by clinic staff using RetinaSense AI on the server.'**
  String get dashboardBlurb;

  /// No description provided for @reports.
  ///
  /// In en, this message translates to:
  /// **'Reports'**
  String get reports;

  /// No description provided for @myReports.
  ///
  /// In en, this message translates to:
  /// **'My Reports'**
  String get myReports;

  /// No description provided for @reportDetails.
  ///
  /// In en, this message translates to:
  /// **'Report Details'**
  String get reportDetails;

  /// No description provided for @appointments.
  ///
  /// In en, this message translates to:
  /// **'Appointments'**
  String get appointments;

  /// No description provided for @notifications.
  ///
  /// In en, this message translates to:
  /// **'Notifications'**
  String get notifications;

  /// No description provided for @precautions.
  ///
  /// In en, this message translates to:
  /// **'Precautions'**
  String get precautions;

  /// No description provided for @profile.
  ///
  /// In en, this message translates to:
  /// **'Profile'**
  String get profile;

  /// No description provided for @settings.
  ///
  /// In en, this message translates to:
  /// **'Settings'**
  String get settings;

  /// No description provided for @language.
  ///
  /// In en, this message translates to:
  /// **'Language'**
  String get language;

  /// No description provided for @logout.
  ///
  /// In en, this message translates to:
  /// **'Logout'**
  String get logout;

  /// No description provided for @refresh.
  ///
  /// In en, this message translates to:
  /// **'Refresh'**
  String get refresh;

  /// No description provided for @loadingDashboard.
  ///
  /// In en, this message translates to:
  /// **'Loading your dashboard…'**
  String get loadingDashboard;

  /// No description provided for @loadingReports.
  ///
  /// In en, this message translates to:
  /// **'Loading reports…'**
  String get loadingReports;

  /// No description provided for @loadingReport.
  ///
  /// In en, this message translates to:
  /// **'Loading report…'**
  String get loadingReport;

  /// No description provided for @loadingNotifications.
  ///
  /// In en, this message translates to:
  /// **'Loading notifications…'**
  String get loadingNotifications;

  /// No description provided for @loadingAppointments.
  ///
  /// In en, this message translates to:
  /// **'Loading appointments…'**
  String get loadingAppointments;

  /// No description provided for @unreadNotifications.
  ///
  /// In en, this message translates to:
  /// **'Unread notifications'**
  String get unreadNotifications;

  /// No description provided for @latestReport.
  ///
  /// In en, this message translates to:
  /// **'Latest Report'**
  String get latestReport;

  /// No description provided for @allReports.
  ///
  /// In en, this message translates to:
  /// **'All reports'**
  String get allReports;

  /// No description provided for @noReportsYet.
  ///
  /// In en, this message translates to:
  /// **'No reports yet'**
  String get noReportsYet;

  /// No description provided for @noReportsHint.
  ///
  /// In en, this message translates to:
  /// **'After your clinic uploads and analyzes a retina scan, your report will appear here.'**
  String get noReportsHint;

  /// No description provided for @noReportsAvailable.
  ///
  /// In en, this message translates to:
  /// **'No screening reports available yet.'**
  String get noReportsAvailable;

  /// No description provided for @noNotifications.
  ///
  /// In en, this message translates to:
  /// **'No notifications yet.'**
  String get noNotifications;

  /// No description provided for @noAppointments.
  ///
  /// In en, this message translates to:
  /// **'No appointments scheduled. Contact your clinic to book a visit.'**
  String get noAppointments;

  /// No description provided for @confidencePercent.
  ///
  /// In en, this message translates to:
  /// **'{value}% confidence'**
  String confidencePercent(String value);

  /// No description provided for @viewPredictionPdf.
  ///
  /// In en, this message translates to:
  /// **'View prediction & PDF'**
  String get viewPredictionPdf;

  /// No description provided for @quickAccess.
  ///
  /// In en, this message translates to:
  /// **'Quick access'**
  String get quickAccess;

  /// No description provided for @myReportsSubtitle.
  ///
  /// In en, this message translates to:
  /// **'View all screening PDFs'**
  String get myReportsSubtitle;

  /// No description provided for @appointmentsSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Upcoming clinic visits'**
  String get appointmentsSubtitle;

  /// No description provided for @notificationsSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Messages from your clinic'**
  String get notificationsSubtitle;

  /// No description provided for @precautionsSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Eye care guidance'**
  String get precautionsSubtitle;

  /// No description provided for @profileSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Your account details'**
  String get profileSubtitle;

  /// No description provided for @prediction.
  ///
  /// In en, this message translates to:
  /// **'Prediction'**
  String get prediction;

  /// No description provided for @confidence.
  ///
  /// In en, this message translates to:
  /// **'Confidence'**
  String get confidence;

  /// No description provided for @recommendation.
  ///
  /// In en, this message translates to:
  /// **'Recommendation'**
  String get recommendation;

  /// No description provided for @date.
  ///
  /// In en, this message translates to:
  /// **'Date'**
  String get date;

  /// No description provided for @viewReport.
  ///
  /// In en, this message translates to:
  /// **'View Report'**
  String get viewReport;

  /// No description provided for @downloadReport.
  ///
  /// In en, this message translates to:
  /// **'Download Report'**
  String get downloadReport;

  /// No description provided for @viewPdfReport.
  ///
  /// In en, this message translates to:
  /// **'View PDF report'**
  String get viewPdfReport;

  /// No description provided for @openingPdf.
  ///
  /// In en, this message translates to:
  /// **'Opening PDF…'**
  String get openingPdf;

  /// No description provided for @viewPrecautions.
  ///
  /// In en, this message translates to:
  /// **'View precautions'**
  String get viewPrecautions;

  /// No description provided for @classProbabilities.
  ///
  /// In en, this message translates to:
  /// **'Class probabilities'**
  String get classProbabilities;

  /// No description provided for @reportNotFound.
  ///
  /// In en, this message translates to:
  /// **'Report not found'**
  String get reportNotFound;

  /// No description provided for @diseaseNormal.
  ///
  /// In en, this message translates to:
  /// **'Normal'**
  String get diseaseNormal;

  /// No description provided for @diseaseDiabeticRetinopathy.
  ///
  /// In en, this message translates to:
  /// **'Diabetic Retinopathy'**
  String get diseaseDiabeticRetinopathy;

  /// No description provided for @diseaseGlaucoma.
  ///
  /// In en, this message translates to:
  /// **'Glaucoma'**
  String get diseaseGlaucoma;

  /// No description provided for @diseaseCataract.
  ///
  /// In en, this message translates to:
  /// **'Cataract'**
  String get diseaseCataract;

  /// No description provided for @diseaseAmd.
  ///
  /// In en, this message translates to:
  /// **'AMD'**
  String get diseaseAmd;

  /// No description provided for @reportReady.
  ///
  /// In en, this message translates to:
  /// **'Report Ready'**
  String get reportReady;

  /// No description provided for @reportReadyTitle.
  ///
  /// In en, this message translates to:
  /// **'VisionCare Report Ready'**
  String get reportReadyTitle;

  /// No description provided for @reportReadyBody.
  ///
  /// In en, this message translates to:
  /// **'Your retinal screening report is ready. Open the VisionCare app to view it.'**
  String get reportReadyBody;

  /// No description provided for @appointmentScheduled.
  ///
  /// In en, this message translates to:
  /// **'Appointment Scheduled'**
  String get appointmentScheduled;

  /// No description provided for @appointmentCancelled.
  ///
  /// In en, this message translates to:
  /// **'Appointment Cancelled'**
  String get appointmentCancelled;

  /// No description provided for @clinicVisit.
  ///
  /// In en, this message translates to:
  /// **'Clinic visit'**
  String get clinicVisit;

  /// No description provided for @doctorName.
  ///
  /// In en, this message translates to:
  /// **'Doctor'**
  String get doctorName;

  /// No description provided for @reason.
  ///
  /// In en, this message translates to:
  /// **'Reason'**
  String get reason;

  /// No description provided for @appointmentCompleted.
  ///
  /// In en, this message translates to:
  /// **'Completed'**
  String get appointmentCompleted;

  /// No description provided for @appointmentTimeLabel.
  ///
  /// In en, this message translates to:
  /// **'Time'**
  String get appointmentTimeLabel;

  /// No description provided for @appointmentDateLabel.
  ///
  /// In en, this message translates to:
  /// **'Date'**
  String get appointmentDateLabel;

  /// No description provided for @markRead.
  ///
  /// In en, this message translates to:
  /// **'Read'**
  String get markRead;

  /// No description provided for @eyeHealthGuidance.
  ///
  /// In en, this message translates to:
  /// **'Eye health guidance'**
  String get eyeHealthGuidance;

  /// No description provided for @basedOn.
  ///
  /// In en, this message translates to:
  /// **'Based on: {disease}'**
  String basedOn(String disease);

  /// No description provided for @medicalDisclaimer.
  ///
  /// In en, this message translates to:
  /// **'These precautions are general educational guidance. Always follow instructions from your eye care professional. VisionCare screening results support clinical review and are not a final diagnosis.'**
  String get medicalDisclaimer;

  /// No description provided for @languageEnglish.
  ///
  /// In en, this message translates to:
  /// **'English'**
  String get languageEnglish;

  /// No description provided for @languageKannada.
  ///
  /// In en, this message translates to:
  /// **'ಕನ್ನಡ'**
  String get languageKannada;

  /// No description provided for @languageHindi.
  ///
  /// In en, this message translates to:
  /// **'हिन्दी'**
  String get languageHindi;

  /// No description provided for @languageSaved.
  ///
  /// In en, this message translates to:
  /// **'Language updated'**
  String get languageSaved;

  /// No description provided for @patientsOnly.
  ///
  /// In en, this message translates to:
  /// **'This app is for patient accounts only.'**
  String get patientsOnly;

  /// No description provided for @tipNormal1.
  ///
  /// In en, this message translates to:
  /// **'Continue routine comprehensive eye exams every 1–2 years.'**
  String get tipNormal1;

  /// No description provided for @tipNormal2.
  ///
  /// In en, this message translates to:
  /// **'Protect eyes from UV light with sunglasses outdoors.'**
  String get tipNormal2;

  /// No description provided for @tipNormal3.
  ///
  /// In en, this message translates to:
  /// **'Maintain healthy blood pressure and blood sugar levels.'**
  String get tipNormal3;

  /// No description provided for @tipNormal4.
  ///
  /// In en, this message translates to:
  /// **'Avoid smoking, which increases long-term eye disease risk.'**
  String get tipNormal4;

  /// No description provided for @tipDr1.
  ///
  /// In en, this message translates to:
  /// **'Schedule a dilated eye exam at least once a year.'**
  String get tipDr1;

  /// No description provided for @tipDr2.
  ///
  /// In en, this message translates to:
  /// **'Keep blood glucose, blood pressure, and cholesterol under control.'**
  String get tipDr2;

  /// No description provided for @tipDr3.
  ///
  /// In en, this message translates to:
  /// **'Report sudden vision changes, floaters, or blurred vision immediately.'**
  String get tipDr3;

  /// No description provided for @tipDr4.
  ///
  /// In en, this message translates to:
  /// **'Follow your endocrinologist and ophthalmologist care plan.'**
  String get tipDr4;

  /// No description provided for @tipGlaucoma1.
  ///
  /// In en, this message translates to:
  /// **'Use prescribed eye drops exactly as directed.'**
  String get tipGlaucoma1;

  /// No description provided for @tipGlaucoma2.
  ///
  /// In en, this message translates to:
  /// **'Attend all follow-up pressure checks and visual field tests.'**
  String get tipGlaucoma2;

  /// No description provided for @tipGlaucoma3.
  ///
  /// In en, this message translates to:
  /// **'Avoid activities that sharply increase eye pressure without medical advice.'**
  String get tipGlaucoma3;

  /// No description provided for @tipGlaucoma4.
  ///
  /// In en, this message translates to:
  /// **'Inform family members — glaucoma can run in families.'**
  String get tipGlaucoma4;

  /// No description provided for @tipCataract1.
  ///
  /// In en, this message translates to:
  /// **'Use brighter lighting for reading and close work.'**
  String get tipCataract1;

  /// No description provided for @tipCataract2.
  ///
  /// In en, this message translates to:
  /// **'Wear anti-glare sunglasses in bright sunlight.'**
  String get tipCataract2;

  /// No description provided for @tipCataract3.
  ///
  /// In en, this message translates to:
  /// **'Discuss surgical options when vision affects daily activities.'**
  String get tipCataract3;

  /// No description provided for @tipCataract4.
  ///
  /// In en, this message translates to:
  /// **'Do not drive if glare or blur makes it unsafe.'**
  String get tipCataract4;

  /// No description provided for @tipAmd1.
  ///
  /// In en, this message translates to:
  /// **'Take AREDS2 supplements only if recommended by your eye doctor.'**
  String get tipAmd1;

  /// No description provided for @tipAmd2.
  ///
  /// In en, this message translates to:
  /// **'Use an Amsler grid weekly to monitor central vision changes.'**
  String get tipAmd2;

  /// No description provided for @tipAmd3.
  ///
  /// In en, this message translates to:
  /// **'Eat leafy greens, fish, and colourful vegetables regularly.'**
  String get tipAmd3;

  /// No description provided for @tipAmd4.
  ///
  /// In en, this message translates to:
  /// **'Seek urgent care for sudden central vision loss.'**
  String get tipAmd4;

  /// No description provided for @tipGeneric1.
  ///
  /// In en, this message translates to:
  /// **'Follow your ophthalmologist\'s personalised advice.'**
  String get tipGeneric1;

  /// No description provided for @tipGeneric2.
  ///
  /// In en, this message translates to:
  /// **'Attend all scheduled follow-up appointments.'**
  String get tipGeneric2;

  /// No description provided for @tipGeneric3.
  ///
  /// In en, this message translates to:
  /// **'Report any sudden vision changes to your clinic immediately.'**
  String get tipGeneric3;
}

class _AppLocalizationsDelegate
    extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  Future<AppLocalizations> load(Locale locale) {
    return SynchronousFuture<AppLocalizations>(lookupAppLocalizations(locale));
  }

  @override
  bool isSupported(Locale locale) =>
      <String>['en', 'hi', 'kn'].contains(locale.languageCode);

  @override
  bool shouldReload(_AppLocalizationsDelegate old) => false;
}

AppLocalizations lookupAppLocalizations(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'en':
      return AppLocalizationsEn();
    case 'hi':
      return AppLocalizationsHi();
    case 'kn':
      return AppLocalizationsKn();
  }

  throw FlutterError(
      'AppLocalizations.delegate failed to load unsupported locale "$locale". This is likely '
      'an issue with the localizations generation tool. Please file an issue '
      'on GitHub with a reproducible sample app and the gen-l10n configuration '
      'that was used.');
}
