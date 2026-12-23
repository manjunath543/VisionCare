class NotificationModel {
  const NotificationModel({
    required this.id,
    required this.title,
    required this.message,
    required this.isRead,
    required this.createdAt,
    this.notificationType = 'general',
    this.reportId,
  });

  final int id;
  final String title;
  final String message;
  final bool isRead;
  final DateTime createdAt;
  final String notificationType;
  final int? reportId;

  factory NotificationModel.fromJson(Map<String, dynamic> json) {
    return NotificationModel(
      id: json['id'] as int,
      title: json['title'] as String? ?? '',
      message: json['message'] as String? ?? '',
      isRead: json['is_read'] as bool? ?? false,
      createdAt: DateTime.tryParse(json['created_at']?.toString() ?? '') ?? DateTime.now(),
      notificationType: json['notification_type'] as String? ?? 'general',
      reportId: json['report_id'] as int?,
    );
  }
}
