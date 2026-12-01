import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../l10n/l10n.dart';
import '../services/app_scope.dart';
import '../theme/app_colors.dart';
import '../theme/app_palette.dart';
import '../theme/app_text_styles.dart';
import '../widgets/kid_buttons.dart';
import '../widgets/screen_header.dart';

class _Step {
  const _Step(this.icon, this.color, this.title, this.body);

  final IconData icon;
  final Color color;
  final String Function(AppLocalizations) title;
  final String Function(AppLocalizations) body;
}

/// A short swipeable picture guide: one big illustrated step per page, so a
/// grown-up can walk a child through the app.
class HowToPlayScreen extends StatefulWidget {
  const HowToPlayScreen({super.key});

  static final _steps = [
    _Step(Icons.photo_library_rounded, AppColors.skyDeep, (l) => l.howStep1Title, (l) => l.howStep1Body),
    _Step(Icons.palette_rounded, AppColors.coral, (l) => l.howStep2Title, (l) => l.howStep2Body),
    _Step(Icons.format_color_fill_rounded, AppColors.mintDeep, (l) => l.howStep3Title, (l) => l.howStep3Body),
    _Step(Icons.brush_rounded, AppColors.lavenderDeep, (l) => l.howStep4Title, (l) => l.howStep4Body),
    _Step(Icons.undo_rounded, AppColors.gold, (l) => l.howStep5Title, (l) => l.howStep5Body),
    _Step(Icons.download_rounded, AppColors.berry, (l) => l.howStep6Title, (l) => l.howStep6Body),
  ];

  @override
  State<HowToPlayScreen> createState() => _HowToPlayScreenState();
}

class _HowToPlayScreenState extends State<HowToPlayScreen> with SingleTickerProviderStateMixin {
  final _pages = PageController();
  late final AnimationController _float = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 2400),
  );
  int _index = 0;

  List<_Step> get _steps => HowToPlayScreen._steps;

  bool get _last => _index == _steps.length - 1;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final reduced = AppScope.of(context).settings.reducedMotion;
    if (reduced) {
      _float.value = 0.5;
      _float.stop();
    } else if (!_float.isAnimating) {
      _float.repeat();
    }
  }

  @override
  void dispose() {
    _pages.dispose();
    _float.dispose();
    super.dispose();
  }

  void _go(int index) {
    final reduced = AppScope.of(context).settings.reducedMotion;
    if (reduced) {
      _pages.jumpToPage(index);
    } else {
      _pages.animateToPage(index, duration: const Duration(milliseconds: 420), curve: Curves.easeOutCubic);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = context.l10n;
    final p = context.palette;
    final step = _steps[_index];
    return Scaffold(
      body: AnimatedContainer(
        duration: const Duration(milliseconds: 450),
        curve: Curves.easeInOut,
        // A soft wash of the current step's colour.
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [Color.lerp(p.background, step.color, p.isDark ? 0.22 : 0.16)!, p.background],
          ),
        ),
        child: SafeArea(
          child: Column(
            children: [
              ScreenHeader(title: l10n.howToPlayTitle),
              Expanded(
                child: PageView.builder(
                  controller: _pages,
                  itemCount: _steps.length,
                  onPageChanged: (i) {
                    AppScope.of(context).sound.haptic();
                    setState(() => _index = i);
                  },
                  itemBuilder: (context, i) => _StepPage(
                    step: _steps[i],
                    index: i,
                    total: _steps.length,
                    pages: _pages,
                    float: _float,
                  ),
                ),
              ),
              _Dots(count: _steps.length, index: _index, color: step.color),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 18, 20, 20),
                child: Row(
                  children: [
                    Expanded(
                      child: AnimatedOpacity(
                        opacity: _index == 0 ? 0 : 1,
                        duration: const Duration(milliseconds: 200),
                        child: IgnorePointer(
                          ignoring: _index == 0,
                          child: BigPillButton(
                            icon: Icons.arrow_back_rounded,
                            label: l10n.previous,
                            color: p.isDark ? p.surface : AppColors.inkSoft,
                            height: 56,
                            expand: true,
                            onTap: () => _go(_index - 1),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: AnimatedSwitcher(
                        duration: const Duration(milliseconds: 220),
                        child: BigPillButton(
                          key: ValueKey(_last),
                          icon: _last ? Icons.check_rounded : Icons.arrow_forward_rounded,
                          label: _last ? l10n.letsPlay : l10n.next,
                          color: _last ? AppColors.mintDeep : step.color,
                          height: 56,
                          expand: true,
                          onTap: () => _last ? Navigator.maybePop(context) : _go(_index + 1),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _StepPage extends StatelessWidget {
  const _StepPage({
    required this.step,
    required this.index,
    required this.total,
    required this.pages,
    required this.float,
  });

  final _Step step;
  final int index;
  final int total;
  final PageController pages;
  final Animation<double> float;

  @override
  Widget build(BuildContext context) {
    final l10n = context.l10n;
    final p = context.palette;
    return Semantics(
      label: l10n.stepOf(index + 1, total),
      child: AnimatedBuilder(
        animation: pages,
        builder: (context, child) {
          // How far this page is from the centre: drives a gentle parallax.
          final page = pages.hasClients && pages.position.haveDimensions ? pages.page! : 0.0;
          final delta = (page - index).clamp(-1.0, 1.0);
          return Opacity(
            opacity: 1 - delta.abs() * 0.5,
            child: Transform.scale(scale: 1 - delta.abs() * 0.08, child: child),
          );
        },
        child: LayoutBuilder(
          builder: (context, box) {
            final art = math.min(box.maxHeight * 0.42, 200.0);
            return SingleChildScrollView(
              padding: const EdgeInsets.symmetric(horizontal: 28),
              child: ConstrainedBox(
                constraints: BoxConstraints(minHeight: box.maxHeight),
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    _Illustration(step: step, size: art, number: index + 1, float: float),
                    const SizedBox(height: 28),
                    Text(
                      step.title(l10n),
                      textAlign: TextAlign.center,
                      style: AppTextStyles.title.copyWith(fontSize: 30),
                    ),
                    const SizedBox(height: 12),
                    ConstrainedBox(
                      constraints: const BoxConstraints(maxWidth: 460),
                      child: Text(
                        step.body(l10n),
                        textAlign: TextAlign.center,
                        style: AppTextStyles.body.copyWith(fontSize: 19, color: p.inkSoft, height: 1.4),
                      ),
                    ),
                  ],
                ),
              ),
            );
          },
        ),
      ),
    );
  }
}

/// A big glossy badge with the step's icon, bobbing gently.
class _Illustration extends StatelessWidget {
  const _Illustration({required this.step, required this.size, required this.number, required this.float});

  final _Step step;
  final double size;
  final int number;
  final Animation<double> float;

  @override
  Widget build(BuildContext context) {
    final badge = Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        gradient: RadialGradient(
          center: const Alignment(-0.3, -0.4),
          colors: [Color.lerp(step.color, Colors.white, 0.35)!, step.color],
        ),
        border: Border.all(color: Colors.white, width: 6),
        boxShadow: [
          BoxShadow(color: step.color.withValues(alpha: 0.4), blurRadius: 28, offset: const Offset(0, 12)),
        ],
      ),
      child: Icon(step.icon, size: size * 0.48, color: Colors.white),
    );
    return ExcludeSemantics(
      child: SizedBox(
        width: size + 24,
        height: size + 24,
        child: Stack(
          alignment: Alignment.center,
          children: [
            AnimatedBuilder(
              animation: float,
              builder: (context, child) {
                final t = math.sin(float.value * math.pi * 2);
                return Transform.translate(
                  offset: Offset(0, t * 6),
                  child: Transform.rotate(angle: t * 0.03, child: child),
                );
              },
              child: badge,
            ),
            Positioned(
              top: 4,
              right: 4,
              child: Container(
                width: 44,
                height: 44,
                alignment: Alignment.center,
                decoration: BoxDecoration(
                  color: AppColors.goldLight,
                  shape: BoxShape.circle,
                  border: Border.all(color: Colors.white, width: 3),
                  boxShadow: const [BoxShadow(color: AppColors.shadow, blurRadius: 6, offset: Offset(0, 3))],
                ),
                child: Text('$number', style: AppTextStyles.heading.copyWith(color: AppColors.ink)),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _Dots extends StatelessWidget {
  const _Dots({required this.count, required this.index, required this.color});

  final int count;
  final int index;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final p = context.palette;
    return ExcludeSemantics(
      child: Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          for (var i = 0; i < count; i++)
            AnimatedContainer(
              duration: const Duration(milliseconds: 300),
              curve: Curves.easeOutCubic,
              margin: const EdgeInsets.symmetric(horizontal: 4),
              width: i == index ? 26 : 10,
              height: 10,
              decoration: BoxDecoration(
                color: i == index ? color : p.inkSoft.withValues(alpha: 0.35),
                borderRadius: BorderRadius.circular(5),
              ),
            ),
        ],
      ),
    );
  }
}
