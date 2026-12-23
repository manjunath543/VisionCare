import 'package:flutter/widgets.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';

/// Maps backend English disease labels to localized display text.
String localizeDisease(BuildContext context, String? raw) {
  final l10n = AppLocalizations.of(context);
  if (raw == null || raw.trim().isEmpty) return l10n.diseaseNormal;
  final key = raw.toLowerCase();
  if (key.contains('diabetic')) return l10n.diseaseDiabeticRetinopathy;
  if (key.contains('glaucoma')) return l10n.diseaseGlaucoma;
  if (key.contains('cataract')) return l10n.diseaseCataract;
  if (key.contains('amd') || key.contains('macular')) return l10n.diseaseAmd;
  if (key.contains('normal')) return l10n.diseaseNormal;
  return raw;
}

List<String> localizedPrecautionTips(BuildContext context, String? disease) {
  final l10n = AppLocalizations.of(context);
  final key = (disease ?? '').toLowerCase();
  if (key.contains('diabetic')) {
    return [l10n.tipDr1, l10n.tipDr2, l10n.tipDr3, l10n.tipDr4];
  }
  if (key.contains('glaucoma')) {
    return [l10n.tipGlaucoma1, l10n.tipGlaucoma2, l10n.tipGlaucoma3, l10n.tipGlaucoma4];
  }
  if (key.contains('cataract')) {
    return [l10n.tipCataract1, l10n.tipCataract2, l10n.tipCataract3, l10n.tipCataract4];
  }
  if (key.contains('amd') || key.contains('macular')) {
    return [l10n.tipAmd1, l10n.tipAmd2, l10n.tipAmd3, l10n.tipAmd4];
  }
  if (key.contains('normal') || key.isEmpty) {
    return [l10n.tipNormal1, l10n.tipNormal2, l10n.tipNormal3, l10n.tipNormal4];
  }
  return [l10n.tipGeneric1, l10n.tipGeneric2, l10n.tipGeneric3];
}

/// Optional future hook: preferred report language for multilingual PDFs.
/// Backend currently returns English PDFs; pass this when PDF i18n is added.
String preferredReportLanguageCode(BuildContext context) {
  return Localizations.localeOf(context).languageCode;
}
