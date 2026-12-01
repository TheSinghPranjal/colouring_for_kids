import 'package:flutter/material.dart';

/// Shared home / splash studio artwork and overlay spacing.
class StudioBackground {
  StudioBackground._();

  static const assetPath = 'assets/images/home_studio_bg.jpg';
  static const imageAlignment = Alignment(0, -0.15);

  /// Horizontal inset for bottom controls (buttons, loader).
  static const overlayHorizontal = 28.0;
  static const overlayBottom = 28.0;

  static const overlayPadding = EdgeInsets.fromLTRB(overlayHorizontal, 0, overlayHorizontal, overlayBottom);

  static const menuMaxWidth = 340.0;
}

/// Full-bleed studio illustration used on splash and title screens. In dark
/// mode it is dimmed to a cosy evening look (cross-faded with the theme).
class StudioBackgroundImage extends StatelessWidget {
  const StudioBackgroundImage({super.key, this.semanticsLabel});

  final String? semanticsLabel;

  @override
  Widget build(BuildContext context) {
    final image = Image.asset(
      StudioBackground.assetPath,
      fit: BoxFit.cover,
      alignment: StudioBackground.imageAlignment,
      filterQuality: FilterQuality.high,
    );
    final dark = Theme.of(context).brightness == Brightness.dark;
    final scene = Stack(
      fit: StackFit.expand,
      children: [
        image,
        IgnorePointer(
          child: TweenAnimationBuilder<double>(
            tween: Tween(end: dark ? 1 : 0),
            duration: const Duration(milliseconds: 400),
            curve: Curves.easeInOut,
            builder: (context, t, _) => t == 0
                ? const SizedBox.shrink()
                : DecoratedBox(
                    decoration: BoxDecoration(
                      gradient: LinearGradient(
                        begin: Alignment.topCenter,
                        end: Alignment.bottomCenter,
                        colors: [
                          const Color(0xFF0E1033).withValues(alpha: 0.55 * t),
                          const Color(0xFF0E1033).withValues(alpha: 0.30 * t),
                          const Color(0xFF0E1033).withValues(alpha: 0.45 * t),
                        ],
                      ),
                    ),
                  ),
          ),
        ),
      ],
    );
    if (semanticsLabel == null) return scene;
    return Semantics(header: true, label: semanticsLabel, image: true, child: scene);
  }
}
