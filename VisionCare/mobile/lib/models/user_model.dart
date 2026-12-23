class UserModel {
  const UserModel({
    required this.id,
    required this.email,
    required this.fullName,
    required this.role,
    this.patientId,
  });

  final int id;
  final String email;
  final String fullName;
  final String role;
  final int? patientId;

  factory UserModel.fromJson(Map<String, dynamic> json) {
    return UserModel(
      id: json['id'] as int,
      email: json['email'] as String,
      fullName: json['full_name'] as String? ?? '',
      role: json['role'] as String? ?? 'PATIENT',
      patientId: json['patient_id'] as int?,
    );
  }
}
