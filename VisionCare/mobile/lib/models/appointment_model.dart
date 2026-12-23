class AppointmentModel {
  const AppointmentModel({
    required this.id,
    required this.scheduledAt,
    required this.status,
    this.doctorName,
    this.reason,
    this.notes,
    this.appointmentDate,
    this.appointmentTime,
    this.patientName,
  });

  final int id;
  final DateTime scheduledAt;
  final String status;
  final String? doctorName;
  final String? reason;
  final String? notes;
  final String? appointmentDate;
  final String? appointmentTime;
  final String? patientName;

  factory AppointmentModel.fromJson(Map<String, dynamic> json) {
    return AppointmentModel(
      id: json['id'] as int,
      scheduledAt: DateTime.parse(json['scheduled_at'].toString()),
      status: json['status'] as String? ?? 'Scheduled',
      doctorName: json['doctor_name'] as String?,
      reason: (json['reason'] as String?) ?? (json['notes'] as String?),
      notes: json['notes'] as String?,
      appointmentDate: json['appointment_date']?.toString(),
      appointmentTime: json['appointment_time']?.toString(),
      patientName: json['patient_name'] as String?,
    );
  }
}
