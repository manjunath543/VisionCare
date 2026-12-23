import 'package:flutter/material.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';
import 'package:provider/provider.dart';

import '../providers/locale_provider.dart';
import '../theme/app_theme.dart';

class LanguageScreen extends StatelessWidget {
  const LanguageScreen({super.key});

  static const routeName = '/language';

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final localeProvider = context.watch<LocaleProvider>();
    final current = localeProvider.locale.languageCode;

    final options = <({String code, String label})>[
      (code: 'en', label: l10n.languageEnglish),
      (code: 'kn', label: l10n.languageKannada),
      (code: 'hi', label: l10n.languageHindi),
    ];

    return Scaffold(
      appBar: AppBar(title: Text(l10n.language)),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(
            l10n.language,
            style: const TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.w700,
              color: AppTheme.navy,
            ),
          ),
          const SizedBox(height: 12),
          ...options.map((option) {
            final selected = current == option.code;
            return Card(
              margin: const EdgeInsets.only(bottom: 10),
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(14),
                side: BorderSide(
                  color: selected ? AppTheme.teal : Colors.transparent,
                  width: 1.5,
                ),
              ),
              child: ListTile(
                title: Text(
                  option.label,
                  style: TextStyle(
                    fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                    fontSize: 17,
                    color: AppTheme.navy,
                  ),
                ),
                trailing: selected
                    ? const Icon(Icons.check_circle, color: AppTheme.teal)
                    : const Icon(Icons.circle_outlined, color: AppTheme.muted),
                onTap: () async {
                  await localeProvider.setLocale(Locale(option.code));
                  if (!context.mounted) return;
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(content: Text(AppLocalizations.of(context).languageSaved)),
                  );
                },
              ),
            );
          }),
        ],
      ),
    );
  }
}
