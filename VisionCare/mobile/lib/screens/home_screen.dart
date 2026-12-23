import 'package:flutter/material.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';
import 'package:intl/intl.dart';
import 'package:provider/provider.dart';

import '../l10n/disease_labels.dart';
import '../models/appointment_model.dart';
import '../models/notification_model.dart';
import '../models/report_model.dart';
import '../providers/auth_provider.dart';
import '../services/api_service.dart';
import '../theme/app_theme.dart';
import '../widgets/common_widgets.dart';
import 'notifications_screen.dart';
import 'precautions_screen.dart';
import 'profile_screen.dart';
import 'report_detail_screen.dart';
import 'reports_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  static const routeName = '/home';

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  bool _loading = true;
  String? _error;
  List<ReportModel> _reports = [];
  int _appointmentCount = 0;
  int _unreadNotifications = 0;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() {
      _loading = true;
      _error = null;
    });
    final api = context.read<AuthProvider>().api;
    try {
      final results = await Future.wait([
        api.fetchMyReports(),
        api.fetchMyAppointments(),
        api.fetchMyNotifications(),
      ]);
      final reports = results[0] as List<ReportModel>;
      final appointments = results[1] as List<AppointmentModel>;
      final notifications = results[2] as List<NotificationModel>;
      setState(() {
        _reports = reports;
        _appointmentCount = appointments.length;
        _unreadNotifications = notifications.where((n) => !n.isRead).length;
      });
    } on ApiException catch (e) {
      setState(() => _error = e.message);
    } catch (e) {
      setState(() => _error = e.toString());
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  ReportModel? get _latestReport => _reports.isNotEmpty ? _reports.first : null;

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final auth = context.watch<AuthProvider>();
    final patient = auth.patient;
    final latest = _latestReport;
    final dateFmt = DateFormat.yMMMd(Localizations.localeOf(context).toString()).add_Hm();

    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.dashboard),
        actions: [
          IconButton(
            tooltip: l10n.refresh,
            onPressed: _loading ? null : _load,
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: _loading
          ? LoadingView(message: l10n.loadingDashboard)
          : RefreshIndicator(
              onRefresh: _load,
              child: ListView(
                padding: const EdgeInsets.all(16),
                children: [
                  if (_error != null) ErrorBanner(message: _error!),
                  Card(
                    child: Container(
                      width: double.infinity,
                      padding: const EdgeInsets.all(20),
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(16),
                        gradient: const LinearGradient(
                          colors: [AppTheme.navy, Color(0xFF164A7A)],
                        ),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(l10n.hello, style: const TextStyle(color: Colors.white70)),
                          Text(
                            patient?.name ?? auth.user?.fullName ?? l10n.patient,
                            style: const TextStyle(
                              color: Colors.white,
                              fontSize: 24,
                              fontWeight: FontWeight.w700,
                            ),
                          ),
                          const SizedBox(height: 6),
                          Text(
                            patient?.patientCode ?? '',
                            style: const TextStyle(color: Colors.white70),
                          ),
                          const SizedBox(height: 8),
                          Text(
                            l10n.dashboardBlurb,
                            style: const TextStyle(color: Colors.white70, fontSize: 13),
                          ),
                        ],
                      ),
                    ),
                  ),
                  const SizedBox(height: 16),
                  Row(
                    children: [
                      Expanded(
                        child: StatTile(
                          icon: Icons.description_outlined,
                          label: l10n.reports,
                          value: '${_reports.length}',
                          color: AppTheme.teal,
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: StatTile(
                          icon: Icons.event_outlined,
                          label: l10n.appointments,
                          value: '$_appointmentCount',
                          color: AppTheme.navy,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 12),
                  StatTile(
                    icon: Icons.notifications_outlined,
                    label: l10n.unreadNotifications,
                    value: '$_unreadNotifications',
                    color: AppTheme.warn,
                  ),
                  const SizedBox(height: 20),
                  SectionHeader(
                    title: l10n.latestReport,
                    actionLabel: _reports.isNotEmpty ? l10n.allReports : null,
                    onAction: _reports.isNotEmpty
                        ? () => Navigator.pushNamed(context, ReportsScreen.routeName)
                        : null,
                  ),
                  const SizedBox(height: 8),
                  if (latest == null)
                    Card(
                      child: Padding(
                        padding: const EdgeInsets.all(20),
                        child: Column(
                          children: [
                            Icon(Icons.biotech_outlined, size: 40, color: Colors.grey.shade400),
                            const SizedBox(height: 10),
                            Text(
                              l10n.noReportsYet,
                              style: const TextStyle(
                                color: AppTheme.navy,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                            const SizedBox(height: 6),
                            Text(
                              l10n.noReportsHint,
                              textAlign: TextAlign.center,
                              style: const TextStyle(color: AppTheme.muted, fontSize: 13),
                            ),
                          ],
                        ),
                      ),
                    )
                  else
                    Card(
                      child: InkWell(
                        borderRadius: BorderRadius.circular(16),
                        onTap: () => Navigator.pushNamed(
                          context,
                          ReportDetailScreen.routeName,
                          arguments: latest.id,
                        ),
                        child: Padding(
                          padding: const EdgeInsets.all(16),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Row(
                                children: [
                                  Container(
                                    padding: const EdgeInsets.symmetric(
                                      horizontal: 10,
                                      vertical: 4,
                                    ),
                                    decoration: BoxDecoration(
                                      color: diseaseColor(latest.prediction).withValues(alpha: 0.12),
                                      borderRadius: BorderRadius.circular(999),
                                    ),
                                    child: Text(
                                      localizeDisease(context, latest.prediction),
                                      style: TextStyle(
                                        color: diseaseColor(latest.prediction),
                                        fontWeight: FontWeight.w600,
                                        fontSize: 12,
                                      ),
                                    ),
                                  ),
                                  const Spacer(),
                                  Text(
                                    dateFmt.format(latest.date),
                                    style: const TextStyle(color: AppTheme.muted, fontSize: 12),
                                  ),
                                ],
                              ),
                              const SizedBox(height: 14),
                              Text(
                                l10n.confidencePercent(latest.confidence.toStringAsFixed(1)),
                                style: const TextStyle(
                                  fontSize: 22,
                                  fontWeight: FontWeight.w700,
                                  color: AppTheme.navy,
                                ),
                              ),
                              const SizedBox(height: 8),
                              Text(
                                latest.summary,
                                maxLines: 3,
                                overflow: TextOverflow.ellipsis,
                                style: const TextStyle(color: AppTheme.muted, fontSize: 13),
                              ),
                              const SizedBox(height: 12),
                              Row(
                                children: [
                                  Text(
                                    l10n.viewPredictionPdf,
                                    style: const TextStyle(
                                      color: AppTheme.teal,
                                      fontWeight: FontWeight.w600,
                                    ),
                                  ),
                                  const SizedBox(width: 4),
                                  const Icon(Icons.arrow_forward, size: 16, color: AppTheme.teal),
                                ],
                              ),
                            ],
                          ),
                        ),
                      ),
                    ),
                  const SizedBox(height: 20),
                  SectionHeader(title: l10n.quickAccess),
                  const SizedBox(height: 8),
                  _QuickTile(
                    icon: Icons.folder_open_outlined,
                    label: l10n.myReports,
                    subtitle: l10n.myReportsSubtitle,
                    onTap: () => Navigator.pushNamed(context, ReportsScreen.routeName),
                  ),
                  _QuickTile(
                    icon: Icons.event_available_outlined,
                    label: l10n.appointments,
                    subtitle: l10n.appointmentsSubtitle,
                    onTap: () => Navigator.pushNamed(context, AppointmentsScreen.routeName),
                  ),
                  _QuickTile(
                    icon: Icons.notifications_active_outlined,
                    label: l10n.notifications,
                    subtitle: l10n.notificationsSubtitle,
                    onTap: () => Navigator.pushNamed(context, NotificationsScreen.routeName),
                  ),
                  _QuickTile(
                    icon: Icons.health_and_safety_outlined,
                    label: l10n.precautions,
                    subtitle: l10n.precautionsSubtitle,
                    onTap: () => Navigator.pushNamed(
                      context,
                      PrecautionsScreen.routeName,
                      arguments: latest?.prediction,
                    ),
                  ),
                  _QuickTile(
                    icon: Icons.person_outline,
                    label: l10n.profile,
                    subtitle: l10n.profileSubtitle,
                    onTap: () => Navigator.pushNamed(context, ProfileScreen.routeName),
                  ),
                ],
              ),
            ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: 0,
        onDestinationSelected: (index) {
          switch (index) {
            case 0:
              break;
            case 1:
              Navigator.pushNamed(context, ReportsScreen.routeName);
            case 2:
              Navigator.pushNamed(context, ProfileScreen.routeName);
          }
        },
        destinations: [
          NavigationDestination(icon: const Icon(Icons.home_outlined), label: l10n.home),
          NavigationDestination(icon: const Icon(Icons.description_outlined), label: l10n.reports),
          NavigationDestination(icon: const Icon(Icons.person_outline), label: l10n.profile),
        ],
      ),
    );
  }
}

class _QuickTile extends StatelessWidget {
  const _QuickTile({
    required this.icon,
    required this.label,
    required this.subtitle,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final String subtitle;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.only(bottom: 10),
      child: ListTile(
        leading: Container(
          width: 42,
          height: 42,
          decoration: BoxDecoration(
            color: AppTheme.tealLight,
            borderRadius: BorderRadius.circular(12),
          ),
          child: Icon(icon, color: AppTheme.teal),
        ),
        title: Text(label, style: const TextStyle(fontWeight: FontWeight.w600)),
        subtitle: Text(subtitle, style: const TextStyle(fontSize: 12)),
        trailing: const Icon(Icons.chevron_right),
        onTap: onTap,
      ),
    );
  }
}
