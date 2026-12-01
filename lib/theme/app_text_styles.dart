import 'package:flutter/painting.dart';

/// Baloo 2 is bundled as a variable font, so weight is set via its axis.
class AppTextStyles {
  AppTextStyles._();

  static const family = 'Baloo2';

  /// Colour is left unset so text follows the theme (light or dark); pass
  /// one only for text that always sits on a fixed colour.
  static TextStyle _w(double size, double weight, {Color? color, double height = 1.1}) => TextStyle(
    fontFamily: family,
    fontSize: size,
    height: height,
    color: color,
    fontWeight: weight >= 700 ? FontWeight.w700 : FontWeight.w500,
    fontVariations: [FontVariation('wght', weight)],
  );

  static final display = _w(40, 800);
  static final title = _w(28, 800);
  static final heading = _w(22, 700);
  static final button = _w(20, 700);
  static final label = _w(16, 600);
  static final body = _w(17, 500, height: 1.3);
  static final caption = _w(14, 600);
}
