import 'package:flutter/material.dart';

import '../data/coloring_catalog.dart';
import '../l10n/l10n.dart';
import '../models/coloring_artwork.dart';
import '../services/app_scope.dart';
import '../services/export_flow.dart';
import '../theme/app_colors.dart';
import '../theme/app_palette.dart';
import '../theme/app_text_styles.dart';
import '../widgets/artwork_view.dart';
import '../widgets/kid_buttons.dart';
import '../widgets/kid_dialogs.dart';
import '../widgets/mascot.dart';
import '../widgets/screen_header.dart';
import 'routes.dart';

class MyArtworkScreen extends StatelessWidget {
  const MyArtworkScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final s = AppScope.of(context);
    final width = MediaQuery.sizeOf(context).width;
    final columns = width > 1000 ? 4 : (width > 640 ? 3 : 2);
    return Scaffold(
      backgroundColor: context.palette.galleryBackground,
      body: SafeArea(
        child: Column(
          children: [
            ScreenHeader(title: context.l10n.myArtwork),
            Expanded(
              child: ListenableBuilder(
                listenable: s.artworks,
                builder: (context, _) {
                  final items = s.artworks.all;
                  // Fade between the empty state and the grid (e.g. after deleting the last one).
                  return AnimatedSwitcher(
                    duration: const Duration(milliseconds: 300),
                    child: items.isEmpty ? const _Empty() : _grid(items, columns),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _grid(List<ColoringArtwork> items, int columns) => GridView.builder(
    padding: const EdgeInsets.fromLTRB(18, 4, 18, 32),
    gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
      crossAxisCount: columns,
      mainAxisSpacing: 18,
      crossAxisSpacing: 18,
      childAspectRatio: 0.72,
    ),
    itemCount: items.length,
    itemBuilder: (context, i) => _ArtworkTile(key: ValueKey(items[i].id), artwork: items[i]),
  );
}

class _Empty extends StatelessWidget {
  const _Empty();

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(32),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Mascot(size: 120, animate: !AppScope.of(context).settings.reducedMotion),
            const SizedBox(height: 16),
            Text(
              context.l10n.yourPicturesLiveHere,
              textAlign: TextAlign.center,
              style: AppTextStyles.heading,
            ),
            const SizedBox(height: 20),
            BigPillButton(
              icon: Icons.palette_rounded,
              label: context.l10n.startColoring,
              onTap: () => AppRoutes.categoriesPage(context),
            ),
          ],
        ),
      ),
    );
  }
}

class _ArtworkTile extends StatelessWidget {
  const _ArtworkTile({super.key, required this.artwork});

  final ColoringArtwork artwork;

  Future<void> _delete(BuildContext context) async {
    final s = AppScope.of(context);
    final l10n = context.l10n;
    final yes = await confirmWithChild(
      context,
      question: l10n.throwAwayQuestion,
      icon: Icons.delete_rounded,
      yes: l10n.throwAway,
      no: l10n.keepIt,
    );
    if (yes) await s.artworks.delete(artwork.id);
  }

  Future<void> _share(BuildContext context) async {
    final s = AppScope.of(context);
    final messenger = ScaffoldMessenger.of(context);
    final l10n = context.l10n;
    final box = context.findRenderObject() as RenderBox?;
    final origin = box == null ? null : box.localToGlobal(Offset.zero) & box.size;
    final template = await s.templates.load(artwork.templateId);
    final ok = await ExportFlow.share(
      s,
      template,
      artwork,
      origin: origin,
      title: l10n.pictureName(template.id),
    );
    if (!ok) {
      messenger.showSnackBar(SnackBar(content: Text(l10n.sharingNotAvailable)));
    }
  }

  @override
  Widget build(BuildContext context) {
    final info = ColoringCatalog.template(artwork.templateId);
    if (info == null) return const SizedBox.shrink();
    final l10n = context.l10n;
    final p = context.palette;
    final title = l10n.templateTitle(info);
    return Container(
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(26),
        boxShadow: [BoxShadow(color: p.shadow, blurRadius: 12, offset: const Offset(0, 5))],
      ),
      padding: const EdgeInsets.fromLTRB(10, 10, 10, 8),
      child: Column(
        children: [
          Expanded(
            child: Semantics(
              button: true,
              label: l10n.lookAtPicture(title),
              excludeSemantics: true,
              child: Squishy(
                onTap: () => AppRoutes.previewPage(context, artwork.id),
                // The picture itself stays on white paper in dark mode.
                child: DecoratedBox(
                  decoration: BoxDecoration(color: AppColors.paper, borderRadius: BorderRadius.circular(18)),
                  child: Padding(
                    padding: const EdgeInsets.all(4),
                    child: ArtworkView(templateId: artwork.templateId, artwork: artwork),
                  ),
                ),
              ),
            ),
          ),
          const SizedBox(height: 4),
          Text(
            title,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: AppTextStyles.label.copyWith(fontSize: 18),
          ),
          const SizedBox(height: 6),
          FittedBox(
            child: Row(
              children: [
                RoundIconButton(
                  icon: Icons.brush_rounded,
                  tooltip: l10n.continueColoringTooltip,
                  size: 44,
                  color: AppColors.mint,
                  iconColor: AppColors.ink,
                  onTap: () => AppRoutes.studioPage(context, artwork.templateId, artworkId: artwork.id),
                ),
                const SizedBox(width: 6),
                RoundIconButton(
                  icon: Icons.visibility_rounded,
                  tooltip: l10n.preview,
                  size: 44,
                  onTap: () => AppRoutes.previewPage(context, artwork.id),
                ),
                const SizedBox(width: 6),
                Builder(
                  builder: (c) => RoundIconButton(
                    icon: Icons.ios_share_rounded,
                    tooltip: l10n.share,
                    size: 44,
                    onTap: () => _share(c),
                  ),
                ),
                const SizedBox(width: 6),
                RoundIconButton(
                  icon: Icons.delete_outline_rounded,
                  tooltip: l10n.delete,
                  size: 44,
                  iconColor: AppColors.coralDeep,
                  onTap: () => _delete(context),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
