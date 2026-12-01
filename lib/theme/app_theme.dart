import 'package:flutter/material.dart';

import 'app_colors.dart';
import 'app_palette.dart';
import 'app_text_styles.dart';

class AppTheme {
  AppTheme._();

  static ThemeData light() => _build(Brightness.light, AppPalette.light);

  static ThemeData dark() => _build(Brightness.dark, AppPalette.dark);

  static ThemeData _build(Brightness brightness, AppPalette p) {
    final scheme = ColorScheme.fromSeed(
      seedColor: AppColors.skyDeep,
      brightness: brightness,
      primary: AppColors.skyDeep,
      secondary: AppColors.coral,
      surface: p.background,
      onSurface: p.ink,
    );
    final text = TextTheme(
      displaySmall: AppTextStyles.display,
      headlineSmall: AppTextStyles.title,
      titleLarge: AppTextStyles.heading,
      titleMedium: AppTextStyles.label,
      bodyLarge: AppTextStyles.body,
      bodyMedium: AppTextStyles.body,
      bodySmall: AppTextStyles.caption,
      labelLarge: AppTextStyles.button,
    ).apply(bodyColor: p.ink, displayColor: p.ink);
    return ThemeData(
      useMaterial3: true,
      brightness: brightness,
      colorScheme: scheme,
      extensions: [p],
      fontFamily: AppTextStyles.family,
      scaffoldBackgroundColor: p.background,
      textTheme: text,
      iconTheme: IconThemeData(color: p.ink),
      listTileTheme: ListTileThemeData(
        iconColor: p.ink,
        textColor: p.ink,
        subtitleTextStyle: AppTextStyles.caption.copyWith(color: p.inkSoft),
      ),
      cardTheme: CardThemeData(color: p.surface, elevation: 0),
      dialogTheme: DialogThemeData(
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(28)),
        titleTextStyle: AppTextStyles.heading.copyWith(color: p.ink),
        contentTextStyle: AppTextStyles.body.copyWith(color: p.ink),
      ),
      bottomSheetTheme: BottomSheetThemeData(backgroundColor: p.background),
      snackBarTheme: const SnackBarThemeData(behavior: SnackBarBehavior.floating),
      tooltipTheme: const TooltipThemeData(waitDuration: Duration(milliseconds: 400)),
      switchTheme: SwitchThemeData(
        thumbColor: WidgetStateProperty.resolveWith(
          (s) => s.contains(WidgetState.selected) ? Colors.white : null,
        ),
        trackColor: WidgetStateProperty.resolveWith(
          (s) => s.contains(WidgetState.selected) ? AppColors.mintDeep : null,
        ),
      ),
      segmentedButtonTheme: SegmentedButtonThemeData(
        style: ButtonStyle(
          foregroundColor: WidgetStateProperty.resolveWith(
            (s) => s.contains(WidgetState.selected) ? p.onSelected : p.ink,
          ),
          backgroundColor: WidgetStateProperty.resolveWith(
            (s) => s.contains(WidgetState.selected) ? p.selected : Colors.transparent,
          ),
          animationDuration: const Duration(milliseconds: 220),
        ),
      ),
      pageTransitionsTheme: const PageTransitionsTheme(
        builders: {
          TargetPlatform.android: FadeForwardsPageTransitionsBuilder(),
          TargetPlatform.iOS: CupertinoPageTransitionsBuilder(),
          TargetPlatform.macOS: CupertinoPageTransitionsBuilder(),
          TargetPlatform.windows: FadeForwardsPageTransitionsBuilder(),
          TargetPlatform.linux: FadeForwardsPageTransitionsBuilder(),
        },
      ),
    );
  }
}
