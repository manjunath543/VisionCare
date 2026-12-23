// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Hindi (`hi`).
class AppLocalizationsHi extends AppLocalizations {
  AppLocalizationsHi([String locale = 'hi']) : super(locale);

  @override
  String get appTitle => 'विजनकेयर मरीज़';

  @override
  String get patientPortal => 'मरीज़ पोर्टल';

  @override
  String get welcomeBack => 'वापसी पर स्वागत है';

  @override
  String get signInSubtitle =>
      'अपनी रेटिना स्क्रीनिंग रिपोर्ट देखने के लिए साइन इन करें।';

  @override
  String get email => 'ईमेल';

  @override
  String get password => 'पासवर्ड';

  @override
  String get emailRequired => 'ईमेल आवश्यक है';

  @override
  String get passwordRequired => 'पासवर्ड आवश्यक है';

  @override
  String get signIn => 'साइन इन';

  @override
  String get signingIn => 'साइन इन हो रहा है…';

  @override
  String get createPatientAccount => 'मरीज़ खाता बनाएँ';

  @override
  String get register => 'पंजीकरण';

  @override
  String get registerSubtitle =>
      'स्क्रीनिंग रिपोर्ट देखने के लिए अपना मरीज़ खाता बनाएँ।';

  @override
  String get fullName => 'पूरा नाम';

  @override
  String get nameRequired => 'नाम आवश्यक है';

  @override
  String get passwordMinChars => 'पासवर्ड (न्यूनतम 8 अक्षर)';

  @override
  String get passwordMinLength => 'पासवर्ड कम से कम 8 अक्षर का होना चाहिए';

  @override
  String get ageOptional => 'उम्र (वैकल्पिक)';

  @override
  String get age => 'उम्र';

  @override
  String get gender => 'लिंग';

  @override
  String get female => 'महिला';

  @override
  String get male => 'पुरुष';

  @override
  String get other => 'अन्य';

  @override
  String get creatingAccount => 'खाता बनाया जा रहा है…';

  @override
  String get phone => 'फ़ोन';

  @override
  String get patientId => 'मरीज़ आईडी';

  @override
  String get home => 'होम';

  @override
  String get dashboard => 'डैशबोर्ड';

  @override
  String get welcome => 'स्वागत';

  @override
  String get hello => 'नमस्ते,';

  @override
  String get patient => 'मरीज़';

  @override
  String get dashboardBlurb =>
      'आपके रेटिना स्क्रीनिंग परिणामों की समीक्षा क्लिनिक स्टाफ सर्वर पर RetinaSense AI से करता है।';

  @override
  String get reports => 'रिपोर्ट';

  @override
  String get myReports => 'मेरी रिपोर्ट';

  @override
  String get reportDetails => 'रिपोर्ट विवरण';

  @override
  String get appointments => 'अपॉइंटमेंट';

  @override
  String get notifications => 'सूचनाएँ';

  @override
  String get precautions => 'सावधानियाँ';

  @override
  String get profile => 'प्रोफ़ाइल';

  @override
  String get settings => 'सेटिंग्स';

  @override
  String get language => 'भाषा';

  @override
  String get logout => 'लॉग आउट';

  @override
  String get refresh => 'रिफ़्रेश';

  @override
  String get loadingDashboard => 'आपका डैशबोर्ड लोड हो रहा है…';

  @override
  String get loadingReports => 'रिपोर्ट लोड हो रही हैं…';

  @override
  String get loadingReport => 'रिपोर्ट लोड हो रही है…';

  @override
  String get loadingNotifications => 'सूचनाएँ लोड हो रही हैं…';

  @override
  String get loadingAppointments => 'अपॉइंटमेंट लोड हो रहे हैं…';

  @override
  String get unreadNotifications => 'अपठित सूचनाएँ';

  @override
  String get latestReport => 'नवीनतम रिपोर्ट';

  @override
  String get allReports => 'सभी रिपोर्ट';

  @override
  String get noReportsYet => 'अभी कोई रिपोर्ट नहीं';

  @override
  String get noReportsHint =>
      'क्लिनिक रेटिना स्कैन अपलोड और विश्लेषण करने के बाद रिपोर्ट यहाँ दिखेगी।';

  @override
  String get noReportsAvailable => 'अभी कोई स्क्रीनिंग रिपोर्ट उपलब्ध नहीं है।';

  @override
  String get noNotifications => 'अभी कोई सूचना नहीं।';

  @override
  String get noAppointments =>
      'कोई अपॉइंटमेंट निर्धारित नहीं। बुकिंग के लिए अपने क्लिनिक से संपर्क करें।';

  @override
  String confidencePercent(String value) {
    return '$value% विश्वास';
  }

  @override
  String get viewPredictionPdf => 'पूर्वानुमान और PDF देखें';

  @override
  String get quickAccess => 'त्वरित पहुँच';

  @override
  String get myReportsSubtitle => 'सभी स्क्रीनिंग PDF देखें';

  @override
  String get appointmentsSubtitle => 'आगामी क्लिनिक विज़िट';

  @override
  String get notificationsSubtitle => 'आपके क्लिनिक के संदेश';

  @override
  String get precautionsSubtitle => 'आँखों की देखभाल मार्गदर्शन';

  @override
  String get profileSubtitle => 'आपके खाते का विवरण';

  @override
  String get prediction => 'पूर्वानुमान';

  @override
  String get confidence => 'विश्वास';

  @override
  String get recommendation => 'सिफ़ारिश';

  @override
  String get date => 'तारीख';

  @override
  String get viewReport => 'रिपोर्ट देखें';

  @override
  String get downloadReport => 'रिपोर्ट डाउनलोड';

  @override
  String get viewPdfReport => 'PDF रिपोर्ट देखें';

  @override
  String get openingPdf => 'PDF खोला जा रहा है…';

  @override
  String get viewPrecautions => 'सावधानियाँ देखें';

  @override
  String get classProbabilities => 'वर्ग संभावनाएँ';

  @override
  String get reportNotFound => 'रिपोर्ट नहीं मिली';

  @override
  String get diseaseNormal => 'सामान्य';

  @override
  String get diseaseDiabeticRetinopathy => 'डायबिटिक रेटिनोपैथी';

  @override
  String get diseaseGlaucoma => 'ग्लूकोमा';

  @override
  String get diseaseCataract => 'मोतियाबिंद';

  @override
  String get diseaseAmd => 'एएमडी';

  @override
  String get reportReady => 'रिपोर्ट तैयार';

  @override
  String get reportReadyTitle => 'विजनकेयर रिपोर्ट तैयार';

  @override
  String get reportReadyBody =>
      'आपकी रेटिना स्क्रीनिंग रिपोर्ट तैयार है। देखने के लिए विजनकेयर ऐप खोलें।';

  @override
  String get appointmentScheduled => 'अपॉइंटमेंट निर्धारित';

  @override
  String get appointmentCancelled => 'अपॉइंटमेंट रद्द';

  @override
  String get clinicVisit => 'क्लिनिक विज़िट';

  @override
  String get doctorName => 'डॉक्टर';

  @override
  String get reason => 'कारण';

  @override
  String get appointmentCompleted => 'पूर्ण';

  @override
  String get appointmentTimeLabel => 'समय';

  @override
  String get appointmentDateLabel => 'तारीख';

  @override
  String get markRead => 'पढ़ें';

  @override
  String get eyeHealthGuidance => 'आँख स्वास्थ्य मार्गदर्शन';

  @override
  String basedOn(String disease) {
    return 'आधार: $disease';
  }

  @override
  String get medicalDisclaimer =>
      'ये सावधानियाँ सामान्य शैक्षिक मार्गदर्शन हैं। हमेशा अपने नेत्र विशेषज्ञ के निर्देशों का पालन करें। विजनकेयर स्क्रीनिंग परिणाम चिकित्सकीय समीक्षा में सहायक हैं और अंतिम निदान नहीं हैं।';

  @override
  String get languageEnglish => 'English';

  @override
  String get languageKannada => 'ಕನ್ನಡ';

  @override
  String get languageHindi => 'हिन्दी';

  @override
  String get languageSaved => 'भाषा अपडेट हो गई';

  @override
  String get patientsOnly => 'यह ऐप केवल मरीज़ खातों के लिए है।';

  @override
  String get tipNormal1 =>
      'हर 1–2 वर्ष में नियमित व्यापक नेत्र परीक्षण जारी रखें।';

  @override
  String get tipNormal2 => 'बाहर धूप के चश्मे से आँखों को UV से बचाएँ।';

  @override
  String get tipNormal3 => 'स्वस्थ रक्तचाप और रक्त शर्करा स्तर बनाए रखें।';

  @override
  String get tipNormal4 =>
      'धूम्रपान से बचें — इससे दीर्घकालिक नेत्र रोग का जोखिम बढ़ता है।';

  @override
  String get tipDr1 =>
      'वर्ष में कम से कम एक बार डाइलेटेड नेत्र परीक्षण करवाएँ।';

  @override
  String get tipDr2 =>
      'रक्त ग्लूकोज़, रक्तचाप और कोलेस्ट्रॉल नियंत्रण में रखें।';

  @override
  String get tipDr3 =>
      'अचानक दृष्टि परिवर्तन, फ्लोटर्स या धुंधली दृष्टि तुरंत बताएँ।';

  @override
  String get tipDr4 =>
      'अपने एंडोक्रिनोलॉजिस्ट और नेत्र चिकित्सक की योजना का पालन करें।';

  @override
  String get tipGlaucoma1 =>
      'निर्धारित आई ड्रॉप्स ठीक निर्देशानुसार उपयोग करें।';

  @override
  String get tipGlaucoma2 =>
      'सभी दबाव जाँच और दृष्टि क्षेत्र परीक्षणों में उपस्थित रहें।';

  @override
  String get tipGlaucoma3 =>
      'बिना चिकित्सकीय सलाह आँख के दबाव बढ़ाने वाली गतिविधियाँ न करें।';

  @override
  String get tipGlaucoma4 =>
      'परिवार को बताएँ — ग्लूकोमा परिवार में हो सकता है।';

  @override
  String get tipCataract1 =>
      'पढ़ने और पास के काम के लिए तेज़ रोशनी का उपयोग करें।';

  @override
  String get tipCataract2 => 'तेज़ धूप में एंटी-ग्लेयर धूप का चश्मा पहनें।';

  @override
  String get tipCataract3 =>
      'जब दृष्टि दैनिक कार्यों को प्रभावित करे तो सर्जरी विकल्पों पर चर्चा करें।';

  @override
  String get tipCataract4 => 'यदि चमक या धुंध असुरक्षित हो तो गाड़ी न चलाएँ।';

  @override
  String get tipAmd1 => 'AREDS2 सप्लीमेंट केवल डॉक्टर की सलाह पर लें।';

  @override
  String get tipAmd2 =>
      'केंद्रीय दृष्टि बदलावों की निगरानी के लिए साप्ताहिक एम्सलर ग्रिड उपयोग करें।';

  @override
  String get tipAmd3 =>
      'पत्तेदार सब्जियाँ, मछली और रंगीन सब्जियाँ नियमित खाएँ।';

  @override
  String get tipAmd4 => 'अचानक केंद्रीय दृष्टि हानि पर तुरंत चिकित्सा लें।';

  @override
  String get tipGeneric1 =>
      'अपने नेत्र चिकित्सक की व्यक्तिगत सलाह का पालन करें।';

  @override
  String get tipGeneric2 => 'सभी निर्धारित फॉलो-अप अपॉइंटमेंट में जाएँ।';

  @override
  String get tipGeneric3 =>
      'किसी भी अचानक दृष्टि बदलाव को तुरंत क्लिनिक को बताएँ।';
}
