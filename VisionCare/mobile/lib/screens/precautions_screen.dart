import 'package:flutter/material.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';

import '../l10n/disease_labels.dart';
import '../theme/app_theme.dart';
import '../widgets/common_widgets.dart';

class PrecautionsScreen extends StatelessWidget {
  const PrecautionsScreen({super.key});

  static const routeName = '/precautions';

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final disease = ModalRoute.of(context)?.settings.arguments as String?;
    final tips = localizedPrecautionTips(context, disease);
    final diseaseLabel = disease == null || disease.isEmpty
        ? null
        : localizeDisease(context, disease);

    return Scaffold(
      appBar: AppBar(title: Text(l10n.precautions)),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    l10n.eyeHealthGuidance,
                    style: const TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.w700,
                      color: AppTheme.navy,
                    ),
                  ),
                  const SizedBox(height: 8),
                  if (diseaseLabel != null)
                    Container(
                      margin: const EdgeInsets.only(bottom: 10),
                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                      decoration: BoxDecoration(
                        color: diseaseColor(disease!).withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(999),
                      ),
                      child: Text(
                        l10n.basedOn(diseaseLabel),
                        style: TextStyle(
                          color: diseaseColor(disease),
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ),
                  Text(
                    l10n.medicalDisclaimer,
                    style: const TextStyle(color: AppTheme.muted, fontSize: 13),
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 12),
          ...tips.map(
            (tip) => Card(
              margin: const EdgeInsets.only(bottom: 10),
              child: ListTile(
                leading: const Icon(Icons.check_circle_outline, color: AppTheme.teal),
                title: Text(tip),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
