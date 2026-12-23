import 'package:flutter/material.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';
import 'package:intl/intl.dart';
import 'package:provider/provider.dart';

import '../l10n/disease_labels.dart';
import '../models/report_model.dart';
import '../providers/auth_provider.dart';
import '../services/api_service.dart';
import '../theme/app_theme.dart';
import '../widgets/common_widgets.dart';
import 'precautions_screen.dart';

class ReportDetailScreen extends StatefulWidget {
  const ReportDetailScreen({super.key});

  static const routeName = '/report-detail';

  @override
  State<ReportDetailScreen> createState() => _ReportDetailScreenState();
}

class _ReportDetailScreenState extends State<ReportDetailScreen> {
  bool _loading = true;
  bool _pdfBusy = false;
  String? _error;
  ReportModel? _report;
  int? _reportId;
  String? _imageUrl;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final id = ModalRoute.of(context)?.settings.arguments as int?;
    if (id != null && id != _reportId) {
      _reportId = id;
      _load(id);
    }
  }

  Future<void> _load(int id) async {
    setState(() {
      _loading = true;
      _error = null;
      _report = null;
      _imageUrl = null;
    });
    try {
      final api = context.read<AuthProvider>().api;
      final report = await api.fetchReport(id);
      final authedImage = await api.authenticatedMediaUrl(report.retinalImage);
      setState(() {
        _report = report;
        _imageUrl = authedImage;
      });
    } on ApiException catch (e) {
      setState(() => _error = e.message);
    } catch (e) {
      setState(() => _error = e.toString());
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  Future<void> _openPdf() async {
    final report = _report;
    if (report == null) return;
    setState(() => _pdfBusy = true);
    try {
      await context.read<AuthProvider>().api.downloadAndOpenReportPdf(report.id);
    } on ApiException catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.toString())));
      }
    } finally {
      if (mounted) setState(() => _pdfBusy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final report = _report;
    final dateFmt = DateFormat.yMMMd(Localizations.localeOf(context).toString()).add_Hm();

    return Scaffold(
      appBar: AppBar(title: Text(l10n.reportDetails)),
      body: _loading
          ? LoadingView(message: l10n.loadingReport)
          : _error != null
              ? Center(
                  child: Padding(
                    padding: const EdgeInsets.all(24),
                    child: ErrorBanner(message: _error!),
                  ),
                )
              : report == null
                  ? Center(child: Text(l10n.reportNotFound))
                  : ListView(
                      padding: const EdgeInsets.all(16),
                      children: [
                        if (_imageUrl != null && _imageUrl!.isNotEmpty)
                          ClipRRect(
                            borderRadius: BorderRadius.circular(16),
                            child: Image.network(
                              _imageUrl!,
                              height: 200,
                              width: double.infinity,
                              fit: BoxFit.cover,
                              errorBuilder: (_, __, ___) => Container(
                                height: 160,
                                color: AppTheme.navyDark,
                                child: const Center(
                                  child: Icon(Icons.image_not_supported, color: Colors.white54),
                                ),
                              ),
                            ),
                          ),
                        const SizedBox(height: 16),
                        Card(
                          child: Padding(
                            padding: const EdgeInsets.all(16),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Container(
                                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                                  decoration: BoxDecoration(
                                    color: diseaseColor(report.prediction).withValues(alpha: 0.12),
                                    borderRadius: BorderRadius.circular(999),
                                  ),
                                  child: Text(
                                    localizeDisease(context, report.prediction),
                                    style: TextStyle(
                                      color: diseaseColor(report.prediction),
                                      fontWeight: FontWeight.w700,
                                    ),
                                  ),
                                ),
                                const SizedBox(height: 12),
                                Text(
                                  l10n.confidencePercent(report.confidence.toStringAsFixed(1)),
                                  style: const TextStyle(
                                    fontSize: 28,
                                    fontWeight: FontWeight.w700,
                                    color: AppTheme.navy,
                                  ),
                                ),
                                const SizedBox(height: 6),
                                Text(
                                  dateFmt.format(report.date),
                                  style: const TextStyle(color: AppTheme.muted),
                                ),
                                const SizedBox(height: 12),
                                Text(
                                  l10n.recommendation,
                                  style: const TextStyle(
                                    fontWeight: FontWeight.w600,
                                    color: AppTheme.navy,
                                  ),
                                ),
                                const SizedBox(height: 4),
                                Text(report.summary, style: const TextStyle(height: 1.5)),
                              ],
                            ),
                          ),
                        ),
                        const SizedBox(height: 16),
                        SectionHeader(title: l10n.classProbabilities),
                        const SizedBox(height: 8),
                        Card(
                          child: Padding(
                            padding: const EdgeInsets.all(16),
                            child: Column(
                              children: report.probabilities.sortedEntries().map((entry) {
                                return Padding(
                                  padding: const EdgeInsets.only(bottom: 10),
                                  child: Column(
                                    crossAxisAlignment: CrossAxisAlignment.start,
                                    children: [
                                      Row(
                                        children: [
                                          Expanded(
                                            child: Text(localizeDisease(context, entry.key)),
                                          ),
                                          Text('${entry.value.toStringAsFixed(1)}%'),
                                        ],
                                      ),
                                      const SizedBox(height: 4),
                                      LinearProgressIndicator(
                                        value: entry.value / 100,
                                        minHeight: 8,
                                        borderRadius: BorderRadius.circular(99),
                                        backgroundColor: Colors.grey.shade200,
                                        color: diseaseColor(entry.key),
                                      ),
                                    ],
                                  ),
                                );
                              }).toList(),
                            ),
                          ),
                        ),
                        const SizedBox(height: 16),
                        ElevatedButton.icon(
                          onPressed: _pdfBusy ? null : _openPdf,
                          icon: _pdfBusy
                              ? const SizedBox(
                                  width: 18,
                                  height: 18,
                                  child: CircularProgressIndicator(strokeWidth: 2, color: Colors.white),
                                )
                              : const Icon(Icons.picture_as_pdf_outlined),
                          label: Text(_pdfBusy ? l10n.openingPdf : l10n.viewPdfReport),
                        ),
                        const SizedBox(height: 10),
                        OutlinedButton.icon(
                          onPressed: () => Navigator.pushNamed(
                            context,
                            PrecautionsScreen.routeName,
                            arguments: report.prediction,
                          ),
                          icon: const Icon(Icons.health_and_safety_outlined),
                          label: Text(l10n.viewPrecautions),
                        ),
                      ],
                    ),
    );
  }
}
