import 'dart:io';

import 'package:colouring_for_kids/app.dart';
import 'package:colouring_for_kids/data/coloring_catalog.dart';
import 'package:colouring_for_kids/data/template_repository.dart';
import 'package:colouring_for_kids/l10n/l10n.dart';
import 'package:colouring_for_kids/models/drawing_tool.dart';
import 'package:colouring_for_kids/models/palette_color.dart';
import 'package:colouring_for_kids/models/sticker.dart';
import 'package:colouring_for_kids/screens/coloring_studio_screen.dart';
import 'package:colouring_for_kids/screens/how_to_play_screen.dart';
import 'package:colouring_for_kids/screens/parent_settings_screen.dart';
import 'package:colouring_for_kids/services/app_scope.dart';
import 'package:colouring_for_kids/services/app_settings.dart';
import 'package:colouring_for_kids/theme/app_theme.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'helpers.dart';

void main() {
  late Directory tmp;

  setUp(() => tmp = Directory.systemTemp.createTempSync('l10n_test'));
  tearDown(() {
    tmp.deleteSync(recursive: true);
    // Asset loads started inside one widget test's fake-async zone (e.g. hub
    // cover pictures) can stay pending in the bundle cache; never reuse them.
    rootBundle.clear();
  });

  group('translations', () {
    test('every shipped language has a delegate-backed locale', () {
      expect(
        AppLanguage.all.map((l) => l.code).toSet(),
        AppLocalizations.supportedLocales.map((l) => l.languageCode).toSet(),
      );
      expect(AppLanguage.byCode(null).code, 'en', reason: 'English is the default');
      expect(AppLanguage.byCode('xx').code, 'en');
    });

    for (final locale in AppLocalizations.supportedLocales) {
      test('${locale.languageCode}: every catalogue and model value has a real name', () {
        final l = lookupAppLocalizations(locale);
        // A missing case falls through to `other`, which echoes the raw id.
        void named(String id, String name) =>
            expect(name, isNot(id), reason: '$id in ${locale.languageCode}');
        for (final t in ColoringCatalog.allTemplates) {
          named(t.id, l.templateTitle(t));
        }
        for (final c in ColoringCatalog.categories) {
          named(c.id, l.categoryTitle(c));
        }
        for (final c in [...kBasicPalette, ...kExtendedPalette]) {
          named(c.id, l.colorLabel(c));
        }
        for (final t in DrawingTool.values) {
          named(t.name, l.toolLabel(t));
        }
        for (final s in BrushSize.values) {
          named(s.name, l.brushSizeLabel(s));
        }
        for (final k in StickerKind.values) {
          named(k.name, l.stickerLabel(k));
        }
      });
    }

    test('English picture names match the catalogue titles', () {
      final l = lookupAppLocalizations(const Locale('en'));
      for (final t in ColoringCatalog.allTemplates) {
        expect(l.templateTitle(t), t.title);
      }
    });
  });

  test('language, theme and music persist; defaults are English, auto theme, music on', () async {
    final file = File('${tmp.path}/settings.json');
    final s = await AppSettings.load(file);
    expect(s.languageCode, 'en');
    expect(s.theme, ThemePreference.system);
    expect(s.music, isTrue);
    expect(s.haptics, isTrue);
    s.update((x) {
      x.languageCode = 'hi';
      x.theme = ThemePreference.dark;
      x.music = false;
      x.haptics = false;
    });
    await Future<void>.delayed(const Duration(milliseconds: 50));
    final again = await AppSettings.load(file);
    expect(again.languageCode, 'hi');
    expect(again.theme, ThemePreference.dark);
    expect(again.music, isFalse);
    expect(again.haptics, isFalse);
  });

  Future<AppServices> boot(WidgetTester tester) async {
    final services = testServices(tmp);
    await tester.runAsync(() async {
      await loadAppFonts();
      await services.artworks.load();
    });
    tester.view.physicalSize = const Size(1080, 2340);
    tester.view.devicePixelRatio = 2.75;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(ColoringApp(services: services));
    await tester.pumpAndSettle();
    return services;
  }

  testWidgets('changing the language and theme updates the running app', (tester) async {
    final services = await boot(tester);
    expect(find.bySemanticsLabel('Play'), findsOneWidget);
    expect(Theme.of(tester.element(find.bySemanticsLabel('Play'))).brightness, Brightness.light);

    services.settings.update((s) {
      s.languageCode = 'hi';
      s.theme = ThemePreference.dark;
    });
    await tester.pumpAndSettle();
    expect(find.bySemanticsLabel('खेलें'), findsOneWidget);
    expect(find.bySemanticsLabel('Play'), findsNothing);
    expect(Theme.of(tester.element(find.bySemanticsLabel('खेलें'))).brightness, Brightness.dark);
    expect(tester.takeException(), isNull);

    // The Pick a Picture hub in the night theme, in Hindi.
    await tester.tap(find.bySemanticsLabel('खेलें'));
    await tester.pumpAndSettle();
    expect(find.text('चित्र चुनें'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  Widget host(
    AppServices services,
    Widget home, {
    required Locale locale,
    ThemeMode mode = ThemeMode.light,
  }) => AppScope(
    services: services,
    child: MaterialApp(
      theme: AppTheme.light(),
      darkTheme: AppTheme.dark(),
      themeMode: mode,
      locale: locale,
      localizationsDelegates: AppLocalizations.localizationsDelegates,
      supportedLocales: AppLocalizations.supportedLocales,
      home: home,
    ),
  );

  testWidgets('settings and how-to-play lay out in every language and both themes', (tester) async {
    final services = testServices(tmp);
    await tester.runAsync(loadAppFonts);
    tester.view.physicalSize = const Size(320, 568);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    for (final locale in AppLocalizations.supportedLocales) {
      for (final mode in [ThemeMode.light, ThemeMode.dark]) {
        final why = '${locale.languageCode} $mode';
        await tester.pumpWidget(host(services, const ParentSettingsScreen(), locale: locale, mode: mode));
        await tester.pumpAndSettle();
        expect(tester.takeException(), isNull, reason: 'settings $why');
        for (final lang in AppLanguage.all) {
          expect(find.text(lang.nativeName), findsOneWidget, reason: why);
        }
        await tester.drag(find.byType(Scrollable).first, const Offset(0, -3000));
        await tester.pumpAndSettle();
        expect(tester.takeException(), isNull, reason: 'settings scrolled $why');

        await tester.pumpWidget(host(services, const HowToPlayScreen(), locale: locale, mode: mode));
        await tester.pumpAndSettle();
        final l = lookupAppLocalizations(locale);
        for (var i = 0; i < 5; i++) {
          await tester.tap(find.bySemanticsLabel(l.next));
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull, reason: 'how to play page ${i + 2} $why');
        }
        expect(find.bySemanticsLabel(l.letsPlay), findsOneWidget, reason: why);
      }
    }
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('the studio fits a small phone in every language', (tester) async {
    final repo = TemplateRepository();
    final services = testServices(tmp, templates: repo);
    await tester.runAsync(() async {
      await loadAppFonts();
      await repo.load('car');
      await services.artworks.load();
    });
    tester.view.physicalSize = const Size(320, 568);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    for (final locale in AppLocalizations.supportedLocales) {
      await tester.pumpWidget(const SizedBox());
      await tester.pumpWidget(
        host(
          services,
          const ColoringStudioScreen(templateId: 'car'),
          locale: locale,
          mode: ThemeMode.dark,
        ),
      );
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull, reason: 'studio in ${locale.languageCode}');
      expect(find.bySemanticsLabel(lookupAppLocalizations(locale).save), findsOneWidget);
    }
  });
}
