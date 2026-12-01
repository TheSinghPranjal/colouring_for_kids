import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_tts/flutter_tts.dart';

import '../l10n/l10n.dart';
import 'app_settings.dart';

enum Sfx {
  tap('sounds/tap.wav'),
  fill('sounds/fill.wav'),
  brush('sounds/brush.wav'),
  chime('sounds/chime.wav'),
  pop('sounds/pop.wav');

  const Sfx(this.asset);

  final String asset;
}

/// Quiet sound effects, haptics and optional spoken prompts.
///
/// Every call respects the parent settings and swallows platform errors:
/// audio is a nicety and must never break coloring.
class SoundService {
  SoundService(this.settings, {this.enabled = true});

  /// A silent instance for tests.
  SoundService.silent(this.settings) : enabled = false;

  final AppSettings settings;
  final bool enabled;
  final Map<Sfx, AudioPlayer> _players = {};
  FlutterTts? _tts;
  String? _ttsLanguage;

  /// Lets effects, music and other apps' audio mix instead of each new
  /// sound taking audio focus (which would stop the background music).
  static Future<void> configureAudioSession() async {
    try {
      await AudioPlayer.global.setAudioContext(
        AudioContextConfig(focus: AudioContextConfigFocus.mixWithOthers).build(),
      );
    } catch (e) {
      debugPrint('Audio session not configured: $e');
    }
  }

  Future<void> play(Sfx sfx) async {
    if (!enabled || !settings.soundEffects) return;
    try {
      final player = _players[sfx] ??= AudioPlayer()..setPlayerMode(PlayerMode.lowLatency);
      await player.stop();
      await player.setVolume(sfx == Sfx.brush ? 0.25 : 0.55);
      await player.play(AssetSource(sfx.asset));
    } catch (e) {
      debugPrint('Sound unavailable: $e');
    }
  }

  void haptic() {
    if (!enabled || !settings.haptics) return;
    HapticFeedback.selectionClick();
  }

  /// Speaks [text] (already in the app language) in the app language's voice.
  Future<void> say(String text) async {
    if (!enabled || !settings.voicePrompts) return;
    try {
      final tts = _tts ??= FlutterTts();
      final language = AppLanguage.byCode(settings.languageCode).ttsLocale;
      if (_ttsLanguage != language) {
        _ttsLanguage = language;
        await tts.setSpeechRate(0.45);
        await tts.setPitch(1.1);
        // Missing voices fall back to the device default rather than failing.
        if (await tts.isLanguageAvailable(language) == true) await tts.setLanguage(language);
      }
      await tts.stop();
      await tts.speak(text);
    } catch (e) {
      debugPrint('Speech unavailable: $e');
    }
  }

  void dispose() {
    for (final p in _players.values) {
      p.dispose();
    }
    _tts?.stop();
  }
}
