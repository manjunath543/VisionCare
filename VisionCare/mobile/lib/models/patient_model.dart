class PatientModel {
  const PatientModel({
    required this.id,
    required this.patientCode,
    required this.name,
    this.age,
    this.gender,
    this.phone,
    this.email,
  });

  final int id;
  final String patientCode;
  final String name;
  final int? age;
  final String? gender;
  final String? phone;
  final String? email;

  factory PatientModel.fromJson(Map<String, dynamic> json) {
    return PatientModel(
      id: json['id'] as int,
      patientCode: json['patient_id'] as String? ?? '',
      name: json['name'] as String? ?? '',
      age: json['age'] as int?,
      gender: json['gender'] as String?,
      phone: json['phone'] as String?,
      email: json['email'] as String?,
    );
  }
}
