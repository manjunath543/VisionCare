import 'package:flutter/material.dart';

import '../services/storage_service.dart';

class LocaleProvider extends ChangeNotifier {
  LocaleProvider({StorageService? storage}) : _storage = storage ?? StorageService();

  final StorageService _storage;

  Locale _locale = const Locale('en');
  bool _ready = false;

  Locale get locale => _locale;
  bool get ready => _ready;

  static const supportedLocales = <Locale>[
    Locale('en'),
    Locale('kn'),
    Locale('hi'),
  ];

  Future<void> load() async {
    final code = await _storage.readLocaleCode();
    if (code != null && code.isNotEmpty) {
      _locale = Locale(code);
    }
    _ready = true;
    notifyListeners();
  }

  Future<void> setLocale(Locale locale) async {
    if (!supportedLocales.any((l) => l.languageCode == locale.languageCode)) {
      return;
    }
    _locale = Locale(locale.languageCode);
    await _storage.saveLocaleCode(locale.languageCode);
    notifyListeners();
  }
}
