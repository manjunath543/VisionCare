import 'package:flutter/material.dart';
import 'package:visioncare_patient/l10n/app_localizations.dart';
import 'package:intl/intl.dart';
import 'package:provider/provider.dart';

import '../models/appointment_model.dart';
import '../models/notification_model.dart';
import '../providers/auth_provider.dart';
import '../services/api_service.dart';
import '../theme/app_theme.dart';
import '../widgets/common_widgets.dart';
import 'report_detail_screen.dart';
import 'reports_screen.dart';

class NotificationsScreen extends StatefulWidget {
  const NotificationsScreen({super.key});

  static const routeName = '/notifications';

  @override
  State<NotificationsScreen> createState() => _NotificationsScreenState();
}

class _NotificationsScreenState extends State<NotificationsScreen> {
  bool _loading = true;
  String? _error;
  List<NotificationModel> _items = [];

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
    try {
      final items = await context.read<AuthProvider>().api.fetchMyNotifications();
      setState(() => _items = items);
    } on ApiException catch (e) {
      setState(() => _error = e.message);
    } catch (e) {
      setState(() => _error = e.toString());
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  Future<void> _open(NotificationModel item) async {
    await _markRead(item);
    if (!mounted) return;
    if (item.notificationType == 'report_ready') {
      if (item.reportId != null && item.reportId! > 0) {
        Navigator.pushNamed(
          context,
          ReportDetailScreen.routeName,
          arguments: item.reportId,
        );
      } else {
        Navigator.pushNamed(context, ReportsScreen.routeName);
      }
    }
  }

  Future<void> _markRead(NotificationModel item) async {
    if (item.isRead) return;
    await context.read<AuthProvider>().api.markNotificationRead(item.id);
    await _load();
  }

  String _displayTitle(AppLocalizations l10n, NotificationModel item) {
    if (item.notificationType == 'report_ready' ||
        item.title.toLowerCase().contains('report ready')) {
      return l10n.reportReadyTitle;
    }
    return item.title;
  }

  String _displayMessage(AppLocalizations l10n, NotificationModel item) {
    if (item.notificationType == 'report_ready' ||
        item.title.toLowerCase().contains('report ready')) {
      return l10n.reportReadyBody;
    }
    return item.message;
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final dateFmt = DateFormat.yMMMd(Localizations.localeOf(context).toString()).add_Hm();

    return Scaffold(
      appBar: AppBar(title: Text(l10n.notifications)),
      body: _loading
          ? LoadingView(message: l10n.loadingNotifications)
          : RefreshIndicator(
              onRefresh: _load,
              child: ListView(
                padding: const EdgeInsets.all(16),
                children: [
                  if (_error != null) ErrorBanner(message: _error!),
                  if (_items.isEmpty && _error == null)
                    Padding(
                      padding: const EdgeInsets.all(24),
                      child: Text(
                        l10n.noNotifications,
                        textAlign: TextAlign.center,
                        style: const TextStyle(color: AppTheme.muted),
                      ),
                    ),
                  ..._items.map(
                    (item) => Card(
                      margin: const EdgeInsets.only(bottom: 10),
                      color: item.isRead ? null : AppTheme.tealLight.withValues(alpha: 0.35),
                      child: ListTile(
                        title: Text(
                          _displayTitle(l10n, item),
                          style: const TextStyle(fontWeight: FontWeight.w600),
                        ),
                        subtitle: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const SizedBox(height: 4),
                            Text(_displayMessage(l10n, item)),
                            const SizedBox(height: 6),
                            Text(dateFmt.format(item.createdAt), style: const TextStyle(fontSize: 12)),
                          ],
                        ),
                        trailing: item.isRead
                            ? const Icon(Icons.done_all, color: AppTheme.muted, size: 20)
                            : TextButton(
                                onPressed: () => _markRead(item),
                                child: Text(l10n.markRead),
                              ),
                        onTap: () => _open(item),
                      ),
                    ),
                  ),
                ],
              ),
            ),
    );
  }
}

class AppointmentsScreen extends StatefulWidget {
  const AppointmentsScreen({super.key});

  static const routeName = '/appointments';

  @override
  State<AppointmentsScreen> createState() => _AppointmentsScreenState();
}

class _AppointmentsScreenState extends State<AppointmentsScreen> {
  bool _loading = true;
  String? _error;
  List<AppointmentModel> _items = [];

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
    try {
      final items = await context.read<AuthProvider>().api.fetchMyAppointments();
      setState(() => _items = items);
    } on ApiException catch (e) {
      setState(() => _error = e.message);
    } catch (e) {
      setState(() => _error = e.toString());
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  String _statusLabel(AppLocalizations l10n, String status) {
    final s = status.toLowerCase();
    if (s.contains('cancel')) return l10n.appointmentCancelled;
    if (s.contains('complete') || s.contains('done')) return l10n.appointmentCompleted;
    if (s.contains('schedul') || s.contains('confirm') || s.contains('book')) {
      return l10n.appointmentScheduled;
    }
    return status;
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final dateFmt = DateFormat.yMMMMEEEEd(Localizations.localeOf(context).toString());
    final timeFmt = DateFormat.jm(Localizations.localeOf(context).toString());

    return Scaffold(
      appBar: AppBar(title: Text(l10n.appointments)),
      body: _loading
          ? LoadingView(message: l10n.loadingAppointments)
          : RefreshIndicator(
              onRefresh: _load,
              child: ListView(
                padding: const EdgeInsets.all(16),
                children: [
                  if (_error != null) ErrorBanner(message: _error!),
                  if (_items.isEmpty && _error == null)
                    Padding(
                      padding: const EdgeInsets.all(24),
                      child: Text(
                        l10n.noAppointments,
                        textAlign: TextAlign.center,
                        style: const TextStyle(color: AppTheme.muted),
                      ),
                    ),
                  ..._items.map((item) {
                    final reason = (item.reason?.isNotEmpty == true)
                        ? item.reason!
                        : (item.notes?.isNotEmpty == true ? item.notes! : l10n.clinicVisit);
                    final doctor = item.doctorName?.isNotEmpty == true
                        ? item.doctorName!
                        : '—';
                    return Card(
                      margin: const EdgeInsets.only(bottom: 10),
                      child: Padding(
                        padding: const EdgeInsets.all(14),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Row(
                              children: [
                                const CircleAvatar(
                                  backgroundColor: AppTheme.tealLight,
                                  child: Icon(Icons.event, color: AppTheme.teal, size: 20),
                                ),
                                const SizedBox(width: 12),
                                Expanded(
                                  child: Text(
                                    dateFmt.format(item.scheduledAt.toLocal()),
                                    style: const TextStyle(
                                      fontWeight: FontWeight.w700,
                                      color: AppTheme.navy,
                                    ),
                                  ),
                                ),
                                Chip(
                                  label: Text(
                                    _statusLabel(l10n, item.status),
                                    style: const TextStyle(fontSize: 11),
                                  ),
                                  backgroundColor: AppTheme.tealLight,
                                ),
                              ],
                            ),
                            const SizedBox(height: 10),
                            Text('${l10n.appointmentTimeLabel}: ${timeFmt.format(item.scheduledAt.toLocal())}'),
                            const SizedBox(height: 4),
                            Text('${l10n.doctorName}: $doctor'),
                            const SizedBox(height: 4),
                            Text('${l10n.reason}: $reason'),
                          ],
                        ),
                      ),
                    );
                  }),
                ],
              ),
            ),
    );
  }
}
