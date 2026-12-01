import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';

import 'l10n/l10n.dart';
import 'screens/splash_screen.dart';
import 'services/app_scope.dart';
import 'services/app_settings.dart';
import 'theme/app_theme.dart';

class ColoringApp extends StatefulWidget {
  const ColoringApp({super.key, required this.services});

  final AppServices services;

  @override
  State<ColoringApp> createState() => _ColoringAppState();
}

class _ColoringAppState extends State<ColoringApp> with WidgetsBindingObserver {
  // Built once: rebuilding ThemeData on every settings change would defeat
  // MaterialApp's animated cross-fade between light and dark.
  final _light = AppTheme.light();
  final _dark = AppTheme.dark();

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    widget.services.music.start();
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    widget.services.music.dispose();
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    // Write any debounced saves before the OS may suspend or kill the app.
    if (state == AppLifecycleState.paused ||
        state == AppLifecycleState.inactive ||
        state == AppLifecycleState.detached) {
      widget.services.artworks.flush();
    }
    // Music only while the app is on screen.
    widget.services.music.setForeground(state == AppLifecycleState.resumed);
  }

  static ThemeMode _mode(ThemePreference p) => switch (p) {
    ThemePreference.system => ThemeMode.system,
    ThemePreference.light => ThemeMode.light,
    ThemePreference.dark => ThemeMode.dark,
  };

  @override
  Widget build(BuildContext context) {
    final settings = widget.services.settings;
    return AppScope(
      services: widget.services,
      child: ListenableBuilder(
        listenable: settings,
        builder: (context, _) => MaterialApp(
          onGenerateTitle: (context) => context.l10n.appTitle,
          debugShowCheckedModeBanner: false,
          theme: _light,
          darkTheme: _dark,
          themeMode: _mode(settings.theme),
          themeAnimationDuration: settings.reducedMotion ? Duration.zero : const Duration(milliseconds: 350),
          themeAnimationCurve: Curves.easeInOutCubic,
          locale: AppLanguage.byCode(settings.languageCode).locale,
          supportedLocales: AppLocalizations.supportedLocales,
          localizationsDelegates: const [
            AppLocalizations.delegate,
            GlobalMaterialLocalizations.delegate,
            GlobalWidgetsLocalizations.delegate,
            GlobalCupertinoLocalizations.delegate,
          ],
          home: const SplashScreen(),
        ),
      ),
    );
  }
}
