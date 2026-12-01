import 'dart:async';

import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/foundation.dart';

import 'app_settings.dart';

/// A quiet looping background tune.
///
/// Plays only while the Music setting is on and the app is in the
/// foreground, and fades in and out instead of cutting abruptly. Audio
/// failures are logged and ignored: music must never break colouring.
class MusicService {
  MusicService(this.settings, {this.enabled = true}) {
    settings.addListener(_sync);
  }

  /// A silent instance for tests.
  MusicService.silent(this.settings) : enabled = false;

  static const asset = 'sounds/music_loop.wav';
  static const volume = 0.28;
  static const _fade = Duration(milliseconds: 700);
  static const _fadeSteps = 14;

  final AppSettings settings;
  final bool enabled;

  AudioPlayer? _player;
  Timer? _fadeTimer;
  bool _foreground = true;
  bool _playing = false;

  bool get _shouldPlay => enabled && settings.music && _foreground;

  /// Starts the music if the settings allow it.
  Future<void> start() => _sync();

  /// Called from the app lifecycle observer.
  void setForeground(bool foreground) {
    if (_foreground == foreground) return;
    _foreground = foreground;
    // Going to the background must be instant: there may be no frames left
    // to fade with.
    if (!foreground) {
      _fadeTimer?.cancel();
      _playing = false;
      _player?.pause().catchError((Object e) => debugPrint('Music pause failed: $e'));
      return;
    }
    _sync();
  }

  Future<void> _sync() async {
    if (_shouldPlay == _playing) return;
    _playing = _shouldPlay;
    try {
      if (_playing) {
        final p = _player ??= await _create();
        switch (p.state) {
          case PlayerState.playing:
            break; // Still fading out: just fade back up from here.
          case PlayerState.paused:
            await p.setVolume(0);
            await p.resume();
          case PlayerState.stopped || PlayerState.completed || PlayerState.disposed:
            await p.play(AssetSource(asset), volume: 0);
        }
        _fadeTo(volume);
      } else {
        _fadeTo(
          0,
          then: () {
            _player?.pause();
          },
        );
      }
    } catch (e) {
      debugPrint('Music unavailable: $e');
    }
  }

  Future<AudioPlayer> _create() async {
    final p = AudioPlayer(playerId: 'background_music');
    await p.setReleaseMode(ReleaseMode.loop);
    return p;
  }

  void _fadeTo(double target, {VoidCallback? then}) {
    _fadeTimer?.cancel();
    final p = _player;
    if (p == null) return;
    final from = p.volume;
    var step = 0;
    _fadeTimer = Timer.periodic(_fade ~/ _fadeSteps, (t) {
      step++;
      final x = step / _fadeSteps;
      // Ease in-out so the change is hard to notice.
      final eased = x * x * (3 - 2 * x);
      p.setVolume(from + (target - from) * eased).catchError((Object _) {});
      if (step >= _fadeSteps) {
        t.cancel();
        then?.call();
      }
    });
  }

  void dispose() {
    settings.removeListener(_sync);
    _fadeTimer?.cancel();
    _player?.dispose();
  }
}
