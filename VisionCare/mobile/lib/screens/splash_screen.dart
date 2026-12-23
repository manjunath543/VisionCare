import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../providers/auth_provider.dart';
import 'home_screen.dart';
import 'login_screen.dart';

class SplashScreen extends StatefulWidget {
  const SplashScreen({super.key});

  static const routeName = '/';

  @override
  State<SplashScreen> createState() => _SplashScreenState();
}

class _SplashScreenState extends State<SplashScreen>
    with SingleTickerProviderStateMixin {
  late final AnimationController _controller;
  bool _navigated = false;

  @override
  void initState() {
    super.initState();

    // 10-second cinematic animation
    _controller = AnimationController(
      vsync: this,
      duration: const Duration(seconds: 10),
    );

    // Kick off auth check in the background while animation plays
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<AuthProvider>().bootstrap();
    });

    _controller.addStatusListener((status) {
      if (status == AnimationStatus.completed) {
        _navigateNext();
      }
    });

    _controller.forward();
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _navigateNext() {
    if (_navigated || !mounted) return;
    _navigated = true;

    final auth = context.read<AuthProvider>();
    final destination = auth.status == AuthStatus.authenticated
        ? HomeScreen.routeName
        : LoginScreen.routeName;

    Navigator.pushReplacementNamed(context, destination);
  }

  double _interval(double start, double end) {
    return Curves.easeInOutCubic.transform(
      ((_controller.value - start) / (end - start)).clamp(0.0, 1.0),
    );
  }

  @override
  Widget build(BuildContext context) {
    final size = MediaQuery.of(context).size;

    return Scaffold(
      backgroundColor: const Color(0xFF020712),
      body: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTap: _navigateNext, // Tap anywhere to skip
        child: AnimatedBuilder(
          animation: _controller,
          builder: (context, _) {
            final progress = _controller.value;

            // -----------------------------------------------------------------
            // Timeline Breakdown (0 to 10 seconds, synced with admin-web)
            // -----------------------------------------------------------------
            // 0–2s: Cosmic glow, ambient particles & orbital photon streak
            final initialGlow = _interval(0.00, 0.16);
            final orbitProgress = _interval(0.00, 0.22);

            // 0.6–2.8s: Eye shape forms, iris appears & rotates
            final eyeForm = _interval(0.06, 0.28);

            // 2.4–4.6s: Eye fully visible, concentric AI scanning rings
            final scanRings = _interval(0.24, 0.46);

            // 3.8–6.6s: VisionCare brand text & tagline appear
            final brandLogo = _interval(0.38, 0.56);
            final tagline = _interval(0.48, 0.66);

            // 6.4–8.2s: AI Powered | Secure | Reliable badges & final hold
            final badges = _interval(0.64, 0.82);
            final bottomWaves = _interval(0.35, 0.72);
            final orbitAlpha =
                (orbitProgress * (1.0 - scanRings * 0.85)).clamp(0.0, 1.0);

            return Stack(
              fit: StackFit.expand,
              children: [
                // 1. Deep cosmic gradient background
                const _CosmicBackground(),

                // 2. Glowing bottom wave filaments (cybernetic wave threads)
                if (bottomWaves > 0)
                  Positioned(
                    bottom: 0,
                    left: 0,
                    right: 0,
                    height: size.height * 0.38,
                    child: Opacity(
                      opacity: bottomWaves * 0.9,
                      child: CustomPaint(
                        painter: _WaveFilamentsPainter(
                          animation: progress,
                        ),
                      ),
                    ),
                  ),

                // 3. Ambient floating particle system
                Positioned.fill(
                  child: IgnorePointer(
                    child: CustomPaint(
                      painter: _ParticleFieldPainter(
                        animation: progress,
                        glowIntensity: (initialGlow > 0) ? 1.0 : 0.0,
                      ),
                    ),
                  ),
                ),

                // 4. Central content column
                Center(
                  child: SingleChildScrollView(
                    physics: const NeverScrollableScrollPhysics(),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 24),
                      child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          // ---------------------------------------------------
                          // STAGE 1–3: EYE + SCANNER RETICLE
                          // ---------------------------------------------------
                          SizedBox(
                            width: 290,
                            height: 200,
                            child: Stack(
                              alignment: Alignment.center,
                              children: [
                                // Center lens flare / core blue glow (0–2s)
                                if (initialGlow > 0)
                                  Opacity(
                                    opacity: initialGlow,
                                    child: Container(
                                      width: 240,
                                      height: 240,
                                      decoration: BoxDecoration(
                                        shape: BoxShape.circle,
                                        gradient: RadialGradient(
                                          colors: [
                                            const Color(0xFF00E5FF).withOpacity(0.35),
                                            const Color(0xFF0066FF).withOpacity(0.18),
                                            Colors.transparent,
                                          ],
                                          stops: const [0.0, 0.45, 1.0],
                                        ),
                                      ),
                                    ),
                                  ),

                                // Orbital light particle ring
                                if (orbitAlpha > 0)
                                  Opacity(
                                    opacity: orbitAlpha,
                                    child: CustomPaint(
                                      size: const Size(260, 140),
                                      painter: _OrbitStreakPainter(
                                        progress: progress,
                                      ),
                                    ),
                                  ),

                                // Biometric Eye & Iris (2–4s forming, 4–6s fully visible)
                                if (eyeForm > 0)
                                  Opacity(
                                    opacity: eyeForm,
                                    child: Transform.scale(
                                      scale: 0.85 + (0.15 * eyeForm),
                                      child: _VisionCareEye(
                                        formingProgress: eyeForm,
                                        animationTime: progress,
                                      ),
                                    ),
                                  ),

                                // Concentric AI Scanning Rings & Crosshairs (4–6s)
                                if (scanRings > 0)
                                  Opacity(
                                    opacity: scanRings,
                                    child: CustomPaint(
                                      size: const Size(220, 220),
                                      painter: _AiScanningRingsPainter(
                                        progress: progress,
                                      ),
                                    ),
                                  ),
                              ],
                            ),
                          ),

                          const SizedBox(height: 26),

                          // ---------------------------------------------------
                          // STAGE 4: BRAND NAME (6–8s)
                          // "Vision" in crisp white, "Care" in vibrant cyan
                          // ---------------------------------------------------
                          Opacity(
                            opacity: brandLogo,
                            child: Transform.translate(
                              offset: Offset(0, 18 * (1.0 - brandLogo)),
                              child: RichText(
                                textAlign: TextAlign.center,
                                text: const TextSpan(
                                  children: [
                                    TextSpan(
                                      text: 'Vision',
                                      style: TextStyle(
                                        color: Colors.white,
                                        fontSize: 40,
                                        fontWeight: FontWeight.w800,
                                        letterSpacing: 0.5,
                                        fontFamily: 'Roboto',
                                      ),
                                    ),
                                    TextSpan(
                                      text: 'Care',
                                      style: TextStyle(
                                        color: Color(0xFF00E5FF),
                                        fontSize: 40,
                                        fontWeight: FontWeight.w800,
                                        letterSpacing: 0.5,
                                        fontFamily: 'Roboto',
                                        shadows: [
                                          Shadow(
                                            color: Color(0x8800E5FF),
                                            blurRadius: 20,
                                          ),
                                        ],
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                            ),
                          ),

                          const SizedBox(height: 12),

                          // ---------------------------------------------------
                          // STAGE 4: TAGLINE (6–8s)
                          // "Smarter Eye Care, Healthier Tomorrow"
                          // ---------------------------------------------------
                          Opacity(
                            opacity: tagline,
                            child: Transform.translate(
                              offset: Offset(0, 14 * (1.0 - tagline)),
                              child: const Column(
                                children: [
                                  Text(
                                    'Smarter Eye Care,',
                                    textAlign: TextAlign.center,
                                    style: TextStyle(
                                      color: Color(0xFFD6EEFF),
                                      fontSize: 17,
                                      fontWeight: FontWeight.w400,
                                      letterSpacing: 0.3,
                                      height: 1.3,
                                    ),
                                  ),
                                  Text(
                                    'Healthier Tomorrow',
                                    textAlign: TextAlign.center,
                                    style: TextStyle(
                                      color: Color(0xFFD6EEFF),
                                      fontSize: 17,
                                      fontWeight: FontWeight.w400,
                                      letterSpacing: 0.3,
                                      height: 1.3,
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          ),

                          const SizedBox(height: 48),

                          // ---------------------------------------------------
                          // STAGE 5: BOTTOM FEATURE BADGES (8–10s)
                          // AI Powered  |  Secure  |  Reliable
                          // ---------------------------------------------------
                          Opacity(
                            opacity: badges,
                            child: Transform.translate(
                              offset: Offset(0, 16 * (1.0 - badges)),
                              child: Row(
                                mainAxisAlignment: MainAxisAlignment.center,
                                children: [
                                  _FeatureBadge(
                                    icon: Icons.memory_rounded,
                                    label: 'AI Powered',
                                  ),
                                  _FeatureDivider(),
                                  _FeatureBadge(
                                    icon: Icons.verified_user_rounded,
                                    label: 'Secure',
                                  ),
                                  _FeatureDivider(),
                                  _FeatureBadge(
                                    icon: Icons.handshake_outlined,
                                    label: 'Reliable',
                                  ),
                                ],
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                ),

                // Top right skip action pill button
                Positioned(
                  top: MediaQuery.of(context).padding.top + 12,
                  right: 18,
                  child: Material(
                    color: Colors.transparent,
                    child: InkWell(
                      onTap: _navigateNext,
                      borderRadius: BorderRadius.circular(999),
                      child: Container(
                        padding: const EdgeInsets.symmetric(
                          horizontal: 14,
                          vertical: 6,
                        ),
                        decoration: BoxDecoration(
                          color: const Color(0xFF041428).withValues(alpha: 0.55),
                          borderRadius: BorderRadius.circular(999),
                          border: Border.all(
                            color: const Color(0xFF8AC7FF).withValues(alpha: 0.28),
                          ),
                        ),
                        child: const Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Text(
                              'Skip',
                              style: TextStyle(
                                color: Color(0xFF8AC7FF),
                                fontSize: 13,
                                fontWeight: FontWeight.w500,
                                letterSpacing: 0.4,
                              ),
                            ),
                            SizedBox(width: 4),
                            Icon(
                              Icons.arrow_forward_rounded,
                              size: 14,
                              color: Color(0xFF8AC7FF),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),

                // Subtle timeline progress line at bottom
                Positioned(
                  bottom: 24,
                  left: 50,
                  right: 50,
                  child: Opacity(
                    opacity: 0.35,
                    child: ClipRRect(
                      borderRadius: BorderRadius.circular(4),
                      child: LinearProgressIndicator(
                        value: progress,
                        minHeight: 2,
                        backgroundColor: const Color(0xFF0D253D),
                        valueColor: const AlwaysStoppedAnimation<Color>(
                          Color(0xFF00E5FF),
                        ),
                      ),
                    ),
                  ),
                ),
              ],
            );
          },
        ),
      ),
    );
  }
}

// =============================================================================
// BACKGROUND WITH DEEP BLUE GRADIENT
// =============================================================================
class _CosmicBackground extends StatelessWidget {
  const _CosmicBackground();

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: const BoxDecoration(
        gradient: RadialGradient(
          center: Alignment(0.0, -0.15),
          radius: 1.15,
          colors: [
            Color(0xFF07213E), // Central soft midnight glow
            Color(0xFF030D1A),
            Color(0xFF01060D), // Outer space black
          ],
          stops: [0.0, 0.55, 1.0],
        ),
      ),
    );
  }
}

// =============================================================================
// VISIONCARE EMBLEM EYE (Accurately matching storyboard 5-6s, 6-7s, and 09.png)
// White crescent on left + vibrant cyan body & glowing central iris
// =============================================================================
class _VisionCareEye extends StatelessWidget {
  final double formingProgress;
  final double animationTime;

  const _VisionCareEye({
    required this.formingProgress,
    required this.animationTime,
  });

  @override
  Widget build(BuildContext context) {
    return CustomPaint(
      size: const Size(200, 130),
      painter: _VisionCareEyePainter(
        progress: formingProgress,
        time: animationTime,
      ),
    );
  }
}

class _VisionCareEyePainter extends CustomPainter {
  final double progress;
  final double time;

  const _VisionCareEyePainter({
    required this.progress,
    required this.time,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2);
    final w = size.width;
    final h = size.height;

    // Outer glow aura
    final auraPaint = Paint()
      ..color = const Color(0xFF00E5FF).withOpacity(0.20 + 0.08 * math.sin(time * math.pi * 6))
      ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 28);
    canvas.drawCircle(center, 44, auraPaint);

    // 1. Right / Main eye shape (Cyan / Teal fill)
    final eyeShapePath = Path();
    eyeShapePath.moveTo(w * 0.10, h * 0.50);
    // Upper eyelid curve
    eyeShapePath.quadraticBezierTo(w * 0.50, h * 0.02, w * 0.90, h * 0.50);
    // Lower eyelid curve
    eyeShapePath.quadraticBezierTo(w * 0.50, h * 0.98, w * 0.10, h * 0.50);
    eyeShapePath.close();

    final cyanBodyPaint = Paint()
      ..shader = const LinearGradient(
        begin: Alignment.topLeft,
        end: Alignment.bottomRight,
        colors: [
          Color(0xFF00F5FF),
          Color(0xFF00B8D4),
          Color(0xFF007A99),
        ],
      ).createShader(Rect.fromLTWH(0, 0, w, h));

    canvas.drawPath(eyeShapePath, cyanBodyPaint);

    // 2. Left crescent highlight (Crisp White / Silver accent)
    final crescentPath = Path();
    crescentPath.moveTo(w * 0.10, h * 0.50);
    crescentPath.quadraticBezierTo(w * 0.42, h * 0.02, w * 0.60, h * 0.22);
    crescentPath.quadraticBezierTo(w * 0.35, h * 0.32, w * 0.28, h * 0.50);
    crescentPath.quadraticBezierTo(w * 0.36, h * 0.72, w * 0.60, h * 0.78);
    crescentPath.quadraticBezierTo(w * 0.42, h * 0.98, w * 0.10, h * 0.50);
    crescentPath.close();

    final whiteCrescentPaint = Paint()
      ..shader = const LinearGradient(
        begin: Alignment.centerLeft,
        end: Alignment.centerRight,
        colors: [
          Color(0xFFFFFFFF),
          Color(0xDDFFFFFF),
          Color(0x00FFFFFF),
        ],
        stops: [0.0, 0.65, 1.0],
      ).createShader(Rect.fromLTWH(0, 0, w, h));

    canvas.drawPath(crescentPath, whiteCrescentPaint);

    // 3. Inner Dark Socket
    final socketPaint = Paint()
      ..color = const Color(0xFF020F1D);
    canvas.drawCircle(center, 34, socketPaint);

    // 4. Central Iris with radiant turquoise gradient
    final irisRadius = 24.0;
    final irisPaint = Paint()
      ..shader = RadialGradient(
        colors: const [
          Color(0xFF70FFFF),
          Color(0xFF00D2EA),
          Color(0xFF007B94),
        ],
        stops: const [0.0, 0.65, 1.0],
      ).createShader(Rect.fromCircle(center: center, radius: irisRadius));

    canvas.drawCircle(center, irisRadius, irisPaint);

    // 5. Central Pupil & Light Reflection
    final pupilPaint = Paint()..color = const Color(0xFF01060D);
    canvas.drawCircle(center, 10, pupilPaint);

    final highlightPaint = Paint()..color = Colors.white.withOpacity(0.9);
    canvas.drawCircle(
      Offset(center.dx - 4, center.dy - 4),
      3.2,
      highlightPaint,
    );

    // 6. Horizontal laser beam / flares at corner vertices
    final flarePaint = Paint()
      ..color = const Color(0xFF00E5FF).withOpacity(0.65 + 0.35 * math.sin(time * math.pi * 8))
      ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 6);

    canvas.drawCircle(Offset(w * 0.10, h * 0.50), 3.5, flarePaint);
    canvas.drawCircle(Offset(w * 0.90, h * 0.50), 3.5, flarePaint);
  }

  @override
  bool shouldRepaint(covariant _VisionCareEyePainter oldDelegate) {
    return oldDelegate.progress != progress || oldDelegate.time != time;
  }
}

// =============================================================================
// AI SCANNING RINGS & CROSSHAIR RETICLE (4–6s, matching 3-4s and 4-5s keyframes)
// =============================================================================
class _AiScanningRingsPainter extends CustomPainter {
  final double progress;

  const _AiScanningRingsPainter({required this.progress});

  @override
  void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2);
    final rotation = progress * math.pi * 4;

    // Outer rotating concentric ring
    final outerRingPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.4
      ..color = const Color(0xFF00E5FF).withOpacity(0.55);

    // Mid dotted ring
    final midRingPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.0
      ..color = const Color(0xFF00B0FF).withOpacity(0.40);

    canvas.drawCircle(center, 78, outerRingPaint);
    canvas.drawCircle(center, 58, midRingPaint);

    // Rotating bracket arcs
    canvas.save();
    canvas.translate(center.dx, center.dy);
    canvas.rotate(rotation);

    final arcPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.0
      ..color = const Color(0xFF00F0FF).withOpacity(0.85);

    // 4 curved bracket segments
    for (int i = 0; i < 4; i++) {
      final startAngle = i * (math.pi / 2) + 0.18;
      canvas.drawArc(
        Rect.fromCircle(center: Offset.zero, radius: 92),
        startAngle,
        0.45,
        false,
        arcPaint,
      );
    }
    canvas.restore();

    // 4 Cardinal glowing crosshair nodes (North, South, East, West)
    final nodePaint = Paint()
      ..color = const Color(0xFF00E5FF)
      ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 3);

    const distance = 92.0;
    final nodes = [
      Offset(center.dx, center.dy - distance),
      Offset(center.dx, center.dy + distance),
      Offset(center.dx - distance, center.dy),
      Offset(center.dx + distance, center.dy),
    ];

    for (final node in nodes) {
      canvas.drawCircle(node, 3.2, nodePaint);
      canvas.drawCircle(node, 1.8, Paint()..color = Colors.white);
    }

    // Dynamic horizontal scanning laser beam passing through
    final laserY = center.dy + math.sin(progress * math.pi * 10) * 35;
    final laserPaint = Paint()
      ..shader = LinearGradient(
        colors: [
          Colors.transparent,
          const Color(0xFF00E5FF).withOpacity(0.1),
          const Color(0xFF00F5FF).withOpacity(0.85),
          const Color(0xFF00E5FF).withOpacity(0.1),
          Colors.transparent,
        ],
        stops: const [0.0, 0.25, 0.5, 0.75, 1.0],
      ).createShader(Rect.fromLTWH(0, laserY, size.width, 2.5));

    canvas.drawRect(Rect.fromLTWH(0, laserY - 1, size.width, 2.0), laserPaint);
  }

  @override
  bool shouldRepaint(covariant _AiScanningRingsPainter oldDelegate) {
    return oldDelegate.progress != progress;
  }
}

// =============================================================================
// ORBIT STREAK (1–2s, matching 1-2s keyframe)
// =============================================================================
class _OrbitStreakPainter extends CustomPainter {
  final double progress;

  const _OrbitStreakPainter({required this.progress});

  @override
  void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2);
    final rect = Rect.fromCenter(
      center: center,
      width: size.width,
      height: size.height,
    );

    final angle = progress * math.pi * 6;

    final orbitPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.2
      ..shader = SweepGradient(
        colors: const [
          Colors.transparent,
          Color(0xFF0088FF),
          Color(0xFF00E5FF),
          Colors.white,
        ],
        stops: const [0.0, 0.6, 0.9, 1.0],
        transform: GradientRotation(angle),
      ).createShader(rect);

    canvas.drawOval(rect, orbitPaint);

    // Bright leading photon bead
    final beadX = center.dx + (size.width / 2) * math.cos(angle);
    final beadY = center.dy + (size.height / 2) * math.sin(angle);
    final beadOffset = Offset(beadX, beadY);

    canvas.drawCircle(
      beadOffset,
      4.0,
      Paint()
        ..color = const Color(0xFF00E5FF)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 8),
    );
    canvas.drawCircle(beadOffset, 2.0, Paint()..color = Colors.white);
  }

  @override
  bool shouldRepaint(covariant _OrbitStreakPainter oldDelegate) {
    return oldDelegate.progress != progress;
  }
}

// =============================================================================
// BOTTOM WAVE FILAMENTS (Cybernetic wave threads matching 6-7s and 09.png)
// =============================================================================
class _WaveFilamentsPainter extends CustomPainter {
  final double animation;

  const _WaveFilamentsPainter({required this.animation});

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    // Draw 3 interwoven glowing wave paths
    _drawSingleWave(
      canvas,
      size,
      amplitude: 28,
      wavelength: w * 0.85,
      phase: animation * math.pi * 4,
      verticalOffset: h * 0.70,
      color: const Color(0xFF00E5FF).withOpacity(0.35),
      strokeWidth: 2.0,
    );

    _drawSingleWave(
      canvas,
      size,
      amplitude: 36,
      wavelength: w * 1.1,
      phase: animation * math.pi * 3 + 1.2,
      verticalOffset: h * 0.60,
      color: const Color(0xFF0077FF).withOpacity(0.28),
      strokeWidth: 1.5,
    );

    _drawSingleWave(
      canvas,
      size,
      amplitude: 22,
      wavelength: w * 0.65,
      phase: animation * math.pi * 5 + 2.4,
      verticalOffset: h * 0.80,
      color: const Color(0xFF00F5D4).withOpacity(0.25),
      strokeWidth: 1.2,
    );
  }

  void _drawSingleWave(
    Canvas canvas,
    Size size, {
    required double amplitude,
    required double wavelength,
    required double phase,
    required double verticalOffset,
    required Color color,
    required double strokeWidth,
  }) {
    final path = Path();
    path.moveTo(0, verticalOffset);

    for (double x = 0; x <= size.width; x += 6) {
      final y = verticalOffset +
          amplitude * math.sin((x / wavelength) * 2 * math.pi + phase) +
          (amplitude * 0.3) * math.cos((x / (wavelength * 0.5)) * 2 * math.pi + phase);
      path.lineTo(x, y);
    }

    final paint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = strokeWidth
      ..color = color;

    canvas.drawPath(path, paint);
  }

  @override
  bool shouldRepaint(covariant _WaveFilamentsPainter oldDelegate) {
    return oldDelegate.animation != animation;
  }
}

// =============================================================================
// FLOATING PARTICLE SYSTEM
// =============================================================================
class _ParticleFieldPainter extends CustomPainter {
  final double animation;
  final double glowIntensity;

  const _ParticleFieldPainter({
    required this.animation,
    required this.glowIntensity,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final particles = const [
      Offset(0.15, 0.22),
      Offset(0.25, 0.68),
      Offset(0.80, 0.16),
      Offset(0.86, 0.62),
      Offset(0.10, 0.45),
      Offset(0.92, 0.38),
      Offset(0.35, 0.14),
      Offset(0.65, 0.82),
      Offset(0.18, 0.84),
      Offset(0.82, 0.88),
      Offset(0.50, 0.10),
      Offset(0.48, 0.90),
      Offset(0.28, 0.38),
      Offset(0.72, 0.42),
    ];

    for (int i = 0; i < particles.length; i++) {
      final p = particles[i];
      final speedFactor = 1.0 + (i % 3) * 0.5;
      final driftY = math.sin(animation * math.pi * 3 * speedFactor + i) * 6;
      final driftX = math.cos(animation * math.pi * 2 * speedFactor + i) * 4;

      final pulse = 0.3 + 0.5 * math.sin(animation * math.pi * 4 + i * 0.8).abs();

      final paint = Paint()
        ..color = const Color(0xFF00E5FF).withOpacity(pulse * (0.4 + 0.6 * glowIntensity));

      canvas.drawCircle(
        Offset(size.width * p.dx + driftX, size.height * p.dy + driftY),
        1.5 + pulse * 1.5,
        paint,
      );
    }
  }

  @override
  bool shouldRepaint(covariant _ParticleFieldPainter oldDelegate) {
    return oldDelegate.animation != animation;
  }
}

// =============================================================================
// BOTTOM FEATURE BADGE: Icon + Label (AI Powered | Secure | Reliable)
// Matches the 7-8s keyframe
// =============================================================================
class _FeatureBadge extends StatelessWidget {
  final IconData icon;
  final String label;

  const _FeatureBadge({
    required this.icon,
    required this.label,
  });

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(
          width: 44,
          height: 44,
          decoration: BoxDecoration(
            shape: BoxShape.rectangle,
            borderRadius: BorderRadius.circular(10),
            border: Border.all(
              color: const Color(0xFF00E5FF).withOpacity(0.35),
              width: 1.2,
            ),
            color: const Color(0xFF00294D).withOpacity(0.35),
            boxShadow: [
              BoxShadow(
                color: const Color(0xFF00E5FF).withOpacity(0.12),
                blurRadius: 10,
                spreadRadius: 1,
              ),
            ],
          ),
          child: Icon(
            icon,
            color: const Color(0xFF00E5FF),
            size: 22,
          ),
        ),
        const SizedBox(height: 8),
        Text(
          label,
          style: const TextStyle(
            color: Color(0xFFD6EEFF),
            fontSize: 12,
            fontWeight: FontWeight.w500,
            letterSpacing: 0.3,
          ),
        ),
      ],
    );
  }
}

class _FeatureDivider extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Container(
      height: 32,
      width: 1.2,
      margin: const EdgeInsets.symmetric(horizontal: 18),
      color: const Color(0xFF00E5FF).withOpacity(0.35),
    );
  }
}