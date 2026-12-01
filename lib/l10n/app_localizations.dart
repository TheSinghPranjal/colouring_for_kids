import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/intl.dart' as intl;

import 'app_localizations_de.dart';
import 'app_localizations_en.dart';
import 'app_localizations_es.dart';
import 'app_localizations_fr.dart';
import 'app_localizations_hi.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of AppLocalizations
/// returned by `AppLocalizations.of(context)`.
///
/// Applications need to include `AppLocalizations.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'l10n/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: AppLocalizations.localizationsDelegates,
///   supportedLocales: AppLocalizations.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the AppLocalizations.supportedLocales
/// property.
abstract class AppLocalizations {
  AppLocalizations(String locale) : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations)!;
  }

  static const LocalizationsDelegate<AppLocalizations> delegate = _AppLocalizationsDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegate, GlobalCupertinoLocalizations.delegate,
  /// and GlobalWidgetsLocalizations.delegate.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates = <LocalizationsDelegate<dynamic>>[
    delegate,
    GlobalMaterialLocalizations.delegate,
    GlobalCupertinoLocalizations.delegate,
    GlobalWidgetsLocalizations.delegate,
  ];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[
    Locale('de'),
    Locale('en'),
    Locale('es'),
    Locale('fr'),
    Locale('hi'),
  ];

  /// App name.
  ///
  /// In en, this message translates to:
  /// **'Color Sprout'**
  String get appTitle;

  /// No description provided for @back.
  ///
  /// In en, this message translates to:
  /// **'Back'**
  String get back;

  /// No description provided for @cancel.
  ///
  /// In en, this message translates to:
  /// **'Cancel'**
  String get cancel;

  /// No description provided for @yes.
  ///
  /// In en, this message translates to:
  /// **'Yes'**
  String get yes;

  /// No description provided for @no.
  ///
  /// In en, this message translates to:
  /// **'No'**
  String get no;

  /// Big Play button on the title screen.
  ///
  /// In en, this message translates to:
  /// **'Play'**
  String get play;

  /// No description provided for @keepColoring.
  ///
  /// In en, this message translates to:
  /// **'Keep Coloring'**
  String get keepColoring;

  /// No description provided for @keepColoringPicture.
  ///
  /// In en, this message translates to:
  /// **'Keep Coloring {title}'**
  String keepColoringPicture(String title);

  /// No description provided for @myArtwork.
  ///
  /// In en, this message translates to:
  /// **'My Artwork'**
  String get myArtwork;

  /// No description provided for @grownUps.
  ///
  /// In en, this message translates to:
  /// **'Grown-ups'**
  String get grownUps;

  /// No description provided for @grownUpsSettings.
  ///
  /// In en, this message translates to:
  /// **'Grown-ups settings'**
  String get grownUpsSettings;

  /// No description provided for @splashSemantics.
  ///
  /// In en, this message translates to:
  /// **'Color Sprout is starting. Tap to skip.'**
  String get splashSemantics;

  /// No description provided for @pickAPicture.
  ///
  /// In en, this message translates to:
  /// **'Pick a Picture'**
  String get pickAPicture;

  /// No description provided for @continueColoring.
  ///
  /// In en, this message translates to:
  /// **'Continue Coloring'**
  String get continueColoring;

  /// No description provided for @continuePicture.
  ///
  /// In en, this message translates to:
  /// **'Continue {title}'**
  String continuePicture(String title);

  /// No description provided for @pictureCount.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 picture} other{{count} pictures}}'**
  String pictureCount(int count);

  /// Screen-reader label for a category card, e.g. "Vehicles, 30 pictures".
  ///
  /// In en, this message translates to:
  /// **'{title}, {pictures}'**
  String categoryCardSemantics(String title, String pictures);

  /// No description provided for @pictureStarted.
  ///
  /// In en, this message translates to:
  /// **'{title}, started'**
  String pictureStarted(String title);

  /// Spoken to the child when a picture opens.
  ///
  /// In en, this message translates to:
  /// **'Pick a color, then put it on the picture!'**
  String get sayPickColor;

  /// No description provided for @startAgainQuestion.
  ///
  /// In en, this message translates to:
  /// **'Start this picture again?'**
  String get startAgainQuestion;

  /// No description provided for @startAgain.
  ///
  /// In en, this message translates to:
  /// **'Start again'**
  String get startAgain;

  /// No description provided for @keepIt.
  ///
  /// In en, this message translates to:
  /// **'Keep it'**
  String get keepIt;

  /// No description provided for @savedSay.
  ///
  /// In en, this message translates to:
  /// **'Your picture is saved!'**
  String get savedSay;

  /// No description provided for @tryAgain.
  ///
  /// In en, this message translates to:
  /// **'Try again'**
  String get tryAgain;

  /// No description provided for @pictureCouldNotOpen.
  ///
  /// In en, this message translates to:
  /// **'Sorry, this picture couldn\'t open.'**
  String get pictureCouldNotOpen;

  /// No description provided for @undo.
  ///
  /// In en, this message translates to:
  /// **'Undo'**
  String get undo;

  /// No description provided for @redo.
  ///
  /// In en, this message translates to:
  /// **'Redo'**
  String get redo;

  /// No description provided for @startPictureAgain.
  ///
  /// In en, this message translates to:
  /// **'Start picture again'**
  String get startPictureAgain;

  /// No description provided for @soundOn.
  ///
  /// In en, this message translates to:
  /// **'Sound on'**
  String get soundOn;

  /// No description provided for @soundOff.
  ///
  /// In en, this message translates to:
  /// **'Sound off'**
  String get soundOff;

  /// No description provided for @save.
  ///
  /// In en, this message translates to:
  /// **'Save'**
  String get save;

  /// No description provided for @dragColorHint.
  ///
  /// In en, this message translates to:
  /// **'Drag a color onto a part or the background!'**
  String get dragColorHint;

  /// No description provided for @savingPicture.
  ///
  /// In en, this message translates to:
  /// **'Saving your picture…'**
  String get savingPicture;

  /// No description provided for @coloringPictureSemantics.
  ///
  /// In en, this message translates to:
  /// **'Coloring picture: {title}'**
  String coloringPictureSemantics(String title);

  /// No description provided for @modeFill.
  ///
  /// In en, this message translates to:
  /// **'Fill'**
  String get modeFill;

  /// No description provided for @modeDraw.
  ///
  /// In en, this message translates to:
  /// **'Draw'**
  String get modeDraw;

  /// No description provided for @modeStickers.
  ///
  /// In en, this message translates to:
  /// **'Stickers'**
  String get modeStickers;

  /// No description provided for @modeSemantics.
  ///
  /// In en, this message translates to:
  /// **'{mode} mode'**
  String modeSemantics(String mode);

  /// No description provided for @clear.
  ///
  /// In en, this message translates to:
  /// **'Clear'**
  String get clear;

  /// No description provided for @clearDrawing.
  ///
  /// In en, this message translates to:
  /// **'Clear drawing'**
  String get clearDrawing;

  /// No description provided for @brushSemantics.
  ///
  /// In en, this message translates to:
  /// **'{size} brush'**
  String brushSemantics(String size);

  /// No description provided for @stickerSemantics.
  ///
  /// In en, this message translates to:
  /// **'{name} sticker'**
  String stickerSemantics(String name);

  /// No description provided for @moreColors.
  ///
  /// In en, this message translates to:
  /// **'More colors'**
  String get moreColors;

  /// No description provided for @sharingNotAvailable.
  ///
  /// In en, this message translates to:
  /// **'Sharing is not available on this device.'**
  String get sharingNotAvailable;

  /// No description provided for @picture.
  ///
  /// In en, this message translates to:
  /// **'Picture'**
  String get picture;

  /// No description provided for @yourPictureSemantics.
  ///
  /// In en, this message translates to:
  /// **'Your {title} picture'**
  String yourPictureSemantics(String title);

  /// No description provided for @colorAnotherPicture.
  ///
  /// In en, this message translates to:
  /// **'Color Another Picture'**
  String get colorAnotherPicture;

  /// No description provided for @backToGallery.
  ///
  /// In en, this message translates to:
  /// **'Back to Gallery'**
  String get backToGallery;

  /// No description provided for @savePicture.
  ///
  /// In en, this message translates to:
  /// **'Save Picture'**
  String get savePicture;

  /// No description provided for @share.
  ///
  /// In en, this message translates to:
  /// **'Share'**
  String get share;

  /// No description provided for @savedToPhotos.
  ///
  /// In en, this message translates to:
  /// **'Saved to your photos!'**
  String get savedToPhotos;

  /// No description provided for @savedInMyArtwork.
  ///
  /// In en, this message translates to:
  /// **'Saved in My Artwork!'**
  String get savedInMyArtwork;

  /// No description provided for @keptSafeInMyArtwork.
  ///
  /// In en, this message translates to:
  /// **'Kept safe in My Artwork'**
  String get keptSafeInMyArtwork;

  /// No description provided for @saveFailed.
  ///
  /// In en, this message translates to:
  /// **'Oops! That didn\'t save.'**
  String get saveFailed;

  /// No description provided for @savedInAppDetail.
  ///
  /// In en, this message translates to:
  /// **'You can share it from here any time.'**
  String get savedInAppDetail;

  /// No description provided for @permissionDeniedDetail.
  ///
  /// In en, this message translates to:
  /// **'Photo access is off, so the picture was not added to the gallery. A grown-up can allow it in Settings, or use Share.'**
  String get permissionDeniedDetail;

  /// No description provided for @saveFailedDetail.
  ///
  /// In en, this message translates to:
  /// **'Your picture is still here. Please try again.'**
  String get saveFailedDetail;

  /// No description provided for @yourPicturesLiveHere.
  ///
  /// In en, this message translates to:
  /// **'Your pictures will live here!'**
  String get yourPicturesLiveHere;

  /// No description provided for @startColoring.
  ///
  /// In en, this message translates to:
  /// **'Start Coloring'**
  String get startColoring;

  /// No description provided for @throwAwayQuestion.
  ///
  /// In en, this message translates to:
  /// **'Throw away this picture?'**
  String get throwAwayQuestion;

  /// No description provided for @throwAway.
  ///
  /// In en, this message translates to:
  /// **'Throw away'**
  String get throwAway;

  /// No description provided for @lookAtPicture.
  ///
  /// In en, this message translates to:
  /// **'Look at {title}'**
  String lookAtPicture(String title);

  /// No description provided for @continueColoringTooltip.
  ///
  /// In en, this message translates to:
  /// **'Continue coloring'**
  String get continueColoringTooltip;

  /// No description provided for @preview.
  ///
  /// In en, this message translates to:
  /// **'Preview'**
  String get preview;

  /// No description provided for @delete.
  ///
  /// In en, this message translates to:
  /// **'Delete'**
  String get delete;

  /// No description provided for @forGrownUps.
  ///
  /// In en, this message translates to:
  /// **'For grown-ups'**
  String get forGrownUps;

  /// No description provided for @parentGateQuestion.
  ///
  /// In en, this message translates to:
  /// **'To continue, tap the answer to {a} + {b}.'**
  String parentGateQuestion(int a, int b);

  /// No description provided for @dragColorOntoPicture.
  ///
  /// In en, this message translates to:
  /// **'Drag a color onto the picture'**
  String get dragColorOntoPicture;

  /// No description provided for @settingsTitle.
  ///
  /// In en, this message translates to:
  /// **'For Grown-ups'**
  String get settingsTitle;

  /// No description provided for @sectionLanguage.
  ///
  /// In en, this message translates to:
  /// **'Language'**
  String get sectionLanguage;

  /// No description provided for @languageNote.
  ///
  /// In en, this message translates to:
  /// **'Changes every word in the app and the spoken prompts.'**
  String get languageNote;

  /// No description provided for @sectionAppearance.
  ///
  /// In en, this message translates to:
  /// **'Appearance'**
  String get sectionAppearance;

  /// No description provided for @themeSystem.
  ///
  /// In en, this message translates to:
  /// **'Auto'**
  String get themeSystem;

  /// No description provided for @themeLight.
  ///
  /// In en, this message translates to:
  /// **'Light'**
  String get themeLight;

  /// No description provided for @themeDark.
  ///
  /// In en, this message translates to:
  /// **'Dark'**
  String get themeDark;

  /// No description provided for @themeSystemNote.
  ///
  /// In en, this message translates to:
  /// **'Follows the light or dark setting on this device.'**
  String get themeSystemNote;

  /// No description provided for @themeLightNote.
  ///
  /// In en, this message translates to:
  /// **'Bright and sunny, best for daytime.'**
  String get themeLightNote;

  /// No description provided for @themeDarkNote.
  ///
  /// In en, this message translates to:
  /// **'Softer colours that are easier on the eyes at night.'**
  String get themeDarkNote;

  /// No description provided for @sectionSoundAndFeel.
  ///
  /// In en, this message translates to:
  /// **'Sound & feel'**
  String get sectionSoundAndFeel;

  /// No description provided for @music.
  ///
  /// In en, this message translates to:
  /// **'Music'**
  String get music;

  /// No description provided for @musicNote.
  ///
  /// In en, this message translates to:
  /// **'A calm background tune'**
  String get musicNote;

  /// No description provided for @soundEffects.
  ///
  /// In en, this message translates to:
  /// **'Sound effects'**
  String get soundEffects;

  /// No description provided for @soundEffectsNote.
  ///
  /// In en, this message translates to:
  /// **'Soft clicks and chimes'**
  String get soundEffectsNote;

  /// No description provided for @spokenPrompts.
  ///
  /// In en, this message translates to:
  /// **'Spoken prompts'**
  String get spokenPrompts;

  /// No description provided for @spokenPromptsNote.
  ///
  /// In en, this message translates to:
  /// **'Says colour names and short tips'**
  String get spokenPromptsNote;

  /// No description provided for @vibration.
  ///
  /// In en, this message translates to:
  /// **'Vibration'**
  String get vibration;

  /// No description provided for @vibrationNote.
  ///
  /// In en, this message translates to:
  /// **'A gentle buzz on taps'**
  String get vibrationNote;

  /// No description provided for @reduceMotion.
  ///
  /// In en, this message translates to:
  /// **'Reduce motion'**
  String get reduceMotion;

  /// No description provided for @reduceMotionNote.
  ///
  /// In en, this message translates to:
  /// **'Fewer animations and sparkles'**
  String get reduceMotionNote;

  /// No description provided for @sectionHelp.
  ///
  /// In en, this message translates to:
  /// **'Help for your child'**
  String get sectionHelp;

  /// No description provided for @howToPlay.
  ///
  /// In en, this message translates to:
  /// **'How to play'**
  String get howToPlay;

  /// No description provided for @howToPlayNote.
  ///
  /// In en, this message translates to:
  /// **'A quick picture guide to share with your child'**
  String get howToPlayNote;

  /// No description provided for @demonstration.
  ///
  /// In en, this message translates to:
  /// **'Demonstration'**
  String get demonstration;

  /// No description provided for @demonstrationNote.
  ///
  /// In en, this message translates to:
  /// **'Shows how to drag a colour on first use'**
  String get demonstrationNote;

  /// No description provided for @showDemoAgain.
  ///
  /// In en, this message translates to:
  /// **'Show the demonstration again'**
  String get showDemoAgain;

  /// No description provided for @demoWillPlay.
  ///
  /// In en, this message translates to:
  /// **'It will play next time a picture opens.'**
  String get demoWillPlay;

  /// No description provided for @automaticHints.
  ///
  /// In en, this message translates to:
  /// **'Automatic hints'**
  String get automaticHints;

  /// No description provided for @automaticHintsNote.
  ///
  /// In en, this message translates to:
  /// **'Gently highlights a part to color after a pause'**
  String get automaticHintsNote;

  /// No description provided for @sectionAgeMode.
  ///
  /// In en, this message translates to:
  /// **'Age mode'**
  String get sectionAgeMode;

  /// No description provided for @ageLittleArtist.
  ///
  /// In en, this message translates to:
  /// **'Little Artist'**
  String get ageLittleArtist;

  /// No description provided for @ageLittleArtistAges.
  ///
  /// In en, this message translates to:
  /// **'Ages 2–3'**
  String get ageLittleArtistAges;

  /// No description provided for @ageCreativeExplorer.
  ///
  /// In en, this message translates to:
  /// **'Creative Explorer'**
  String get ageCreativeExplorer;

  /// No description provided for @ageCreativeExplorerAges.
  ///
  /// In en, this message translates to:
  /// **'Ages 4–5'**
  String get ageCreativeExplorerAges;

  /// No description provided for @ageLittleNote.
  ///
  /// In en, this message translates to:
  /// **'Bigger colour buttons, three simple drawing tools, no stickers.'**
  String get ageLittleNote;

  /// No description provided for @ageExplorerNote.
  ///
  /// In en, this message translates to:
  /// **'All four drawing tools, brush sizes, extra colours and stickers.'**
  String get ageExplorerNote;

  /// No description provided for @sectionCreativeTools.
  ///
  /// In en, this message translates to:
  /// **'Creative tools'**
  String get sectionCreativeTools;

  /// No description provided for @drawingTools.
  ///
  /// In en, this message translates to:
  /// **'Drawing tools'**
  String get drawingTools;

  /// No description provided for @drawingToolsNote.
  ///
  /// In en, this message translates to:
  /// **'Pencil, crayon, marker, watercolor and eraser'**
  String get drawingToolsNote;

  /// No description provided for @stickers.
  ///
  /// In en, this message translates to:
  /// **'Stickers'**
  String get stickers;

  /// No description provided for @stickersNote.
  ///
  /// In en, this message translates to:
  /// **'Optional sticker tray (Creative Explorer)'**
  String get stickersNote;

  /// No description provided for @defaultBrushSize.
  ///
  /// In en, this message translates to:
  /// **'Default brush size'**
  String get defaultBrushSize;

  /// No description provided for @sectionStorage.
  ///
  /// In en, this message translates to:
  /// **'Artwork storage'**
  String get sectionStorage;

  /// No description provided for @picturesSavedOnDevice.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =0{No pictures saved on this device} =1{1 picture saved on this device} other{{count} pictures saved on this device}}'**
  String picturesSavedOnDevice(int count);

  /// No description provided for @storageNote.
  ///
  /// In en, this message translates to:
  /// **'Editable pictures are stored privately inside the app. Saved PNGs go to the photo gallery when allowed, and a copy is kept in the app for sharing.'**
  String get storageNote;

  /// No description provided for @deleteAllArtwork.
  ///
  /// In en, this message translates to:
  /// **'Delete all artwork'**
  String get deleteAllArtwork;

  /// No description provided for @deleteAllNote.
  ///
  /// In en, this message translates to:
  /// **'Pictures already saved to the photo gallery are not affected.'**
  String get deleteAllNote;

  /// No description provided for @deleteAllQuestion.
  ///
  /// In en, this message translates to:
  /// **'Delete all artwork?'**
  String get deleteAllQuestion;

  /// No description provided for @deleteAllWarning.
  ///
  /// In en, this message translates to:
  /// **'This removes every editable picture from this device. It cannot be undone.'**
  String get deleteAllWarning;

  /// No description provided for @deleteAll.
  ///
  /// In en, this message translates to:
  /// **'Delete all'**
  String get deleteAll;

  /// No description provided for @sectionPrivacy.
  ///
  /// In en, this message translates to:
  /// **'Privacy'**
  String get sectionPrivacy;

  /// No description provided for @privacyNote.
  ///
  /// In en, this message translates to:
  /// **'Color Sprout works fully offline. It has no accounts, no ads, no in-app purchases, no analytics and no tracking, and it never asks for a name, photos, contacts or the microphone. Photo access is requested only to add a picture to the gallery when Save Picture is tapped, and declining it keeps everything working.'**
  String get privacyNote;

  /// No description provided for @howToPlayTitle.
  ///
  /// In en, this message translates to:
  /// **'How to Play'**
  String get howToPlayTitle;

  /// No description provided for @howStep1Title.
  ///
  /// In en, this message translates to:
  /// **'Pick a picture'**
  String get howStep1Title;

  /// No description provided for @howStep1Body.
  ///
  /// In en, this message translates to:
  /// **'Tap Play, choose a group you like, then tap a picture to open it.'**
  String get howStep1Body;

  /// No description provided for @howStep2Title.
  ///
  /// In en, this message translates to:
  /// **'Choose a colour'**
  String get howStep2Title;

  /// No description provided for @howStep2Body.
  ///
  /// In en, this message translates to:
  /// **'Tap any colour at the bottom of the screen. A tick shows which one you picked.'**
  String get howStep2Body;

  /// No description provided for @howStep3Title.
  ///
  /// In en, this message translates to:
  /// **'Fill it in'**
  String get howStep3Title;

  /// No description provided for @howStep3Body.
  ///
  /// In en, this message translates to:
  /// **'Tap a part of the picture, or drag the colour onto it, to fill it with colour.'**
  String get howStep3Body;

  /// No description provided for @howStep4Title.
  ///
  /// In en, this message translates to:
  /// **'Draw and add stickers'**
  String get howStep4Title;

  /// No description provided for @howStep4Body.
  ///
  /// In en, this message translates to:
  /// **'Switch to Draw to use crayons, pencils and more. Stickers add stars, hearts and rainbows.'**
  String get howStep4Body;

  /// No description provided for @howStep5Title.
  ///
  /// In en, this message translates to:
  /// **'Oops? No problem!'**
  String get howStep5Title;

  /// No description provided for @howStep5Body.
  ///
  /// In en, this message translates to:
  /// **'Tap Undo to take back the last change, or Start again for a fresh page.'**
  String get howStep5Body;

  /// No description provided for @howStep6Title.
  ///
  /// In en, this message translates to:
  /// **'Save and share'**
  String get howStep6Title;

  /// No description provided for @howStep6Body.
  ///
  /// In en, this message translates to:
  /// **'Tap Save to keep your picture in My Artwork. A grown-up can share it with family.'**
  String get howStep6Body;

  /// No description provided for @next.
  ///
  /// In en, this message translates to:
  /// **'Next'**
  String get next;

  /// No description provided for @previous.
  ///
  /// In en, this message translates to:
  /// **'Back'**
  String get previous;

  /// No description provided for @letsPlay.
  ///
  /// In en, this message translates to:
  /// **'Let\'s play!'**
  String get letsPlay;

  /// No description provided for @stepOf.
  ///
  /// In en, this message translates to:
  /// **'Step {current} of {total}'**
  String stepOf(int current, int total);

  /// The name of a colouring picture, by its id.
  ///
  /// In en, this message translates to:
  /// **'{id, select, flower{Flower} flower_pot{Flower Pot} tree{Tree} mushroom{Mushroom} leaf{Leaf} tulip{Tulip} sunflower{Sunflower} cactus{Cactus} rose{Rose} daisy{Daisy} cat{Cat} dog{Dog} cow{Cow} pig{Pig} chicken{Chicken} horse{Horse} sheep{Sheep} rabbit{Rabbit} goat{Goat} mouse{Mouse} elephant{Elephant} turtle{Turtle} lion{Lion} monkey{Monkey} giraffe{Giraffe} zebra{Zebra} panda{Panda} fox{Fox} hippo{Hippo} koala{Koala} bird{Bird} duck{Duck} owl{Owl} butterfly{Butterfly} bee{Bee} ladybug{Ladybug} snail{Snail} parrot{Parrot} penguin{Penguin} dragonfly{Dragonfly} fish{Fish} octopus{Octopus} whale{Whale} crab{Crab} seahorse{Seahorse} starfish{Starfish} dolphin{Dolphin} jellyfish{Jellyfish} shark{Shark} clam{Clam} car{Car} bus{Bus} train{Train} airplane{Airplane} boat{Boat} bicycle{Bicycle} truck{Truck} helicopter{Helicopter} motorcycle{Motorcycle} submarine{Submarine} house{House} school{School} castle{Castle} shop{Shop} windmill{Windmill} barn{Barn} lighthouse{Lighthouse} igloo{Igloo} tent{Tent} bridge{Bridge} apple{Apple} banana{Banana} strawberry{Strawberry} carrot{Carrot} corn{Corn} grapes{Grapes} watermelon{Watermelon} pear{Pear} tomato{Tomato} broccoli{Broccoli} sun{Sun} cloud{Cloud} rainbow{Rainbow} moon{Moon} snowman{Snowman} star_sky{Star} lightning{Lightning} umbrella{Umbrella} hot_air_balloon{Balloon} raincloud{Rain Cloud} teddy_bear{Teddy Bear} ball{Ball} kite{Kite} toy_robot{Toy Robot} toy_rocket{Toy Rocket} drum{Drum} blocks{Blocks} doll{Doll} yo_yo{Yo-yo} puzzle{Puzzle} dandelion{Dandelion} lotus{Lotus} poppy{Poppy} bluebell{Bluebell} cherry_blossom{Cherry Blossom} bouquet{Bouquet} watering_can{Watering Can} wheelbarrow{Wheelbarrow} birdhouse{Birdhouse} garden_gnome{Garden Gnome} pine_tree{Pine Tree} palm_tree{Palm Tree} acorn{Acorn} clover{Clover} seedling{Seedling} shovel{Shovel} garden_bench{Garden Bench} beehive{Beehive} lily_pad{Lily Pad} lavender{Lavender} hamster{Hamster} guinea_pig{Guinea Pig} fish_bowl{Fish Bowl} donkey{Donkey} llama{Llama} rooster{Rooster} chick{Chick} turkey{Turkey} goose{Goose} lamb{Lamb} piglet{Piglet} puppy{Puppy} kitten{Kitten} pony{Pony} calf{Calf} tractor{Tractor} scarecrow{Scarecrow} dog_house{Dog House} hay_bale{Hay Bale} hen_house{Hen House} tiger{Tiger} bear{Bear} rhino{Rhino} kangaroo{Kangaroo} crocodile{Crocodile} camel{Camel} deer{Deer} wolf{Wolf} raccoon{Raccoon} squirrel{Squirrel} hedgehog{Hedgehog} sloth{Sloth} gorilla{Gorilla} cheetah{Cheetah} polar_bear{Polar Bear} frog{Frog} snake{Snake} moose{Moose} beaver{Beaver} skunk{Skunk} flamingo{Flamingo} peacock{Peacock} swan{Swan} eagle{Eagle} toucan{Toucan} hummingbird{Hummingbird} woodpecker{Woodpecker} pigeon{Pigeon} ostrich{Ostrich} stork{Stork} puffin{Puffin} crow{Crow} ant{Ant} caterpillar{Caterpillar} grasshopper{Grasshopper} spider{Spider} firefly{Firefly} beetle{Beetle} moth{Moth} worm{Worm} sea_turtle{Sea Turtle} squid{Squid} lobster{Lobster} shrimp{Shrimp} stingray{Stingray} pufferfish{Pufferfish} clownfish{Clownfish} angelfish{Angelfish} swordfish{Swordfish} seal{Seal} walrus{Walrus} narwhal{Narwhal} eel{Eel} coral{Coral} sea_urchin{Sea Urchin} conch{Seashell} anchor{Anchor} treasure_chest{Treasure Chest} sea_otter{Sea Otter} seaweed{Seaweed} fire_truck{Fire Truck} police_car{Police Car} ambulance{Ambulance} taxi{Taxi} digger{Digger} cement_mixer{Cement Mixer} race_car{Race Car} van{Van} jeep{Jeep} garbage_truck{Garbage Truck} ice_cream_truck{Ice Cream Truck} tow_truck{Tow Truck} sailboat{Sailboat} ship{Ship} canoe{Canoe} scooter{Scooter} skateboard{Skateboard} tram{Tram} cable_car{Cable Car} blimp{Blimp} hospital{Hospital} fire_station{Fire Station} skyscraper{Skyscraper} apartment{Apartment} cottage{Cottage} treehouse{Treehouse} pyramid{Pyramid} library{Library} bakery{Bakery} cafe{Cafe} wishing_well{Wishing Well} fountain{Fountain} gazebo{Gazebo} log_cabin{Log Cabin} clock_tower{Clock Tower} hut{Hut} playground_slide{Slide} swing_set{Swing Set} carousel{Carousel} ferris_wheel{Ferris Wheel} orange{Orange} lemon{Lemon} cherry{Cherries} pineapple{Pineapple} peach{Peach} plum{Plum} kiwi{Kiwi} mango{Mango} coconut{Coconut} avocado{Avocado} blueberries{Blueberries} pumpkin{Pumpkin} eggplant{Eggplant} potato{Potato} onion{Onion} peas{Peas} bell_pepper{Bell Pepper} cucumber{Cucumber} radish{Radish} lettuce{Lettuce} snowflake{Snowflake} tornado{Tornado} windsock{Windsock} planet{Planet} comet{Comet} earth{Earth} raindrop{Raindrop} rain_boots{Rain Boots} raincoat{Raincoat} thermometer{Thermometer} mountain{Mountain} volcano{Volcano} sunset{Sunset} parachute{Parachute} weather_vane{Weather Vane} sun_cloud{Sun and Cloud} snow_cloud{Snow Cloud} sunglasses{Sunglasses} mittens{Mittens} satellite{Satellite} spinning_top{Spinning Top} rubber_duck{Rubber Duck} toy_train{Toy Train} rocking_horse{Rocking Horse} xylophone{Xylophone} balloons{Balloons} jack_in_the_box{Jack in the Box} sandcastle{Sandcastle} magic_wand{Magic Wand} unicorn{Unicorn} dragon{Dragon} dinosaur{Dinosaur} wizard_hat{Wizard Hat} crown{Crown} pirate_ship{Pirate Ship} ufo{UFO} alien{Alien} astronaut{Astronaut} toy_piano{Toy Piano} paper_plane{Paper Plane} other{id}}'**
  String pictureName(String id);

  /// The name of a picture group, by its id.
  ///
  /// In en, this message translates to:
  /// **'{id, select, flowers_garden{Flowers & Garden} pets_farm{Pets & Farm} wild_animals{Wild Animals} birds_insects{Birds & Insects} underwater_world{Underwater World} vehicles{Vehicles} buildings_places{Buildings & Places} fruits_vegetables{Fruits & Vegetables} sky_weather{Sky & Weather} toys_imagination{Toys & Imagination} other{id}}'**
  String categoryName(String id);

  /// A paint colour name; also spoken aloud.
  ///
  /// In en, this message translates to:
  /// **'{id, select, red{Red} orange{Orange} yellow{Yellow} green{Green} light_green{Light green} blue{Blue} sky_blue{Sky blue} purple{Purple} pink{Pink} brown{Brown} black{Black} white{White} grey{Grey} peach{Peach} teal{Teal} dark_blue{Dark blue} lavender{Lavender} mint{Mint} lemon{Lemon} coral{Coral} magenta{Magenta} gold{Gold} olive{Olive} maroon{Maroon} cream{Cream} baby_blue{Baby blue} rose{Rose} sand{Sand} forest{Forest} indigo{Indigo} lilac{Lilac} charcoal{Charcoal} other{id}}'**
  String colorName(String id);

  /// A drawing tool name.
  ///
  /// In en, this message translates to:
  /// **'{tool, select, pencil{Pencil} crayon{Crayon} marker{Marker} watercolor{Watercolor} eraser{Eraser} other{tool}}'**
  String toolName(String tool);

  /// A brush size.
  ///
  /// In en, this message translates to:
  /// **'{size, select, small{Small} medium{Medium} large{Large} other{size}}'**
  String brushSizeName(String size);

  /// A sticker name (used in "{name} sticker").
  ///
  /// In en, this message translates to:
  /// **'{kind, select, star{Star} heart{Heart} flower{Flower} smiley{Smiley} rainbow{Rainbow} other{kind}}'**
  String stickerName(String kind);
}

class _AppLocalizationsDelegate extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  Future<AppLocalizations> load(Locale locale) {
    return SynchronousFuture<AppLocalizations>(lookupAppLocalizations(locale));
  }

  @override
  bool isSupported(Locale locale) => <String>['de', 'en', 'es', 'fr', 'hi'].contains(locale.languageCode);

  @override
  bool shouldReload(_AppLocalizationsDelegate old) => false;
}

AppLocalizations lookupAppLocalizations(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'de':
      return AppLocalizationsDe();
    case 'en':
      return AppLocalizationsEn();
    case 'es':
      return AppLocalizationsEs();
    case 'fr':
      return AppLocalizationsFr();
    case 'hi':
      return AppLocalizationsHi();
  }

  throw FlutterError(
    'AppLocalizations.delegate failed to load unsupported locale "$locale". This is likely '
    'an issue with the localizations generation tool. Please file an issue '
    'on GitHub with a reproducible sample app and the gen-l10n configuration '
    'that was used.',
  );
}
