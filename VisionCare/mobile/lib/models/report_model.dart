class ReportProbabilities {
  const ReportProbabilities({
    required this.normal,
    required this.diabeticRetinopathy,
    required this.glaucoma,
    required this.cataract,
    required this.amd,
  });

  final double normal;
  final double diabeticRetinopathy;
  final double glaucoma;
  final double cataract;
  final double amd;

  factory ReportProbabilities.fromJson(Map<String, dynamic> json) {
    double read(String key) => (json[key] as num?)?.toDouble() ?? 0;
    return ReportProbabilities(
      normal: read('normal'),
      diabeticRetinopathy: read('diabetic_retinopathy'),
      glaucoma: read('glaucoma'),
      cataract: read('cataract'),
      amd: read('amd'),
    );
  }

  List<MapEntry<String, double>> sortedEntries() {
    final entries = [
      MapEntry('Normal', normal),
      MapEntry('Diabetic Retinopathy', diabeticRetinopathy),
      MapEntry('Glaucoma', glaucoma),
      MapEntry('Cataract', cataract),
      MapEntry('AMD', amd),
    ];
    entries.sort((a, b) => b.value.compareTo(a.value));
    return entries;
  }
}

class ReportModel {
  const ReportModel({
    required this.id,
    required this.patientId,
    required this.patientName,
    required this.prediction,
    required this.confidence,
    required this.date,
    required this.retinalImage,
    required this.downloadUrl,
    required this.summary,
    required this.probabilities,
    this.scanId,
  });

  final int id;
  final String patientId;
  final String patientName;
  final String prediction;
  final double confidence;
  final DateTime date;
  final String retinalImage;
  final String downloadUrl;
  final String summary;
  final ReportProbabilities probabilities;
  final String? scanId;

  factory ReportModel.fromJson(Map<String, dynamic> json, String baseUrl) {
    final reportId = json['report_id'] as int? ?? json['id'] as int;
    final imagePath = json['retinal_image'] as String? ?? '';
    final pdfPath = json['download_url'] as String? ?? json['pdf_url'] as String? ?? '';

    return ReportModel(
      id: reportId,
      patientId: json['patient_id'] as String? ?? '',
      patientName: json['patient_name'] as String? ?? '',
      prediction: json['prediction'] as String? ?? '',
      confidence: (json['confidence'] as num?)?.toDouble() ?? 0,
      date: DateTime.tryParse(json['date']?.toString() ?? '') ??
          DateTime.tryParse(json['created_at']?.toString() ?? '') ??
          DateTime.now(),
      retinalImage: imagePath.startsWith('http') ? imagePath : '$baseUrl$imagePath',
      downloadUrl: pdfPath.startsWith('http') ? pdfPath : '$baseUrl$pdfPath',
      summary: json['summary'] as String? ?? '',
      probabilities: ReportProbabilities.fromJson(
        (json['probabilities'] as Map<String, dynamic>?) ?? {},
      ),
      scanId: json['scan_id']?.toString(),
    );
  }
}
