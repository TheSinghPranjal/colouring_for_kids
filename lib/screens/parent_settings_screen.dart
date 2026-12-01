import 'package:flutter/material.dart';

import '../l10n/l10n.dart';
import '../models/drawing_tool.dart';
import '../services/app_scope.dart';
import '../services/app_settings.dart';
import '../services/sound_service.dart';
import '../theme/app_colors.dart';
import '../theme/app_palette.dart';
import '../theme/app_text_styles.dart';
import '../widgets/screen_header.dart';
import 'routes.dart';

/// The Parent Zone. Reached only through the grown-up gate.
class ParentSettingsScreen extends StatelessWidget {
  const ParentSettingsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final s = AppScope.of(context);
    final settings = s.settings;
    final l10n = context.l10n;
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            ScreenHeader(title: l10n.settingsTitle),
            Expanded(
              child: ListenableBuilder(
                listenable: Listenable.merge([settings, s.artworks]),
                builder: (context, _) {
                  final sections = [
                    _Section(l10n.sectionLanguage, Icons.translate_rounded, [
                      _LanguagePicker(
                        selected: settings.languageCode,
                        onChanged: (code) => settings.update((x) => x.languageCode = code),
                      ),
                      _Note(l10n.languageNote),
                    ]),
                    _Section(l10n.sectionAppearance, Icons.palette_outlined, [
                      Padding(
                        padding: const EdgeInsets.fromLTRB(12, 12, 12, 4),
                        child: SizedBox(
                          width: double.infinity,
                          child: SegmentedButton<ThemePreference>(
                            showSelectedIcon: false,
                            segments: [
                              ButtonSegment(
                                value: ThemePreference.system,
                                icon: const Icon(Icons.brightness_auto_rounded),
                                label: Text(l10n.themeSystem),
                              ),
                              ButtonSegment(
                                value: ThemePreference.light,
                                icon: const Icon(Icons.light_mode_rounded),
                                label: Text(l10n.themeLight),
                              ),
                              ButtonSegment(
                                value: ThemePreference.dark,
                                icon: const Icon(Icons.dark_mode_rounded),
                                label: Text(l10n.themeDark),
                              ),
                            ],
                            selected: {settings.theme},
                            onSelectionChanged: (v) => settings.update((x) => x.theme = v.first),
                          ),
                        ),
                      ),
                      _Note(switch (settings.theme) {
                        ThemePreference.system => l10n.themeSystemNote,
                        ThemePreference.light => l10n.themeLightNote,
                        ThemePreference.dark => l10n.themeDarkNote,
                      }),
                    ]),
                    _Section(l10n.sectionSoundAndFeel, Icons.music_note_rounded, [
                      _Toggle(
                        icon: Icons.music_note_rounded,
                        title: l10n.music,
                        subtitle: l10n.musicNote,
                        value: settings.music,
                        onChanged: (v) => settings.update((x) => x.music = v),
                      ),
                      _Toggle(
                        icon: Icons.volume_up_rounded,
                        title: l10n.soundEffects,
                        subtitle: l10n.soundEffectsNote,
                        value: settings.soundEffects,
                        onChanged: (v) {
                          settings.update((x) => x.soundEffects = v);
                          s.sound.play(Sfx.tap); // A sample, heard only when turned on.
                        },
                      ),
                      _Toggle(
                        icon: Icons.record_voice_over_rounded,
                        title: l10n.spokenPrompts,
                        subtitle: l10n.spokenPromptsNote,
                        value: settings.voicePrompts,
                        onChanged: (v) => settings.update((x) => x.voicePrompts = v),
                      ),
                      _Toggle(
                        icon: Icons.vibration_rounded,
                        title: l10n.vibration,
                        subtitle: l10n.vibrationNote,
                        value: settings.haptics,
                        onChanged: (v) {
                          settings.update((x) => x.haptics = v);
                          s.sound.haptic(); // A sample, felt only when turned on.
                        },
                      ),
                      _Toggle(
                        icon: Icons.animation_rounded,
                        title: l10n.reduceMotion,
                        subtitle: l10n.reduceMotionNote,
                        value: settings.reducedMotion,
                        onChanged: (v) => settings.update((x) => x.reducedMotion = v),
                      ),
                    ]),
                    _Section(l10n.sectionHelp, Icons.lightbulb_outline_rounded, [
                      ListTile(
                        leading: const _TileIcon(Icons.menu_book_rounded, color: AppColors.skyDeep),
                        title: Text(l10n.howToPlay),
                        subtitle: Text(l10n.howToPlayNote),
                        trailing: const Icon(Icons.chevron_right_rounded),
                        onTap: () => AppRoutes.howToPlayPage(context),
                      ),
                      _Toggle(
                        icon: Icons.touch_app_rounded,
                        title: l10n.demonstration,
                        subtitle: l10n.demonstrationNote,
                        value: settings.demonstrations,
                        onChanged: (v) => settings.update((x) => x.demonstrations = v),
                      ),
                      ListTile(
                        leading: const _TileIcon(Icons.replay_rounded),
                        title: Text(l10n.showDemoAgain),
                        onTap: () {
                          settings.update((x) {
                            x.demoSeen = false;
                            x.demonstrations = true;
                          });
                          ScaffoldMessenger.of(context)
                            ..hideCurrentSnackBar()
                            ..showSnackBar(SnackBar(content: Text(l10n.demoWillPlay)));
                        },
                      ),
                      _Toggle(
                        icon: Icons.auto_awesome_rounded,
                        title: l10n.automaticHints,
                        subtitle: l10n.automaticHintsNote,
                        value: settings.hints,
                        onChanged: (v) => settings.update((x) => x.hints = v),
                      ),
                    ]),
                    _Section(l10n.sectionAgeMode, Icons.child_care_rounded, [
                      Padding(
                        padding: const EdgeInsets.all(12),
                        child: SizedBox(
                          width: double.infinity,
                          child: SegmentedButton<AgeMode>(
                            showSelectedIcon: false,
                            segments: [
                              ButtonSegment(
                                value: AgeMode.littleArtist,
                                label: Text(
                                  '${l10n.ageLittleArtist}\n${l10n.ageLittleArtistAges}',
                                  textAlign: TextAlign.center,
                                ),
                              ),
                              ButtonSegment(
                                value: AgeMode.creativeExplorer,
                                label: Text(
                                  '${l10n.ageCreativeExplorer}\n${l10n.ageCreativeExplorerAges}',
                                  textAlign: TextAlign.center,
                                ),
                              ),
                            ],
                            selected: {settings.ageMode},
                            onSelectionChanged: (v) => settings.update((x) => x.ageMode = v.first),
                          ),
                        ),
                      ),
                      _Note(settings.isLittle ? l10n.ageLittleNote : l10n.ageExplorerNote),
                    ]),
                    _Section(l10n.sectionCreativeTools, Icons.brush_rounded, [
                      _Toggle(
                        icon: Icons.edit_rounded,
                        title: l10n.drawingTools,
                        subtitle: l10n.drawingToolsNote,
                        value: settings.drawingTools,
                        onChanged: (v) => settings.update((x) => x.drawingTools = v),
                      ),
                      _Toggle(
                        icon: Icons.star_rounded,
                        title: l10n.stickers,
                        subtitle: l10n.stickersNote,
                        value: settings.stickers,
                        onChanged: (v) => settings.update((x) => x.stickers = v),
                      ),
                      Padding(
                        padding: const EdgeInsets.fromLTRB(16, 8, 12, 12),
                        child: Wrap(
                          spacing: 12,
                          runSpacing: 8,
                          crossAxisAlignment: WrapCrossAlignment.center,
                          alignment: WrapAlignment.spaceBetween,
                          children: [
                            Text(l10n.defaultBrushSize, style: AppTextStyles.body),
                            SegmentedButton<BrushSize>(
                              showSelectedIcon: false,
                              segments: [
                                for (final b in BrushSize.values)
                                  ButtonSegment(value: b, label: Text(l10n.brushSizeLabel(b))),
                              ],
                              selected: {settings.defaultBrushSize},
                              onSelectionChanged: (v) => settings.update((x) => x.defaultBrushSize = v.first),
                            ),
                          ],
                        ),
                      ),
                    ]),
                    _Section(l10n.sectionStorage, Icons.folder_rounded, [
                      ListTile(
                        leading: const _TileIcon(Icons.folder_rounded),
                        title: Text(l10n.picturesSavedOnDevice(s.artworks.all.length)),
                        subtitle: Text(l10n.storageNote),
                      ),
                      ListTile(
                        leading: const _TileIcon(Icons.delete_forever_rounded, color: AppColors.coralDeep),
                        title: Text(l10n.deleteAllArtwork),
                        subtitle: Text(l10n.deleteAllNote),
                        onTap: () => _confirmDeleteAll(context),
                      ),
                    ]),
                    _Section(l10n.sectionPrivacy, Icons.shield_outlined, [_Note(l10n.privacyNote)]),
                  ];
                  return ListView.builder(
                    padding: const EdgeInsets.fromLTRB(16, 0, 16, 32),
                    itemCount: sections.length,
                    itemBuilder: (context, i) =>
                        _Reveal(index: i, enabled: !settings.reducedMotion, child: sections[i]),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }

  Future<void> _confirmDeleteAll(BuildContext context) async {
    final s = AppScope.of(context);
    final l10n = context.l10n;
    final yes = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(l10n.deleteAllQuestion),
        content: Text(l10n.deleteAllWarning),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context, false), child: Text(l10n.cancel)),
          FilledButton(
            style: FilledButton.styleFrom(backgroundColor: AppColors.coralDeep),
            onPressed: () => Navigator.pop(context, true),
            child: Text(l10n.deleteAll),
          ),
        ],
      ),
    );
    if (yes == true) await s.artworks.deleteAll();
  }
}

/// Every language, each named in its own script.
class _LanguagePicker extends StatelessWidget {
  const _LanguagePicker({required this.selected, required this.onChanged});

  final String selected;
  final ValueChanged<String> onChanged;

  @override
  Widget build(BuildContext context) {
    final p = context.palette;
    return Padding(
      padding: const EdgeInsets.fromLTRB(12, 14, 12, 4),
      child: Wrap(
        spacing: 10,
        runSpacing: 10,
        children: [
          for (final lang in AppLanguage.all)
            ChoiceChip(
              label: Text(lang.nativeName),
              selected: lang.code == selected,
              showCheckmark: true,
              checkmarkColor: p.onSelected,
              selectedColor: p.selected,
              backgroundColor: p.surface,
              side: BorderSide(color: lang.code == selected ? p.onSelected : p.outline, width: 1.5),
              shape: const StadiumBorder(),
              labelStyle: AppTextStyles.label.copyWith(color: lang.code == selected ? p.onSelected : p.ink),
              padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 6),
              onSelected: (_) => onChanged(lang.code),
            ),
        ],
      ),
    );
  }
}

class _Toggle extends StatelessWidget {
  const _Toggle({
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.value,
    required this.onChanged,
  });

  final IconData icon;
  final String title;
  final String subtitle;
  final bool value;
  final ValueChanged<bool> onChanged;

  @override
  Widget build(BuildContext context) => SwitchListTile(
    secondary: _TileIcon(icon, color: value ? AppColors.mintDeep : null),
    title: Text(title),
    subtitle: Text(subtitle),
    value: value,
    onChanged: onChanged,
  );
}

class _TileIcon extends StatelessWidget {
  const _TileIcon(this.icon, {this.color});

  final IconData icon;
  final Color? color;

  @override
  Widget build(BuildContext context) {
    final c = color ?? context.palette.inkSoft;
    return AnimatedContainer(
      duration: const Duration(milliseconds: 220),
      curve: Curves.easeOut,
      width: 40,
      height: 40,
      decoration: BoxDecoration(color: c.withValues(alpha: 0.14), borderRadius: BorderRadius.circular(12)),
      child: Icon(icon, color: c, size: 22),
    );
  }
}

class _Section extends StatelessWidget {
  const _Section(this.title, this.icon, this.children);

  final String title;
  final IconData icon;
  final List<Widget> children;

  @override
  Widget build(BuildContext context) {
    final p = context.palette;
    return Padding(
      padding: const EdgeInsets.only(top: 18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Padding(
            padding: const EdgeInsets.only(left: 8, bottom: 6),
            child: Row(
              children: [
                Icon(icon, size: 22, color: p.inkSoft),
                const SizedBox(width: 8),
                Expanded(child: Text(title, style: AppTextStyles.heading)),
              ],
            ),
          ),
          Card(
            color: p.surface,
            elevation: 0,
            margin: EdgeInsets.zero,
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(22)),
            clipBehavior: Clip.antiAlias,
            // Grows and shrinks smoothly when notes change length.
            child: AnimatedSize(
              duration: const Duration(milliseconds: 250),
              curve: Curves.easeOutCubic,
              alignment: Alignment.topCenter,
              child: Column(children: children),
            ),
          ),
        ],
      ),
    );
  }
}

class _Note extends StatelessWidget {
  const _Note(this.text);

  final String text;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.fromLTRB(16, 4, 16, 14),
    child: AnimatedSwitcher(
      duration: const Duration(milliseconds: 220),
      child: SizedBox(
        key: ValueKey(text),
        width: double.infinity,
        child: Text(
          text,
          style: AppTextStyles.caption.copyWith(color: context.palette.inkSoft, height: 1.35),
        ),
      ),
    ),
  );
}

/// Sections rise and fade in one after another when the page opens.
class _Reveal extends StatefulWidget {
  const _Reveal({required this.index, required this.enabled, required this.child});

  final int index;
  final bool enabled;
  final Widget child;

  @override
  State<_Reveal> createState() => _RevealState();
}

class _RevealState extends State<_Reveal> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(
    vsync: this,
    duration: Duration(milliseconds: 380 + 60 * widget.index.clamp(0, 6)),
    value: widget.enabled ? 0 : 1,
  );
  late final Animation<double> _t = CurvedAnimation(
    parent: _c,
    curve: Interval(0.16 * widget.index.clamp(0, 6) / (1 + 0.16 * 6), 1, curve: Curves.easeOutCubic),
  );

  @override
  void initState() {
    super.initState();
    if (widget.enabled) _c.forward();
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => FadeTransition(
    opacity: _t,
    child: SlideTransition(
      position: Tween(begin: const Offset(0, 0.06), end: Offset.zero).animate(_t),
      child: widget.child,
    ),
  );
}
