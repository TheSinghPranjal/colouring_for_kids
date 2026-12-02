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
  /// **'{id, select, flower{Flower} flower_pot{Flower Pot} tree{Tree} mushroom{Mushroom} leaf{Leaf} tulip{Tulip} sunflower{Sunflower} cactus{Cactus} rose{Rose} daisy{Daisy} cat{Cat} dog{Dog} cow{Cow} pig{Pig} chicken{Chicken} horse{Horse} sheep{Sheep} rabbit{Rabbit} goat{Goat} mouse{Mouse} elephant{Elephant} turtle{Turtle} lion{Lion} monkey{Monkey} giraffe{Giraffe} zebra{Zebra} panda{Panda} fox{Fox} hippo{Hippo} koala{Koala} bird{Bird} duck{Duck} owl{Owl} butterfly{Butterfly} bee{Bee} ladybug{Ladybug} snail{Snail} parrot{Parrot} penguin{Penguin} dragonfly{Dragonfly} fish{Fish} octopus{Octopus} whale{Whale} crab{Crab} seahorse{Seahorse} starfish{Starfish} dolphin{Dolphin} jellyfish{Jellyfish} shark{Shark} clam{Clam} car{Car} bus{Bus} train{Train} airplane{Airplane} boat{Boat} bicycle{Bicycle} truck{Truck} helicopter{Helicopter} motorcycle{Motorcycle} submarine{Submarine} house{House} school{School} castle{Castle} shop{Shop} windmill{Windmill} barn{Barn} lighthouse{Lighthouse} igloo{Igloo} tent{Tent} bridge{Bridge} apple{Apple} banana{Banana} strawberry{Strawberry} carrot{Carrot} corn{Corn} grapes{Grapes} watermelon{Watermelon} pear{Pear} tomato{Tomato} broccoli{Broccoli} sun{Sun} cloud{Cloud} rainbow{Rainbow} moon{Moon} snowman{Snowman} star_sky{Star} lightning{Lightning} umbrella{Umbrella} hot_air_balloon{Balloon} raincloud{Rain Cloud} teddy_bear{Teddy Bear} ball{Ball} kite{Kite} toy_robot{Toy Robot} toy_rocket{Toy Rocket} drum{Drum} blocks{Blocks} doll{Doll} yo_yo{Yo-yo} puzzle{Puzzle} dandelion{Dandelion} lotus{Lotus} poppy{Poppy} bluebell{Bluebell} cherry_blossom{Cherry Blossom} bouquet{Bouquet} watering_can{Watering Can} wheelbarrow{Wheelbarrow} birdhouse{Birdhouse} garden_gnome{Garden Gnome} pine_tree{Pine Tree} palm_tree{Palm Tree} acorn{Acorn} clover{Clover} seedling{Seedling} shovel{Shovel} garden_bench{Garden Bench} beehive{Beehive} lily_pad{Lily Pad} lavender{Lavender} hamster{Hamster} guinea_pig{Guinea Pig} fish_bowl{Fish Bowl} donkey{Donkey} llama{Llama} rooster{Rooster} chick{Chick} turkey{Turkey} goose{Goose} lamb{Lamb} piglet{Piglet} puppy{Puppy} kitten{Kitten} pony{Pony} calf{Calf} tractor{Tractor} scarecrow{Scarecrow} dog_house{Dog House} hay_bale{Hay Bale} hen_house{Hen House} tiger{Tiger} bear{Bear} rhino{Rhino} kangaroo{Kangaroo} crocodile{Crocodile} camel{Camel} deer{Deer} wolf{Wolf} raccoon{Raccoon} squirrel{Squirrel} hedgehog{Hedgehog} sloth{Sloth} gorilla{Gorilla} cheetah{Cheetah} polar_bear{Polar Bear} frog{Frog} snake{Snake} moose{Moose} beaver{Beaver} skunk{Skunk} flamingo{Flamingo} peacock{Peacock} swan{Swan} eagle{Eagle} toucan{Toucan} hummingbird{Hummingbird} woodpecker{Woodpecker} pigeon{Pigeon} ostrich{Ostrich} stork{Stork} puffin{Puffin} crow{Crow} ant{Ant} caterpillar{Caterpillar} grasshopper{Grasshopper} spider{Spider} firefly{Firefly} beetle{Beetle} moth{Moth} worm{Worm} sea_turtle{Sea Turtle} squid{Squid} lobster{Lobster} shrimp{Shrimp} stingray{Stingray} pufferfish{Pufferfish} clownfish{Clownfish} angelfish{Angelfish} swordfish{Swordfish} seal{Seal} walrus{Walrus} narwhal{Narwhal} eel{Eel} coral{Coral} sea_urchin{Sea Urchin} conch{Seashell} anchor{Anchor} treasure_chest{Treasure Chest} sea_otter{Sea Otter} seaweed{Seaweed} fire_truck{Fire Truck} police_car{Police Car} ambulance{Ambulance} taxi{Taxi} digger{Digger} cement_mixer{Cement Mixer} race_car{Race Car} van{Van} jeep{Jeep} garbage_truck{Garbage Truck} ice_cream_truck{Ice Cream Truck} tow_truck{Tow Truck} sailboat{Sailboat} ship{Ship} canoe{Canoe} scooter{Scooter} skateboard{Skateboard} tram{Tram} cable_car{Cable Car} blimp{Blimp} hospital{Hospital} fire_station{Fire Station} skyscraper{Skyscraper} apartment{Apartment} cottage{Cottage} treehouse{Treehouse} pyramid{Pyramid} library{Library} bakery{Bakery} cafe{Cafe} wishing_well{Wishing Well} fountain{Fountain} gazebo{Gazebo} log_cabin{Log Cabin} clock_tower{Clock Tower} hut{Hut} playground_slide{Slide} swing_set{Swing Set} carousel{Carousel} ferris_wheel{Ferris Wheel} orange{Orange} lemon{Lemon} cherry{Cherries} pineapple{Pineapple} peach{Peach} plum{Plum} kiwi{Kiwi} mango{Mango} coconut{Coconut} avocado{Avocado} blueberries{Blueberries} pumpkin{Pumpkin} eggplant{Eggplant} potato{Potato} onion{Onion} peas{Peas} bell_pepper{Bell Pepper} cucumber{Cucumber} radish{Radish} lettuce{Lettuce} snowflake{Snowflake} tornado{Tornado} windsock{Windsock} planet{Planet} comet{Comet} earth{Earth} raindrop{Raindrop} rain_boots{Rain Boots} raincoat{Raincoat} thermometer{Thermometer} mountain{Mountain} volcano{Volcano} sunset{Sunset} parachute{Parachute} weather_vane{Weather Vane} sun_cloud{Sun and Cloud} snow_cloud{Snow Cloud} sunglasses{Sunglasses} mittens{Mittens} satellite{Satellite} spinning_top{Spinning Top} rubber_duck{Rubber Duck} toy_train{Toy Train} rocking_horse{Rocking Horse} xylophone{Xylophone} balloons{Balloons} jack_in_the_box{Jack in the Box} sandcastle{Sandcastle} magic_wand{Magic Wand} unicorn{Unicorn} dragon{Dragon} dinosaur{Dinosaur} wizard_hat{Wizard Hat} crown{Crown} pirate_ship{Pirate Ship} ufo{UFO} alien{Alien} astronaut{Astronaut} toy_piano{Toy Piano} paper_plane{Paper Plane} cupcake{Cupcake} ice_cream_cone{Ice Cream Cone} pizza{Pizza} donut{Donut} cookie{Cookie} lollipop{Lollipop} sandwich{Sandwich} burger{Burger} hot_dog{Hot Dog} taco{Taco} pancakes{Pancakes} waffle{Waffle} popcorn{Popcorn} candy{Candy} muffin{Muffin} pretzel{Pretzel} croissant{Croissant} cheese{Cheese} fried_egg{Fried Egg} juice_box{Juice Box} milkshake{Milkshake} cereal_bowl{Cereal Bowl} soup_bowl{Soup} noodles{Noodles} honey_pot{Honey Pot} toast{Toast} gingerbread_man{Gingerbread Friend} jelly{Jelly} popsicle{Ice Pop} pie{Pie} t_rex{T. rex} triceratops{Triceratops} stegosaurus{Stegosaurus} brachiosaurus{Brachiosaurus} pterodactyl{Pterodactyl} ankylosaurus{Ankylosaurus} parasaurolophus{Parasaurolophus} velociraptor{Raptor} diplodocus{Diplodocus} spinosaurus{Spinosaurus} plesiosaur{Plesiosaur} pachycephalosaurus{Pachycephalosaurus} iguanodon{Iguanodon} dimetrodon{Dimetrodon} mosasaur{Mosasaur} archaeopteryx{Archaeopteryx} dino_egg{Dino Egg} hatching_dino{Hatching Dino} baby_dino{Baby Dino} dino_footprint{Dino Footprint} fossil{Fossil} dino_bone{Dino Bone} ammonite{Ammonite} trilobite{Trilobite} dino_nest{Dino Nest} mammoth{Mammoth} sabre_tooth_cat{Sabre-tooth Cat} dodo{Dodo} cave{Cave} cycad{Cycad Plant} guitar{Guitar} violin{Violin} trumpet{Trumpet} flute{Flute} saxophone{Saxophone} tambourine{Tambourine} maracas{Maracas} harp{Harp} accordion{Accordion} banjo{Banjo} ukulele{Ukulele} cello{Cello} trombone{Trombone} tuba{Tuba} harmonica{Harmonica} triangle{Triangle} cymbals{Cymbals} bongos{Bongos} hand_bell{Hand Bell} music_notes{Music Notes} microphone{Microphone} headphones{Headphones} radio{Radio} record_player{Record Player} keyboard{Keyboard} recorder{Recorder} french_horn{French Horn} castanets{Castanets} metronome{Metronome} music_stand{Music Stand} soccer_ball{Football} basketball{Basketball} rugby_ball{Rugby Ball} tennis_racket{Tennis Racket} baseball_glove{Baseball Glove} baseball_bat{Baseball Bat} trophy{Trophy} medal{Medal} roller_skates{Roller Skate} bowling{Bowling} golf{Golf} hockey_stick{Hockey Stick} shuttlecock{Shuttlecock} ping_pong{Table Tennis} volleyball{Volleyball} frisbee{Flying Disc} jump_rope{Skipping Rope} hula_hoop{Hula Hoop} dice{Dice} chess_piece{Chess Pieces} domino{Dominoes} whistle{Whistle} stopwatch{Stopwatch} sneaker{Sneaker} cricket_bat{Cricket Bat} bike_helmet{Bike Helmet} water_bottle{Water Bottle} soccer_goal{Football Goal} podium{Winners\' Podium} basketball_hoop{Basketball Hoop} t_shirt{T-Shirt} dress{Dress} skirt{Skirt} shorts{Shorts} trousers{Trousers} jacket{Jacket} sweater{Jumper} hoodie{Hoodie} socks{Socks} boots{Boots} sandals{Sandals} ballet_shoes{Ballet Shoes} cap{Cap} sun_hat{Sun Hat} scarf{Scarf} bow_tie{Bow Tie} necktie{Tie} gloves{Gloves} handbag{Handbag} hair_bow{Hair Bow} tiara{Tiara} superhero_cape{Superhero Cape} swimsuit{Swimsuit} apron{Apron} overalls{Dungarees} cowboy_hat{Cowboy Hat} bib{Baby Bib} flip_flops{Flip-flops} earmuffs{Earmuffs} tutu{Tutu} chair{Chair} table{Table} bed{Bed} lamp{Lamp} sofa{Sofa} wall_clock{Clock} teapot{Teapot} mug{Mug} armchair{Armchair} bookshelf{Bookshelf} television{Television} window{Window} door{Door} fridge{Fridge} oven{Cooker} toaster{Toaster} kettle{Kettle} blender{Blender} cooking_pot{Cooking Pot} fork_spoon{Fork and Spoon} rocking_chair{Rocking Chair} wardrobe{Wardrobe} washing_machine{Washing Machine} vacuum_cleaner{Vacuum Cleaner} telephone{Telephone} picture_frame{Picture Frame} house_plant{House Plant} stool{Stool} laundry_basket{Laundry Basket} mailbox{Postbox} bathtub{Bath Tub} shower{Shower} toothbrush{Toothbrush} toothpaste{Toothpaste} soap{Soap} sponge{Sponge} towel{Towel} comb{Comb} hairbrush{Hairbrush} bubbles{Bubbles} shampoo{Shampoo} mirror{Mirror} sink{Sink} happy_tooth{Happy Tooth} bunk_bed{Bunk Bed} crib{Cot} pillow{Pillow} storybook{Storybook} night_light{Night Light} alarm_clock{Alarm Clock} pajamas{Pyjamas} slippers{Bunny Slippers} sleep_mask{Sleep Mask} nightcap{Nightcap} hot_water_bottle{Hot Water Bottle} baby_mobile{Baby Mobile} bath_mat{Bath Mat} milk_glass{Milk and Cookies} sleepy_moon{Sleepy Moon} dream_cloud{Dream Cloud} pencil{Pencil} crayons{Crayons} backpack{School Bag} book{Book} scissors{Scissors} ruler{Ruler} globe{Globe} eraser{Rubber} sharpener{Sharpener} paint_palette{Paint Palette} paintbrush{Paintbrush} glue_stick{Glue Stick} notebook{Notebook} calculator{Calculator} school_bus{School Bus} lunchbox{Lunch Box} chalkboard{Chalkboard} desk{School Desk} abacus{Abacus} magnifying_glass{Magnifying Glass} microscope{Microscope} school_bell{School Bell} pencil_case{Pencil Case} easel{Easel} paper_clip{Paper Clip} clipboard{Clipboard} graduation_cap{Graduation Cap} beaker{Science Flask} marker{Felt-tip Pen} stapler{Stapler} beach_ball{Beach Ball} bucket_spade{Bucket and Spade} beach_umbrella{Beach Umbrella} sunscreen{Sun Cream} seashell{Seashell} surfboard{Surfboard} lifebuoy{Lifebuoy} beach_chair{Deck Chair} snorkel_mask{Snorkel Mask} swim_ring{Duck Swim Ring} flippers{Flippers} beach_hut{Beach Hut} beach_towel{Beach Towel} cool_box{Cool Box} message_bottle{Message in a Bottle} lemonade{Lemonade} ice_cream_cart{Ice Cream Cart} beach_bag{Beach Bag} picnic_basket{Picnic Basket} camera{Camera} seagull{Seagull} island{Island} wave{Big Wave} swimming_pool{Paddling Pool} flamingo_float{Flamingo Float} sprinkler{Sprinkler} electric_fan{Fan} pinwheel{Pinwheel} hermit_crab{Hermit Crab} paddle_boat{Swan Boat} birthday_cake{Birthday Cake} gift{Present} party_hat{Party Hat} party_horn{Party Blower} pinata{Piñata} bunting{Bunting} invitation{Invitation} gift_bag{Gift Bag} balloon_dog{Balloon Dog} magic_hat{Magic Hat} paper_lantern{Paper Lantern} fireworks{Fireworks} party_mask{Party Mask} disco_ball{Disco Ball} confetti{Party Popper} cake_slice{Slice of Cake} party_cup{Party Cup} ribbon_bow{Ribbon Bow} music_box{Music Box} candy_jar{Sweet Jar} cookie_jar{Cookie Jar} tea_set{Tea Set} cotton_candy{Candyfloss} circus_tent{Circus Tent} greeting_card{Greeting Card} ticket{Tickets} cake_pop{Cake Pops} puppet_show{Puppet Show} bouncy_castle{Bouncy Castle} cupcake_tower{Cupcake Stand} fairy{Fairy} mermaid{Mermaid} fairy_castle{Fairy Castle} glass_slipper{Glass Slipper} pumpkin_carriage{Pumpkin Coach} magic_mirror{Magic Mirror} frog_prince{Frog Prince} genie_lamp{Magic Lamp} treasure_map{Treasure Map} flying_carpet{Flying Carpet} beanstalk{Beanstalk} gingerbread_house{Gingerbread House} golden_egg{Golden Egg} spinning_wheel{Spinning Wheel} magic_potion{Magic Potion} crystal_ball{Crystal Ball} fairy_door{Fairy Door} toadstool_house{Toadstool House} pegasus{Pegasus} knight_helmet{Knight Helmet} shield{Shield} spell_book{Spell Book} wishing_star{Wishing Star} enchanted_tree{Magic Tree} fairy_wings{Fairy Wings} throne{Throne} magic_key{Magic Key} princess{Princess} rapunzel_tower{Tall Tower} porridge_bowls{Three Bowls} sled{Sledge} ice_skates{Ice Skates} skis{Skis} snowboard{Snowboard} hot_cocoa{Hot Cocoa} snow_globe{Snow Globe} snow_fort{Snow Fort} snowballs{Snowballs} icicles{Icicles} snowy_tree{Snowy Tree} snow_shovel{Snow Shovel} fireplace{Fireplace} arctic_fox{Arctic Fox} snowy_owl{Snowy Owl} reindeer{Reindeer} husky{Husky Puppy} sleigh{Sleigh} candy_cane{Candy Cane} snow_boots{Snow Boots} bobble_hat{Bobble Hat} ski_lift{Ski Lift} snowplow{Snow Plough} snowmobile{Snowmobile} frosty_window{Frosty Window} winter_cabin{Snowy Cabin} arctic_hare{Snow Bunny} snow_leopard{Snow Leopard} ice_castle{Ice Castle} thermos{Flask} wreath{Winter Wreath} camp_tent{Camping Tent} campfire{Campfire} lantern{Lantern} compass{Compass} hiking_backpack{Rucksack} binoculars{Binoculars} trail_map{Trail Map} flashlight{Torch} sleeping_bag{Sleeping Bag} smores{S\'mores} kayak{Kayak} fishing_rod{Fishing Rod} canteen{Water Canteen} camp_chair{Camping Chair} hiking_boot{Hiking Boot} log_pile{Log Pile} trail_sign{Trail Sign} camper_van{Camper Van} picnic_table{Picnic Table} bird_nest{Bird\'s Nest} firefly_jar{Firefly Jar} hammock{Hammock} camp_kettle{Camp Kettle} rope_bridge{Rope Bridge} waterfall{Waterfall} telescope{Telescope} walking_stick{Walking Stick} tree_stump{Tree Stump} life_jacket{Life Jacket} raft{Raft} shape_circle{Circle} shape_square{Square} shape_triangle{Triangle} shape_rectangle{Rectangle} shape_oval{Oval} shape_diamond{Diamond} shape_heart{Heart} shape_star{Star} shape_hexagon{Hexagon} shape_pentagon{Pentagon} shape_octagon{Octagon} shape_crescent{Crescent} shape_plus{Plus} shape_arrow{Arrow} shape_semicircle{Semicircle} shape_trapezoid{Trapezium} checkerboard{Checkerboard} polka_dots{Polka Dots} zigzag{Zigzag} mandala_flower{Flower Pattern} mandala_star{Star Pattern} bullseye{Target} quilt{Quilt} stained_glass{Stained Glass} honeycomb{Honeycomb} wave_pattern{Wavy Lines} kaleidoscope{Kaleidoscope} tangram_cat{Shape Cat} shape_robot{Shape Robot} shape_house{Shape House} one_eyed_monster{One-eyed Monster} furry_monster{Furry Monster} horned_monster{Horned Monster} blob_monster{Blob Monster} tall_monster{Tall Monster} tentacle_monster{Wiggly Monster} spotty_monster{Spotty Monster} three_eyed_monster{Three-eyed Monster} winged_monster{Flying Monster} fluffy_monster{Fluffy Monster} square_monster{Boxy Monster} ghost_friend{Friendly Ghost} slime_monster{Slime Monster} toothy_monster{Toothy Monster} sock_monster{Sock Puppet} robot_classic{Robot} robot_round{Round Robot} robot_tall{Tall Robot} robot_wheels{Wheelie Robot} robot_dog{Robot Dog} robot_cat{Robot Cat} robot_arm{Robot Arm} robot_tracks{Digger Robot} robot_propeller{Flying Robot} robot_bug{Robot Ladybird} robot_baby{Baby Robot} robot_chef{Chef Robot} robot_rocket{Rocket Robot} robot_music{Music Robot} robot_fish{Robot Fish} rocket_ship{Rocket Ship} space_shuttle{Space Shuttle} space_station{Space Station} moon_rover{Moon Rover} lunar_lander{Moon Lander} saturn{Saturn} jupiter{Jupiter} mars{Mars} neptune{Neptune} shooting_star{Shooting Star} constellation{Star Pattern} space_helmet{Space Helmet} rocket_launch{Rocket Launch} space_dog{Space Puppy} asteroid{Space Rock} galaxy{Galaxy} solar_system{Solar System} moon_base{Moon Base} space_probe{Space Probe} jetpack{Jetpack} space_capsule{Space Capsule} meteor_shower{Meteor Shower} space_suit{Space Suit} radio_telescope{Radio Dish} crescent_moon{Sleepy Moon} space_cat{Space Kitty} mission_patch{Space Badge} porthole{Space Window} alien_planet{Alien Planet} moon_flag{Flag on the Moon} lion_cub{Lion Cub} tiger_cub{Tiger Cub} bear_cub{Bear Cub} fox_cub{Fox Cub} baby_panda{Baby Panda} baby_koala{Baby Koala} baby_elephant{Baby Elephant} baby_giraffe{Baby Giraffe} baby_zebra{Baby Zebra} baby_hippo{Baby Hippo} baby_rhino{Baby Rhino} baby_monkey{Baby Monkey} baby_sloth{Baby Sloth} joey{Joey} fawn{Fawn} foal{Foal} bunny{Bunny} duckling{Duckling} gosling{Gosling} owlet{Owlet} baby_penguin{Penguin Chick} seal_pup{Seal Pup} baby_whale{Baby Whale} baby_dolphin{Baby Dolphin} baby_turtle{Baby Turtle} baby_otter{Baby Otter} baby_hedgehog{Baby Hedgehog} baby_llama{Baby Llama} baby_goat{Baby Goat} wolf_pup{Wolf Pup} firefighter_helmet{Firefighter Helmet} fire_hydrant{Fire Hydrant} fire_extinguisher{Fire Extinguisher} police_hat{Police Hat} police_badge{Police Badge} police_motorbike{Police Motorbike} doctor_bag{Doctor\'s Bag} stethoscope{Stethoscope} first_aid_kit{First Aid Kit} bandage{Plaster} wheelchair{Wheelchair} chef_hat{Chef\'s Hat} mail_bag{Mail Bag} envelope{Letter} post_box{Post Box} mail_van{Mail Van} pilot_cap{Pilot\'s Cap} lifeguard_tower{Lifeguard Tower} rescue_boat{Rescue Boat} rescue_helicopter{Rescue Helicopter} traffic_light{Traffic Light} lollipop_sign{Crossing Sign} recycling_bin{Recycling Bin} street_sweeper{Street Sweeper} barber_pole{Barber Pole} pet_carrier{Pet Carrier} dentist_chair{Dentist Chair} postal_stamp{Stamp} walkie_talkie{Walkie-talkie} book_cart{Book Trolley} crane{Crane} bulldozer{Bulldozer} dump_truck{Dump Truck} road_roller{Road Roller} forklift{Forklift} cherry_picker{Cherry Picker} wrecking_ball{Wrecking Ball} hard_hat{Hard Hat} traffic_cone{Traffic Cone} toolbox{Toolbox} hammer{Hammer} saw{Saw} screwdriver{Screwdriver} wrench{Spanner} pliers{Pliers} drill{Drill} paint_roller{Paint Roller} paint_tin{Paint Tin} ladder{Ladder} bricks{Bricks} brick_wall{Brick Wall} tape_measure{Tape Measure} spirit_level{Spirit Level} nuts_bolts{Nuts and Bolts} safety_vest{Safety Vest} work_boots{Work Boots} roadwork_sign{Roadworks Sign} barrier{Road Barrier} scaffold{Scaffolding} jackhammer{Jackhammer} badger{Badger} chipmunk{Chipmunk} mole{Mole} porcupine{Porcupine} bat{Bat} dormouse{Dormouse} lynx{Lynx} brown_hare{Hare} robin{Robin} blue_jay{Blue Jay} pine_marten{Pine Marten} stag_beetle{Stag Beetle} wild_boar{Wild Boar} opossum{Opossum} tree_hole{Owl in a Tree} pinecone{Pinecone} maple_leaf{Maple Leaf} oak_tree{Oak Tree} birch_tree{Birch Tree} fern{Fern} berry_bush{Berry Bush} toadstools{Toadstools} hollow_log{Hollow Log} spider_web{Spider Web} hazelnuts{Hazelnuts} leaf_pile{Leaf Pile} forest_stream{Forest Stream} woodland_cottage{Woodland Cottage} rabbit_burrow{Rabbit Burrow} autumn_tree{Autumn Tree} chameleon{Chameleon} tree_frog{Tree Frog} orangutan{Orangutan} lemur{Lemur} tapir{Tapir} macaw{Macaw} okapi{Okapi} anteater{Anteater} armadillo{Armadillo} iguana{Iguana} capybara{Capybara} gecko{Gecko} jaguar{Jaguar} red_panda{Red Panda} hornbill{Hornbill} cockatoo{Cockatoo} tamarin{Tamarin} kinkajou{Kinkajou} pangolin{Pangolin} jungle_butterfly{Blue Butterfly} leafcutter_ants{Leafcutter Ants} hibiscus{Hibiscus} orchid{Orchid} monstera_leaf{Giant Leaf} jungle_vines{Jungle Vines} bromeliad{Bromeliad} cacao_pod{Cocoa Pod} giant_waterlily{Giant Water Lily} explorer_hat{Explorer Hat} jungle_river{Jungle River} seesaw{Seesaw} sandbox{Sandpit} monkey_bars{Monkey Bars} merry_go_round{Roundabout} spring_rider{Spring Rider} climbing_frame{Climbing Frame} tire_swing{Tyre Swing} spiral_slide{Twisty Slide} park_bench{Park Bench} duck_pond{Duck Pond} park_gate{Park Gate} lamp_post{Lamp Post} bubble_wand{Bubbles} tricycle{Tricycle} wagon{Wagon} stroller{Pram} dog_walk{Dog Walk} trampoline{Trampoline} playhouse{Playhouse} zip_line{Zip Line} drinking_fountain{Water Fountain} picnic_blanket{Picnic Blanket} hopscotch{Hopscotch} toy_sailboat{Toy Sailboat} birdbath{Bird Bath} flower_bed{Flower Bed} basket_swing{Nest Swing} rope_net{Climbing Net} balance_beam{Balance Beam} play_tunnel{Play Tunnel} rolling_pin{Rolling Pin} whisk{Whisk} mixing_bowl{Mixing Bowl} frying_pan{Frying Pan} spatula{Spatula} oven_mitt{Oven Glove} cutting_board{Chopping Board} measuring_cup{Measuring Jug} egg_timer{Sand Timer} salt_pepper{Salt and Pepper} cheese_grater{Cheese Grater} ladle{Ladle} colander{Colander} bread_loaf{Bread Loaf} baguette{French Stick} bagel{Bagel} cinnamon_roll{Cinnamon Roll} cake_stand{Cake Stand} layer_cake{Layer Cake} cookie_cutters{Cookie Cutters} piping_bag{Icing Bag} egg_carton{Egg Box} milk_carton{Milk Carton} flour_sack{Flour Bag} butter_dish{Butter Dish} jam_jar{Jam Jar} sugar_bowl{Sugar Bowl} stand_mixer{Food Mixer} kitchen_scale{Kitchen Scales} baking_tray{Baking Tray} clown{Happy Clown} juggler{Juggler} acrobat{Acrobat} unicycle{Unicycle} trapeze{Trapeze} tightrope{Tightrope} stilts{Stilt Walker} clown_car{Clown Car} clown_shoes{Clown Shoes} ringmaster_hat{Top Hat} circus_cannon{Circus Cannon} strongman_weights{Big Weights} juggling_balls{Juggling Balls} juggling_pins{Juggling Clubs} spinning_plates{Spinning Plates} balance_ball{Star Ball} ring_toss{Ring Toss} hook_a_duck{Hook a Duck} high_striker{Strength Tester} helter_skelter{Helter Skelter} bumper_car{Bumper Car} teacup_ride{Teacup Ride} candy_apple{Toffee Apple} ticket_booth{Ticket Booth} circus_train{Circus Train} spotlight{Spotlight} bass_drum{Big Drum} prize_teddy{Prize Teddy} fun_house{Fun House} swing_boat{Swing Boat} happy_face{Happy} sad_face{Sad} grumpy_face{Grumpy} surprised_face{Surprised} sleepy_face{Sleepy} silly_face{Silly} laughing_face{Laughing} loving_face{Loving} shy_face{Shy} proud_face{Proud} worried_face{Worried} excited_face{Excited} cool_face{Cool} winking_face{Winking} thinking_face{Thinking} scared_face{Scared} crying_face{Crying} yawning_face{Yawning} confused_face{Confused} poorly_face{Feeling Poorly} hungry_face{Hungry} bored_face{Bored} giggly_face{Giggly} calm_face{Calm} brave_face{Brave} kissy_face{Kissy} dizzy_face{Dizzy} thankful_face{Thankful} cheeky_face{Cheeky} party_face{Party Face} pirate_hat{Pirate Hat} ship_wheel{Ship\'s Wheel} spyglass{Spyglass} gold_coins{Gold Coins} pirate_cannon{Pirate Cannon} pirate_flag{Pirate Flag} rowboat{Rowing Boat} treasure_island{Treasure Island} pirate_captain{Pirate Captain} pirate_girl{Pirate Girl} pirate_boots{Pirate Boots} water_barrel{Barrel} cannonballs{Cannonballs} crows_nest{Lookout Post} pearl_necklace{Pearl Necklace} jewels{Jewels} sea_serpent{Friendly Sea Serpent} x_marks_spot{X Marks the Spot} pirate_cat{Pirate Cat} ship_bell{Ship\'s Bell} ship_in_bottle{Ship in a Bottle} bandana{Bandana} treasure_bag{Treasure Sack} shipwreck{Sunken Ship} pier{Harbour} pirate_cove{Pirate Cove} gold_cup{Golden Cup} mop_bucket{Mop and Bucket} treasure_key{Treasure Key} ship_lantern{Ship Lantern} yarn_ball{Ball of Wool} knitting{Knitting} sewing_machine{Sewing Machine} buttons{Buttons} thread_spool{Cotton Reel} paint_tube{Paint Tube} paint_pots{Paint Pots} clay_pot{Clay Pot} origami_crane{Paper Bird} paper_chain{Paper Chain} bead_necklace{Bead Necklace} glitter_jar{Glitter Jar} stencil{Stencil} sticker_sheet{Sticker Sheet} pom_poms{Pom-poms} felt_pens{Felt-tip Pens} pottery_wheel{Pottery Wheel} paper_bag_puppet{Paper Bag Puppet} handprint{Handprint Art} rainbow_painting{Rainbow Painting} sketchbook{Sketchbook} craft_box{Craft Box} paper_crown{Paper Crown} tissue_flower{Tissue Paper Flower} pencil_pot{Pencil Pot} chalk_sticks{Chalk} playdough{Play Dough} weaving{Weaving} paper_snowflake{Paper Snowflake} tape_roll{Sticky Tape} shopping_cart{Shopping Trolley} shopping_basket{Shopping Basket} cash_register{Till} market_stall{Market Stall} fruit_crate{Fruit Crate} price_tag{Price Tag} shopping_bag{Shopping Bag} piggy_bank{Piggy Bank} coin_purse{Coin Purse} toy_shop{Toy Shop} flower_shop{Flower Shop} vending_machine{Snack Machine} gumball_machine{Gumball Machine} cereal_box{Cereal Box} juice_bottle{Juice Bottle} cheese_wheel{Cheese} tin_cans{Tin Cans} freezer_chest{Ice Lolly Freezer} balloon_stall{Balloon Seller} sweet_shop{Sweet Shop} delivery_bike{Delivery Bike} parcel{Parcel} veg_box{Vegetable Box} clothes_rail{Clothes Rail} hat_stand{Hat Stand} shop_bell{Shop Bell} bread_basket{Bread Basket} pizza_box{Pizza Box} popcorn_machine{Popcorn Machine} shoe_box{Shoe Box} tadpole{Tadpole} newt{Newt} toad{Toad} heron{Heron} kingfisher{Kingfisher} moorhen{Moorhen} koi{Koi Fish} goldfish{Goldfish} frogspawn{Frogspawn} river_otter{Otter} water_vole{Water Vole} crayfish{Crayfish} trout{Trout} salmon{Leaping Salmon} pond_snail{Pond Snail} damselfly{Damselfly} pond_skater{Pond Skater} bulrushes{Bulrushes} water_lily{Water Lily} duck_family{Duck Family} stepping_stones{Stepping Stones} wooden_bridge{Wooden Bridge} pond_net{Pond Net} water_wheel{Water Wheel} river_rocks{River Rocks} paper_boat{Paper Boat} rain_ripples{Rain on the Pond} willow_tree{Willow Tree} beaver_dam{Beaver Dam} river_bear{Bear at the River} suitcase{Suitcase} passport{Passport} postcard{Postcard} world_map{World Map} travel_pillow{Travel Pillow} luggage_tag{Luggage Tag} control_tower{Control Tower} cruise_ship{Cruise Ship} hotel{Hotel} luggage_trolley{Luggage Trolley} jumbo_jet{Jumbo Jet} seaplane{Seaplane} map_pin{Map Pin} roof_box_car{Holiday Car} caravan{Caravan} double_decker_bus{Double-decker Bus} tuk_tuk{Auto Rickshaw} gondola{Gondola} eiffel_tower{Eiffel Tower} taj_mahal{Taj Mahal} leaning_tower{Leaning Tower} pagoda{Pagoda} great_wall{Great Wall} opera_house{Opera House} colosseum{Colosseum} night_train{Night Train} travel_journal{Travel Diary} mountain_train{Mountain Train} ferry{Ferry} balloon_festival{Balloon Festival} letter_a{A is for Apple} letter_b{B is for Butterfly} letter_c{C is for Cat} letter_d{D is for Dog} letter_e{E is for Elephant} letter_f{F is for Frog} letter_g{G is for Giraffe} letter_h{H is for House} letter_i{I is for Ice Cream} letter_j{J is for Jellyfish} letter_k{K is for Kite} letter_l{L is for Lion} letter_m{M is for Moon} letter_n{N is for Narwhal} letter_o{O is for Owl} letter_p{P is for Penguin} letter_q{Q is for Quilt} letter_r{R is for Rabbit} letter_s{S is for Sun} letter_t{T is for Tiger} letter_u{U is for Unicorn} letter_v{V is for Violin} letter_w{W is for Whale} letter_x{X is for Xylophone} letter_y{Y is for Yarn} letter_z{Z is for Zebra} alphabet_train{Alphabet Train} letter_magnets{Letter Magnets} abc_book{ABC Book} letter_blocks{Letter Blocks} number_0{Zero (0)} number_1{One (1)} number_2{Two (2)} number_3{Three (3)} number_4{Four (4)} number_5{Five (5)} number_6{Six (6)} number_7{Seven (7)} number_8{Eight (8)} number_9{Nine (9)} number_10{Ten (10)} number_11{Eleven (11)} number_12{Twelve (12)} number_13{Thirteen (13)} number_14{Fourteen (14)} number_15{Fifteen (15)} number_16{Sixteen (16)} number_17{Seventeen (17)} number_18{Eighteen (18)} number_19{Nineteen (19)} number_20{Twenty (20)} number_train{Number Train} ten_frame{Ten Frame} number_cake{Number Cake} counting_bears{Counting Bears} number_rocket{Countdown Rocket} number_line{Number Line} tally_marks{Tally Marks} number_house{Number House} number_balloons{Number Balloons} test_tubes{Test Tubes} horseshoe_magnet{Magnet} lab_coat{Lab Coat} safety_goggles{Safety Goggles} baking_soda_volcano{Fizzy Volcano} prism_rainbow{Rainbow Prism} atom_model{Atom Model} bean_jar{Growing Bean} light_bulb{Light Bulb} battery{Battery} crystal_geode{Crystal Rock} rock_collection{Rock Collection} bug_hotel{Bug Hotel} funnel{Funnel} petri_dish{Petri Dish} weather_station{Weather Station} solar_panel{Solar Panel} wind_turbine{Wind Turbine} balance_scales{Balance Scales} bubbling_flask{Bubbling Flask} gears{Gears} pulley{Pulley} bottle_rocket{Bottle Rocket} water_cycle{Water Cycle} sundial{Sundial} young_scientist{Young Scientist} circuit{Simple Circuit} slime_jar{Slime Jar} pipette{Dropper} chemistry_set{Science Kit} steam_engine{Steam Engine} bullet_train{Bullet Train} freight_train{Goods Train} train_carriage{Train Carriage} station_platform{Station Platform} railway_signal{Railway Signal} level_crossing{Level Crossing} station_clock{Station Clock} conductor_cap{Train Driver\'s Cap} railway_bridge{Railway Bridge} train_tunnel{Tunnel} monorail{Monorail} funicular{Mountain Railway} sleeper_train{Sleeper Carriage} dining_car{Dining Carriage} guards_van{Caboose} water_tower{Water Tower} ticket_office{Ticket Office} model_railway{Toy Train Set} diesel_train{Diesel Train} train_whistle{Train Whistle} luggage_cart{Station Trolley} snow_train{Snow Plough Train} handcar{Handcar} departure_board{Departure Board} roundhouse{Engine Shed} mail_train{Mail Train} train_ticket{Train Ticket} train_driver{Train Driver} toy_train_engine{Happy Train} phoenix{Phoenix} griffin{Griffin} gnome_friend{Gnome Friend} friendly_yeti{Friendly Yeti} forest_elf{Forest Elf} pixie{Pixie} baby_dragon{Baby Dragon} unicorn_foal{Baby Unicorn} jackalope{Jackalope} cloud_whale{Sky Whale} rainbow_snail{Rainbow Snail} moon_cat{Moon Cat} winged_kitten{Winged Kitten} tooth_fairy{Tooth Fairy} merpup{Mer-puppy} dragon_egg{Dragon Egg} sea_pony{Sea Pony} flying_pig{Flying Pig} mushroom_sprite{Mushroom Sprite} lake_monster{Friendly Lake Monster} friendly_giant{Friendly Giant} wizard_owl{Wizard Owl} centaur{Centaur} cloud_sheep{Cloud Sheep} baby_kraken{Baby Kraken} star_bunny{Star Bunny} fairy_ring{Fairy Ring} sleeping_dragon{Sleepy Dragon} gnome_home{Gnome Home} dragon_rider{Dragon Ride} tugboat{Tugboat} fishing_boat{Fishing Boat} houseboat{Houseboat} paddle_steamer{Paddle Steamer} catamaran{Catamaran} hovercraft{Hovercraft} speedboat{Speedboat} junk_boat{Junk Boat} narrowboat{Canal Boat} icebreaker{Icebreaker} container_ship{Container Ship} dinghy{Little Dinghy} yacht{Yacht} jet_ski{Jet Ski} fireboat{Fireboat} tall_ship{Tall Ship} barge{River Barge} coracle{Coracle} dragon_boat{Dragon Boat} dhow{Dhow} outrigger_canoe{Outrigger Canoe} glass_bottom_boat{Glass-bottom Boat} swan_pedalo{Swan Pedalo} bumper_boat{Bumper Boat} lifeboat{Lifeboat} research_ship{Science Ship} marina{Marina} sailor_kid{Little Sailor} canal_lock{Canal Lock} bath_toy_boat{Bath Boat} tablet{Tablet} laptop{Laptop} smartphone{Phone} game_controller{Game Controller} smart_watch{Smart Watch} drone{Drone} printer{Printer} smart_speaker{Smart Speaker} desktop_computer{Computer} computer_mouse{Computer Mouse} usb_stick{Memory Stick} phone_charger{Charger} earbuds{Earbuds} vr_headset{VR Headset} video_camera{Video Camera} robot_vacuum{Robot Vacuum} e_reader{E-reader} webcam{Webcam} game_console{Games Console} handheld_game{Handheld Game} tv_remote{TV Remote} joystick{Joystick} satellite_dish{Satellite Dish} power_bank{Power Bank} coding_bot{Coding Robot} printer_3d{3D Printer} projector{Projector} arcade_machine{Arcade Machine} wifi_router{Wi-Fi Router} stylus_pen{Drawing Tablet} farmer{Farmer} farmhouse{Farmhouse} milk_churn{Milk Churn} apple_orchard{Apple Orchard} pumpkin_patch{Pumpkin Patch} corn_field{Corn Field} vegetable_patch{Vegetable Patch} green_watering_can{Green Watering Can} egg_basket{Basket of Eggs} beehive_box{Bee Hives} farm_gate{Farm Gate} sheepdog{Sheepdog} combine_harvester{Combine Harvester} grain_silo{Grain Silo} baby_calf{Little Calf} horse_stable{Stable} farm_stall{Farm Stall} berry_picking{Berry Picking} wheat_sheaf{Wheat Sheaf} seed_packets{Seed Packets} cabbage{Cabbage} enormous_turnip{The Giant Turnip} sheep_shearing{Woolly Jumper} muddy_piglets{Muddy Piglets} hay_ride{Hay Ride} rooster_vane{Rooster Weather Vane} cornucopia{Harvest Basket} corn_maze{Corn Maze} rooster_crow{Rooster Waking Up} barn_owl{Barn Owl} hero_girl{Super Girl Hero} hero_boy{Super Boy Hero} flying_hero{Flying Hero} hero_dog{Super Puppy} hero_cat{Super Kitty} hero_mask{Hero Mask} hero_boots{Hero Boots} hero_belt{Hero Belt} hero_badge{Hero Badge} hero_shield{Hero Crest} hero_car{Hero Car} hero_jet{Hero Jet} hero_hq{Hero Headquarters} kitten_rescue{Kitten Rescue} hero_team{Hero Team} hero_signal{Hero Signal} hero_bike{Hero Bike} hero_hamster{Super Hamster} robot_sidekick{Robot Sidekick} power_gloves{Hero Gloves} hero_watch{Hero Watch} hero_glider{Hero Glider} speedy_hero{Speedy Hero} strong_hero{Strong Hero} hero_training{Hero Training} hero_trophy{Hero Trophy} hero_grandma{Super Grandma} hero_baby{Super Baby} hero_teddy{Super Teddy} hero_comic{Hero Comic} washing_hands{Washing Hands} brushing_teeth{Brushing Teeth} healthy_plate{Healthy Plate} fruit_bowl{Fruit Bowl} glass_of_water{Glass of Water} morning_stretch{Morning Stretch} tree_pose{Tree Pose} jogging{Going for a Run} bike_ride{Bike Ride} swimming{Swimming} skipping{Skipping} sleeping_well{Sleeping Well} sun_safety{Sun Safety} tissue_sneeze{Catch That Sneeze} veggie_basket{Veggie Basket} salad_bowl{Salad Bowl} smoothie{Fruit Smoothie} lunch_box{Healthy Lunch} doctor_checkup{Doctor Check-up} happy_heart{Happy Heart} strong_muscles{Strong Muscles} drinking_milk{Glass of Milk} nature_walk{Nature Walk} breakfast_table{Breakfast Time} jumping_jacks{Star Jumps} calm_breathing{Calm Breathing} clean_teeth_smile{Sparkly Smile} hair_brushing{Brushing Hair} water_bottle_kid{Drink Your Water} tidy_up{Tidy Up Time} meerkat{Meerkat} warthog{Warthog} gazelle{Gazelle} wildebeest{Wildebeest} fennec_fox{Fennec Fox} desert_tortoise{Desert Tortoise} oasis{Oasis} sand_dunes{Sand Dunes} baobab_tree{Baobab Tree} acacia_tree{Acacia Tree} termite_mound{Termite Mound} jackrabbit{Jackrabbit} roadrunner{Roadrunner} aardvark{Aardvark} safari_jeep{Safari Jeep} safari_hat{Safari Hat} watering_hole{Watering Hole} savanna_sunset{Savanna Sunset} prickly_pear{Prickly Pear} tumbleweed{Tumbleweed} desert_flower{Desert Bloom} balloon_safari{Balloon Safari} camel_caravan{Camel Train} dung_beetle{Rolling Beetle} weaver_nest{Weaver Bird Nest} leopard{Leopard} secretary_bird{Secretary Bird} mongoose{Mongoose} buffalo{Buffalo} desert_camp{Desert Camp} happy_avocado{Happy Avocado} sushi_roll{Sushi Friends} dumplings{Dumpling Buddies} rice_ball{Rice Ball} pineapple_pal{Pineapple Pal} kiwi_slice{Kiwi Slice} mango_smile{Smiley Mango} coconut_friend{Coconut Friend} pea_pod_family{Peas in a Pod} bento_box{Bento Box} steamed_bun{Steamed Bun} pudding_cup{Wobbly Pudding} macaron_stack{Macaron Tower} fruit_kebab{Fruit Stick} berry_tart{Berry Tart} boba_tea{Bubble Tea} cherry_twins{Cherry Twins} fries_box{Happy Fries} mochi_trio{Mochi Friends} boiled_egg{Egg Friend} blueberry_bunch{Blueberry Bunch} spring_roll{Spring Rolls} tofu_cube{Tofu Cube} happy_burrito{Happy Burrito} yogurt_pot{Yogurt Pot} pepper_pals{Pepper Pals} happy_radish{Happy Radish} fortune_cookie{Fortune Cookie} jelly_beans{Jelly Bean Jar} dragon_fruit{Dragon Fruit} ballerina{Ballerina} tap_dancer{Tap Dancer} hip_hop_dancer{Street Dancer} theatre_masks{Theatre Masks} stage_lights{Stage Lights} karaoke{Singing Star} show_ticket{Show Ticket} magician{Magician} marionette{String Puppet} costume_trunk{Dress-up Trunk} tap_shoes{Tap Shoes} disco_dancer{Disco Dancer} ribbon_dancer{Ribbon Dancer} cheerleader{Cheerleader} dance_studio{Dance Studio} theatre_seats{Theatre Seats} curtain_call{Taking a Bow} folk_dancers{Dancing in a Circle} ice_dancer{Ice Dancer} breakdancer{Break Dancer} dance_mat{Dance Mat} music_speaker{Party Speaker} dressing_room{Dressing Room Mirror} talent_show{Talent Show} lion_dance{Lion Dance} conga_line{Party Dance} tambourine_dancer{Tambourine Dance} microphone_star{Shining Star} marching_drummer{Marching Drummer} shadow_puppets{Shadow Puppets} sparrow{Sparrow} blue_tit{Blue Tit} cardinal{Cardinal} goldfinch{Goldfinch} bluebird{Bluebird} kookaburra{Kookaburra} pelican{Pelican} magpie{Magpie} wren{Wren} budgie{Budgie} lovebirds{Lovebirds} cockatiel{Cockatiel} canary{Canary} dove{Dove} swallow{Swallow} pheasant{Pheasant} quail{Quail} emu{Emu} scarlet_ibis{Scarlet Ibis} hoopoe{Hoopoe} bee_eater{Bee-eater} oriole{Oriole} albatross{Albatross} blackbird{Blackbird} starling{Starling} mandarin_duck{Mandarin Duck} lyrebird{Lyrebird} dancing_crane{Dancing Crane} bird_feeder{Bird Feeder} birdwatching{Birdwatching} electric_car{Electric Car} charging_station{Charging Station} car_wash{Car Wash} garage_workshop{Car Garage} parking_lot{Car Park} roundabout{Traffic Roundabout} zebra_crossing{Zebra Crossing} stop_sign{Road Signs} toll_booth{Toll Booth} highway{Motorway} mountain_road{Mountain Road} convertible{Convertible} limousine{Long Limo} pickup_truck{Pick-up Truck} car_transporter{Car Carrier} concrete_truck{Concrete Mixer} recycling_truck{Recycling Truck} go_kart{Go-kart} monster_truck{Monster Truck} vintage_car{Old-time Car} sports_car{Sports Car} steering_wheel{Steering Wheel} toy_car_track{Toy Car Track} road_trip{Road Trip} drive_in_movie{Drive-in Cinema} bike_lane{Bike Lane} petrol_pump{Fuel Pump} tyre_change{Changing a Tyre} car_dashboard{Car Dashboard} minibus{Minibus} other{id}}'**
  String pictureName(String id);

  /// The name of a picture group, by its id.
  ///
  /// In en, this message translates to:
  /// **'{id, select, flowers_garden{Flowers & Garden} pets_farm{Pets & Farm} wild_animals{Wild Animals} birds_insects{Birds & Insects} underwater_world{Underwater World} vehicles{Vehicles} buildings_places{Buildings & Places} fruits_vegetables{Fruits & Vegetables} sky_weather{Sky & Weather} toys_imagination{Toys & Imagination} food_treats{Yummy Treats} dino_world{Dino World} music_time{Music Time} sports_games{Sports & Games} clothes_dressup{Clothes & Dress-up} around_home{Around the Home} bath_bedtime{Bath & Bedtime} school_time{School Time} beach_summer{Beach & Summer} party_time{Party Time} fairy_tales{Fairy Tales} winter_fun{Winter Fun} camping_outdoors{Camping & Outdoors} shapes_patterns{Shapes & Patterns} monsters_robots{Monsters & Robots} space_adventure{Space Adventure} baby_animals{Baby Animals} helpers_jobs{Helpers & Jobs} construction_site{Construction Site} woodland_forest{Woodland Friends} rainforest{Rainforest} park_playground{Park & Playground} kitchen_baking{Kitchen & Baking} circus_fair{Circus & Fair} feelings_faces{Feelings & Faces} pirate_adventure{Pirate Adventure} arts_crafts{Arts & Crafts} shop_market{Shops & Market} pond_river{Pond & River} travel_time{Travel Time} alphabet_abc{Alphabet ABC} numbers_123{Numbers 123} science_lab{Little Scientists} trains_railway{Trains & Railways} magical_creatures{Magical Creatures} boats_ships{Boats & Ships} tech_gadgets{Tech & Gadgets} farm_harvest{Farm & Harvest} little_heroes{Little Heroes} healthy_me{Healthy Me} desert_savanna{Desert & Savanna} cute_food{Cute Food Friends} dance_show{Dance & Show} bird_friends{Bird Friends} cars_roads{Cars & Roads} other{id}}'**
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
