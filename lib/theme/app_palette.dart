import 'package:flutter/material.dart';

import 'app_colors.dart';

/// Colours that change between light and dark mode. Brand accents (coral,
/// mint, sky…) stay in [AppColors]; anything a surface or text sits on
/// comes from here via `context.palette`.
@immutable
class AppPalette extends ThemeExtension<AppPalette> {
  const AppPalette({
    required this.background,
    required this.surface,
    required this.surfaceMuted,
    required this.galleryBackground,
    required this.ink,
    required this.inkSoft,
    required this.shadow,
    required this.outline,
    required this.selected,
    required this.onSelected,
    required this.success,
    required this.notice,
    required this.veil,
  });

  /// Page background behind lists and settings.
  final Color background;

  /// Cards, buttons and bars.
  final Color surface;

  /// The quieter backdrop around the colouring canvas.
  final Color surfaceMuted;

  /// My Artwork page background.
  final Color galleryBackground;
  final Color ink;
  final Color inkSoft;
  final Color shadow;
  final Color outline;

  /// Highlight behind the chosen tool / mode / size, and the text on it.
  final Color selected;
  final Color onSelected;

  /// Save-result banners.
  final Color success;
  final Color notice;

  /// Translucent layer shown over the studio while saving.
  final Color veil;

  static const light = AppPalette(
    background: AppColors.cream,
    surface: AppColors.card,
    surfaceMuted: AppColors.studioBackground,
    galleryBackground: Color(0xFFF3EEFF),
    ink: AppColors.ink,
    inkSoft: AppColors.inkSoft,
    shadow: AppColors.shadow,
    outline: AppColors.shadow,
    selected: AppColors.butter,
    onSelected: AppColors.ink,
    success: AppColors.mint,
    notice: AppColors.butter,
    veil: Color(0x99FFFFFF),
  );

  static const dark = AppPalette(
    background: Color(0xFF17142A),
    surface: Color(0xFF27223F),
    surfaceMuted: Color(0xFF1D1933),
    galleryBackground: Color(0xFF1B1731),
    ink: Color(0xFFF3F0FF),
    inkSoft: Color(0xFFB9B2D6),
    shadow: Color(0x66000000),
    outline: Color(0x33FFFFFF),
    selected: Color(0xFFFFD866),
    onSelected: AppColors.ink,
    success: Color(0xFF235C49),
    notice: Color(0xFF5E4F1A),
    veil: Color(0x99100D20),
  );

  bool get isDark => background.computeLuminance() < 0.2;

  @override
  AppPalette copyWith({
    Color? background,
    Color? surface,
    Color? surfaceMuted,
    Color? galleryBackground,
    Color? ink,
    Color? inkSoft,
    Color? shadow,
    Color? outline,
    Color? selected,
    Color? onSelected,
    Color? success,
    Color? notice,
    Color? veil,
  }) => AppPalette(
    background: background ?? this.background,
    surface: surface ?? this.surface,
    surfaceMuted: surfaceMuted ?? this.surfaceMuted,
    galleryBackground: galleryBackground ?? this.galleryBackground,
    ink: ink ?? this.ink,
    inkSoft: inkSoft ?? this.inkSoft,
    shadow: shadow ?? this.shadow,
    outline: outline ?? this.outline,
    selected: selected ?? this.selected,
    onSelected: onSelected ?? this.onSelected,
    success: success ?? this.success,
    notice: notice ?? this.notice,
    veil: veil ?? this.veil,
  );

  @override
  AppPalette lerp(AppPalette? other, double t) {
    if (other == null) return this;
    Color l(Color a, Color b) => Color.lerp(a, b, t)!;
    return AppPalette(
      background: l(background, other.background),
      surface: l(surface, other.surface),
      surfaceMuted: l(surfaceMuted, other.surfaceMuted),
      galleryBackground: l(galleryBackground, other.galleryBackground),
      ink: l(ink, other.ink),
      inkSoft: l(inkSoft, other.inkSoft),
      shadow: l(shadow, other.shadow),
      outline: l(outline, other.outline),
      selected: l(selected, other.selected),
      onSelected: l(onSelected, other.onSelected),
      success: l(success, other.success),
      notice: l(notice, other.notice),
      veil: l(veil, other.veil),
    );
  }
}

extension AppPaletteContext on BuildContext {
  AppPalette get palette => Theme.of(this).extension<AppPalette>() ?? AppPalette.light;
}
