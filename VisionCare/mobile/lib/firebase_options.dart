// Generated from Firebase project vision-project-fedc3 (google-services.json).

import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart'
    show defaultTargetPlatform, kIsWeb, TargetPlatform;

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) {
      throw UnsupportedError('VisionCare patient app does not target web.');
    }
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return android;
      case TargetPlatform.iOS:
        return ios;
      default:
        throw UnsupportedError(
          'DefaultFirebaseOptions are not supported for this platform.',
        );
    }
  }

  static const FirebaseOptions android = FirebaseOptions(
    apiKey: 'AIzaSyDx5IyG9g-uDDH2yUUnNChST7Sxr3PKBUI',
    appId: '1:410605003813:android:46c96bc1f6435141144bcc',
    messagingSenderId: '410605003813',
    projectId: 'vision-project-fedc3',
    storageBucket: 'vision-project-fedc3.firebasestorage.app',
  );

  static const FirebaseOptions ios = FirebaseOptions(
    apiKey: 'AIzaSyDx5IyG9g-uDDH2yUUnNChST7Sxr3PKBUI',
    appId: '1:410605003813:android:46c96bc1f6435141144bcc',
    messagingSenderId: '410605003813',
    projectId: 'vision-project-fedc3',
    storageBucket: 'vision-project-fedc3.firebasestorage.app',
    iosBundleId: 'com.visioncare.visioncarePatient',
  );
}
