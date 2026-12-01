import 'package:flutter/widgets.dart';

import '../models/coloring_category.dart';
import '../models/coloring_template.dart';
import '../models/drawing_tool.dart';
import '../models/palette_color.dart';
import '../models/sticker.dart';
import 'app_localizations.dart';

export 'app_localizations.dart';

/// A language the app ships with, named in its own script so a parent can
/// always find theirs whatever language is currently showing.
class AppLanguage {
  const AppLanguage(this.code, this.nativeName, this.ttsLocale);

  final String code;
  final String nativeName;

  /// BCP-47 tag handed to text-to-speech.
  final String ttsLocale;

  Locale get locale => Locale(code);

  static const english = AppLanguage('en', 'English', 'en-US');

  static const all = [
    english,
    AppLanguage('hi', 'हिन्दी', 'hi-IN'),
    AppLanguage('es', 'Español', 'es-ES'),
    AppLanguage('fr', 'Français', 'fr-FR'),
    AppLanguage('de', 'Deutsch', 'de-DE'),
  ];

  static AppLanguage byCode(String? code) => all.firstWhere((l) => l.code == code, orElse: () => english);
}

extension L10nContext on BuildContext {
  AppLocalizations get l10n => AppLocalizations.of(this);
}

/// Display names for catalogue and model values.
extension L10nNames on AppLocalizations {
  String templateTitle(TemplateInfo t) => pictureName(t.id);

  String categoryTitle(ColoringCategory c) => categoryName(c.id);

  String colorLabel(PaletteColor c) => colorName(c.id);

  String toolLabel(DrawingTool t) => toolName(t.name);

  String brushSizeLabel(BrushSize s) => brushSizeName(s.name);

  String stickerLabel(StickerKind k) => stickerName(k.name);
}
