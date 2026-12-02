// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for German (`de`).
class AppLocalizationsDe extends AppLocalizations {
  AppLocalizationsDe([String locale = 'de']) : super(locale);

  @override
  String get appTitle => 'Color Sprout';

  @override
  String get back => 'Zurück';

  @override
  String get cancel => 'Abbrechen';

  @override
  String get yes => 'Ja';

  @override
  String get no => 'Nein';

  @override
  String get play => 'Spielen';

  @override
  String get keepColoring => 'Weitermalen';

  @override
  String keepColoringPicture(String title) {
    return 'Weitermalen: $title';
  }

  @override
  String get myArtwork => 'Meine Bilder';

  @override
  String get grownUps => 'Eltern';

  @override
  String get grownUpsSettings => 'Einstellungen für Eltern';

  @override
  String get splashSemantics => 'Color Sprout startet. Tippen zum Überspringen.';

  @override
  String get pickAPicture => 'Wähle ein Bild';

  @override
  String get continueColoring => 'Weitermalen';

  @override
  String continuePicture(String title) {
    return '$title weitermalen';
  }

  @override
  String pictureCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(count, locale: localeName, other: '$count Bilder', one: '1 Bild');
    return '$_temp0';
  }

  @override
  String categoryCardSemantics(String title, String pictures) {
    return '$title, $pictures';
  }

  @override
  String pictureStarted(String title) {
    return '$title, angefangen';
  }

  @override
  String get sayPickColor => 'Such dir eine Farbe aus und mal damit das Bild an!';

  @override
  String get startAgainQuestion => 'Dieses Bild neu anfangen?';

  @override
  String get startAgain => 'Neu anfangen';

  @override
  String get keepIt => 'Behalten';

  @override
  String get savedSay => 'Dein Bild ist gespeichert!';

  @override
  String get tryAgain => 'Nochmal versuchen';

  @override
  String get pictureCouldNotOpen => 'Dieses Bild konnte leider nicht geöffnet werden.';

  @override
  String get undo => 'Rückgängig';

  @override
  String get redo => 'Wiederholen';

  @override
  String get startPictureAgain => 'Bild neu anfangen';

  @override
  String get soundOn => 'Ton an';

  @override
  String get soundOff => 'Ton aus';

  @override
  String get save => 'Speichern';

  @override
  String get dragColorHint => 'Zieh eine Farbe auf einen Teil oder den Hintergrund!';

  @override
  String get savingPicture => 'Dein Bild wird gespeichert…';

  @override
  String coloringPictureSemantics(String title) {
    return 'Malbild: $title';
  }

  @override
  String get modeFill => 'Füllen';

  @override
  String get modeDraw => 'Malen';

  @override
  String get modeStickers => 'Sticker';

  @override
  String modeSemantics(String mode) {
    return 'Modus $mode';
  }

  @override
  String get clear => 'Löschen';

  @override
  String get clearDrawing => 'Zeichnung löschen';

  @override
  String brushSemantics(String size) {
    return 'Pinsel $size';
  }

  @override
  String stickerSemantics(String name) {
    return 'Sticker $name';
  }

  @override
  String get moreColors => 'Mehr Farben';

  @override
  String get sharingNotAvailable => 'Teilen ist auf diesem Gerät nicht möglich.';

  @override
  String get picture => 'Bild';

  @override
  String yourPictureSemantics(String title) {
    return 'Dein Bild: $title';
  }

  @override
  String get colorAnotherPicture => 'Noch ein Bild malen';

  @override
  String get backToGallery => 'Zurück zur Galerie';

  @override
  String get savePicture => 'Bild speichern';

  @override
  String get share => 'Teilen';

  @override
  String get savedToPhotos => 'In deinen Fotos gespeichert!';

  @override
  String get savedInMyArtwork => 'In Meine Bilder gespeichert!';

  @override
  String get keptSafeInMyArtwork => 'Sicher in Meine Bilder';

  @override
  String get saveFailed => 'Hoppla! Das hat nicht geklappt.';

  @override
  String get savedInAppDetail => 'Du kannst es jederzeit von hier aus teilen.';

  @override
  String get permissionDeniedDetail =>
      'Der Fotozugriff ist aus, daher wurde das Bild nicht zur Galerie hinzugefügt. Ein Erwachsener kann ihn in den Einstellungen erlauben, oder nutze Teilen.';

  @override
  String get saveFailedDetail => 'Dein Bild ist noch da. Bitte versuch es nochmal.';

  @override
  String get yourPicturesLiveHere => 'Hier wohnen deine Bilder!';

  @override
  String get startColoring => 'Losmalen';

  @override
  String get throwAwayQuestion => 'Dieses Bild wegwerfen?';

  @override
  String get throwAway => 'Wegwerfen';

  @override
  String lookAtPicture(String title) {
    return '$title ansehen';
  }

  @override
  String get continueColoringTooltip => 'Weitermalen';

  @override
  String get preview => 'Vorschau';

  @override
  String get delete => 'Löschen';

  @override
  String get forGrownUps => 'Für Eltern';

  @override
  String parentGateQuestion(int a, int b) {
    return 'Tippe zum Fortfahren auf das Ergebnis von $a + $b.';
  }

  @override
  String get dragColorOntoPicture => 'Zieh eine Farbe auf das Bild';

  @override
  String get settingsTitle => 'Für Eltern';

  @override
  String get sectionLanguage => 'Sprache';

  @override
  String get languageNote => 'Ändert alle Texte der App und die gesprochenen Hinweise.';

  @override
  String get sectionAppearance => 'Darstellung';

  @override
  String get themeSystem => 'Auto';

  @override
  String get themeLight => 'Hell';

  @override
  String get themeDark => 'Dunkel';

  @override
  String get themeSystemNote => 'Folgt der hellen oder dunklen Einstellung dieses Geräts.';

  @override
  String get themeLightNote => 'Hell und sonnig, ideal für tagsüber.';

  @override
  String get themeDarkNote => 'Sanftere Farben, angenehmer für die Augen am Abend.';

  @override
  String get sectionSoundAndFeel => 'Ton & Gefühl';

  @override
  String get music => 'Musik';

  @override
  String get musicNote => 'Eine ruhige Hintergrundmelodie';

  @override
  String get soundEffects => 'Soundeffekte';

  @override
  String get soundEffectsNote => 'Leise Klicks und Glöckchen';

  @override
  String get spokenPrompts => 'Gesprochene Hinweise';

  @override
  String get spokenPromptsNote => 'Sagt Farbnamen und kurze Tipps';

  @override
  String get vibration => 'Vibration';

  @override
  String get vibrationNote => 'Sanftes Vibrieren beim Tippen';

  @override
  String get reduceMotion => 'Bewegung reduzieren';

  @override
  String get reduceMotionNote => 'Weniger Animationen und Glitzer';

  @override
  String get sectionHelp => 'Hilfe für Ihr Kind';

  @override
  String get howToPlay => 'So wird gespielt';

  @override
  String get howToPlayNote => 'Eine kurze Bildanleitung zum gemeinsamen Anschauen';

  @override
  String get demonstration => 'Vorführung';

  @override
  String get demonstrationNote => 'Zeigt beim ersten Mal, wie man eine Farbe zieht';

  @override
  String get showDemoAgain => 'Vorführung erneut zeigen';

  @override
  String get demoWillPlay => 'Sie läuft, wenn das nächste Bild geöffnet wird.';

  @override
  String get automaticHints => 'Automatische Tipps';

  @override
  String get automaticHintsNote => 'Hebt nach einer Pause sanft einen Teil zum Ausmalen hervor';

  @override
  String get sectionAgeMode => 'Altersmodus';

  @override
  String get ageLittleArtist => 'Kleiner Künstler';

  @override
  String get ageLittleArtistAges => '2–3 Jahre';

  @override
  String get ageCreativeExplorer => 'Kreativer Entdecker';

  @override
  String get ageCreativeExplorerAges => '4–5 Jahre';

  @override
  String get ageLittleNote => 'Größere Farbknöpfe, drei einfache Malwerkzeuge, keine Sticker.';

  @override
  String get ageExplorerNote => 'Alle vier Malwerkzeuge, Pinselgrößen, mehr Farben und Sticker.';

  @override
  String get sectionCreativeTools => 'Kreativ-Werkzeuge';

  @override
  String get drawingTools => 'Malwerkzeuge';

  @override
  String get drawingToolsNote => 'Bleistift, Wachsmalstift, Filzstift, Wasserfarbe und Radiergummi';

  @override
  String get stickers => 'Sticker';

  @override
  String get stickersNote => 'Optionale Sticker-Leiste (Kreativer Entdecker)';

  @override
  String get defaultBrushSize => 'Standard-Pinselgröße';

  @override
  String get sectionStorage => 'Bilderspeicher';

  @override
  String picturesSavedOnDevice(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count Bilder auf diesem Gerät gespeichert',
      one: '1 Bild auf diesem Gerät gespeichert',
      zero: 'Keine Bilder auf diesem Gerät gespeichert',
    );
    return '$_temp0';
  }

  @override
  String get storageNote =>
      'Bearbeitbare Bilder werden privat in der App gespeichert. Gespeicherte PNGs kommen in die Fotogalerie, wenn erlaubt, und eine Kopie bleibt zum Teilen in der App.';

  @override
  String get deleteAllArtwork => 'Alle Bilder löschen';

  @override
  String get deleteAllNote => 'Bereits in der Fotogalerie gespeicherte Bilder bleiben erhalten.';

  @override
  String get deleteAllQuestion => 'Alle Bilder löschen?';

  @override
  String get deleteAllWarning =>
      'Damit werden alle bearbeitbaren Bilder von diesem Gerät entfernt. Das kann nicht rückgängig gemacht werden.';

  @override
  String get deleteAll => 'Alle löschen';

  @override
  String get sectionPrivacy => 'Datenschutz';

  @override
  String get privacyNote =>
      'Color Sprout funktioniert komplett offline. Keine Konten, keine Werbung, keine In-App-Käufe, keine Analysen und kein Tracking, und die App fragt nie nach Namen, Fotos, Kontakten oder dem Mikrofon. Fotozugriff wird nur angefragt, um ein Bild beim Tippen auf „Bild speichern“ zur Galerie hinzuzufügen, und eine Ablehnung schränkt nichts ein.';

  @override
  String get howToPlayTitle => 'So wird gespielt';

  @override
  String get howStep1Title => 'Such dir ein Bild aus';

  @override
  String get howStep1Body =>
      'Tippe auf Spielen, wähle eine Gruppe und tippe dann auf ein Bild, um es zu öffnen.';

  @override
  String get howStep2Title => 'Wähle eine Farbe';

  @override
  String get howStep2Body => 'Tippe unten auf eine Farbe. Ein Häkchen zeigt, welche du gewählt hast.';

  @override
  String get howStep3Title => 'Mal es aus';

  @override
  String get howStep3Body => 'Tippe auf einen Teil des Bildes oder zieh die Farbe darauf, um ihn auszumalen.';

  @override
  String get howStep4Title => 'Malen und Sticker kleben';

  @override
  String get howStep4Body =>
      'Wechsle zu Malen für Wachsmalstifte, Bleistifte und mehr. Mit Stickern kommen Sterne, Herzen und Regenbögen dazu.';

  @override
  String get howStep5Title => 'Hoppla? Kein Problem!';

  @override
  String get howStep5Body =>
      'Tippe auf Rückgängig, um den letzten Schritt zurückzunehmen, oder auf Neu anfangen für ein frisches Blatt.';

  @override
  String get howStep6Title => 'Speichern und teilen';

  @override
  String get howStep6Body =>
      'Tippe auf Speichern, damit dein Bild in Meine Bilder bleibt. Ein Erwachsener kann es mit der Familie teilen.';

  @override
  String get next => 'Weiter';

  @override
  String get previous => 'Zurück';

  @override
  String get letsPlay => 'Los geht’s!';

  @override
  String stepOf(int current, int total) {
    return 'Schritt $current von $total';
  }

  @override
  String pictureName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flower': 'Blume',
      'flower_pot': 'Blumentopf',
      'tree': 'Baum',
      'mushroom': 'Pilz',
      'leaf': 'Blatt',
      'tulip': 'Tulpe',
      'sunflower': 'Sonnenblume',
      'cactus': 'Kaktus',
      'rose': 'Rose',
      'daisy': 'Gänseblümchen',
      'cat': 'Katze',
      'dog': 'Hund',
      'cow': 'Kuh',
      'pig': 'Schwein',
      'chicken': 'Huhn',
      'horse': 'Pferd',
      'sheep': 'Schaf',
      'rabbit': 'Hase',
      'goat': 'Ziege',
      'mouse': 'Maus',
      'elephant': 'Elefant',
      'turtle': 'Schildkröte',
      'lion': 'Löwe',
      'monkey': 'Affe',
      'giraffe': 'Giraffe',
      'zebra': 'Zebra',
      'panda': 'Panda',
      'fox': 'Fuchs',
      'hippo': 'Nilpferd',
      'koala': 'Koala',
      'bird': 'Vogel',
      'duck': 'Ente',
      'owl': 'Eule',
      'butterfly': 'Schmetterling',
      'bee': 'Biene',
      'ladybug': 'Marienkäfer',
      'snail': 'Schnecke',
      'parrot': 'Papagei',
      'penguin': 'Pinguin',
      'dragonfly': 'Libelle',
      'fish': 'Fisch',
      'octopus': 'Krake',
      'whale': 'Wal',
      'crab': 'Krabbe',
      'seahorse': 'Seepferdchen',
      'starfish': 'Seestern',
      'dolphin': 'Delfin',
      'jellyfish': 'Qualle',
      'shark': 'Hai',
      'clam': 'Muschel',
      'car': 'Auto',
      'bus': 'Bus',
      'train': 'Zug',
      'airplane': 'Flugzeug',
      'boat': 'Boot',
      'bicycle': 'Fahrrad',
      'truck': 'Lastwagen',
      'helicopter': 'Hubschrauber',
      'motorcycle': 'Motorrad',
      'submarine': 'U-Boot',
      'house': 'Haus',
      'school': 'Schule',
      'castle': 'Burg',
      'shop': 'Laden',
      'windmill': 'Windmühle',
      'barn': 'Scheune',
      'lighthouse': 'Leuchtturm',
      'igloo': 'Iglu',
      'tent': 'Zelt',
      'bridge': 'Brücke',
      'apple': 'Apfel',
      'banana': 'Banane',
      'strawberry': 'Erdbeere',
      'carrot': 'Karotte',
      'corn': 'Mais',
      'grapes': 'Trauben',
      'watermelon': 'Wassermelone',
      'pear': 'Birne',
      'tomato': 'Tomate',
      'broccoli': 'Brokkoli',
      'sun': 'Sonne',
      'cloud': 'Wolke',
      'rainbow': 'Regenbogen',
      'moon': 'Mond',
      'snowman': 'Schneemann',
      'star_sky': 'Stern',
      'lightning': 'Blitz',
      'umbrella': 'Regenschirm',
      'hot_air_balloon': 'Heißluftballon',
      'raincloud': 'Regenwolke',
      'teddy_bear': 'Teddybär',
      'ball': 'Ball',
      'kite': 'Drachen',
      'toy_robot': 'Spielzeugroboter',
      'toy_rocket': 'Spielzeugrakete',
      'drum': 'Trommel',
      'blocks': 'Bauklötze',
      'doll': 'Puppe',
      'yo_yo': 'Jo-Jo',
      'puzzle': 'Puzzle',
      'dandelion': 'Pusteblume',
      'lotus': 'Lotus',
      'poppy': 'Mohnblume',
      'bluebell': 'Glockenblume',
      'cherry_blossom': 'Kirschblüte',
      'bouquet': 'Blumenstrauß',
      'watering_can': 'Gießkanne',
      'wheelbarrow': 'Schubkarre',
      'birdhouse': 'Vogelhaus',
      'garden_gnome': 'Gartenzwerg',
      'pine_tree': 'Tanne',
      'palm_tree': 'Palme',
      'acorn': 'Eichel',
      'clover': 'Kleeblatt',
      'seedling': 'Keimling',
      'shovel': 'Schaufel',
      'garden_bench': 'Gartenbank',
      'beehive': 'Bienenstock',
      'lily_pad': 'Seerosenblatt',
      'lavender': 'Lavendel',
      'hamster': 'Hamster',
      'guinea_pig': 'Meerschweinchen',
      'fish_bowl': 'Goldfischglas',
      'donkey': 'Esel',
      'llama': 'Lama',
      'rooster': 'Hahn',
      'chick': 'Küken',
      'turkey': 'Truthahn',
      'goose': 'Gans',
      'lamb': 'Lamm',
      'piglet': 'Ferkel',
      'puppy': 'Welpe',
      'kitten': 'Kätzchen',
      'pony': 'Pony',
      'calf': 'Kalb',
      'tractor': 'Traktor',
      'scarecrow': 'Vogelscheuche',
      'dog_house': 'Hundehütte',
      'hay_bale': 'Heuballen',
      'hen_house': 'Hühnerstall',
      'tiger': 'Tiger',
      'bear': 'Bär',
      'rhino': 'Nashorn',
      'kangaroo': 'Känguru',
      'crocodile': 'Krokodil',
      'camel': 'Kamel',
      'deer': 'Hirsch',
      'wolf': 'Wolf',
      'raccoon': 'Waschbär',
      'squirrel': 'Eichhörnchen',
      'hedgehog': 'Igel',
      'sloth': 'Faultier',
      'gorilla': 'Gorilla',
      'cheetah': 'Gepard',
      'polar_bear': 'Eisbär',
      'frog': 'Frosch',
      'snake': 'Schlange',
      'moose': 'Elch',
      'beaver': 'Biber',
      'skunk': 'Stinktier',
      'flamingo': 'Flamingo',
      'peacock': 'Pfau',
      'swan': 'Schwan',
      'eagle': 'Adler',
      'toucan': 'Tukan',
      'hummingbird': 'Kolibri',
      'woodpecker': 'Specht',
      'pigeon': 'Taube',
      'ostrich': 'Strauß',
      'stork': 'Storch',
      'puffin': 'Papageitaucher',
      'crow': 'Krähe',
      'ant': 'Ameise',
      'caterpillar': 'Raupe',
      'grasshopper': 'Grashüpfer',
      'spider': 'Spinne',
      'firefly': 'Glühwürmchen',
      'beetle': 'Käfer',
      'moth': 'Motte',
      'worm': 'Wurm',
      'sea_turtle': 'Meeresschildkröte',
      'squid': 'Tintenfisch',
      'lobster': 'Hummer',
      'shrimp': 'Garnele',
      'stingray': 'Rochen',
      'pufferfish': 'Kugelfisch',
      'clownfish': 'Clownfisch',
      'angelfish': 'Kaiserfisch',
      'swordfish': 'Schwertfisch',
      'seal': 'Robbe',
      'walrus': 'Walross',
      'narwhal': 'Narwal',
      'eel': 'Aal',
      'coral': 'Koralle',
      'sea_urchin': 'Seeigel',
      'conch': 'Muschelschale',
      'anchor': 'Anker',
      'treasure_chest': 'Schatztruhe',
      'sea_otter': 'Seeotter',
      'seaweed': 'Seetang',
      'fire_truck': 'Feuerwehrauto',
      'police_car': 'Polizeiauto',
      'ambulance': 'Krankenwagen',
      'taxi': 'Taxi',
      'digger': 'Bagger',
      'cement_mixer': 'Betonmischer',
      'race_car': 'Rennauto',
      'van': 'Lieferwagen',
      'jeep': 'Geländewagen',
      'garbage_truck': 'Müllauto',
      'ice_cream_truck': 'Eiswagen',
      'tow_truck': 'Abschleppwagen',
      'sailboat': 'Segelboot',
      'ship': 'Schiff',
      'canoe': 'Kanu',
      'scooter': 'Roller',
      'skateboard': 'Skateboard',
      'tram': 'Straßenbahn',
      'cable_car': 'Seilbahn',
      'blimp': 'Zeppelin',
      'hospital': 'Krankenhaus',
      'fire_station': 'Feuerwache',
      'skyscraper': 'Wolkenkratzer',
      'apartment': 'Wohnhaus',
      'cottage': 'Häuschen',
      'treehouse': 'Baumhaus',
      'pyramid': 'Pyramide',
      'library': 'Bücherei',
      'bakery': 'Bäckerei',
      'cafe': 'Café',
      'wishing_well': 'Wunschbrunnen',
      'fountain': 'Brunnen',
      'gazebo': 'Pavillon',
      'log_cabin': 'Blockhütte',
      'clock_tower': 'Uhrturm',
      'hut': 'Hütte',
      'playground_slide': 'Rutsche',
      'swing_set': 'Schaukel',
      'carousel': 'Karussell',
      'ferris_wheel': 'Riesenrad',
      'orange': 'Orange',
      'lemon': 'Zitrone',
      'cherry': 'Kirschen',
      'pineapple': 'Ananas',
      'peach': 'Pfirsich',
      'plum': 'Pflaume',
      'kiwi': 'Kiwi',
      'mango': 'Mango',
      'coconut': 'Kokosnuss',
      'avocado': 'Avocado',
      'blueberries': 'Blaubeeren',
      'pumpkin': 'Kürbis',
      'eggplant': 'Aubergine',
      'potato': 'Kartoffel',
      'onion': 'Zwiebel',
      'peas': 'Erbsen',
      'bell_pepper': 'Paprika',
      'cucumber': 'Gurke',
      'radish': 'Radieschen',
      'lettuce': 'Salat',
      'snowflake': 'Schneeflocke',
      'tornado': 'Tornado',
      'windsock': 'Windsack',
      'planet': 'Planet',
      'comet': 'Komet',
      'earth': 'Erde',
      'raindrop': 'Regentropfen',
      'rain_boots': 'Gummistiefel',
      'raincoat': 'Regenmantel',
      'thermometer': 'Thermometer',
      'mountain': 'Berg',
      'volcano': 'Vulkan',
      'sunset': 'Sonnenuntergang',
      'parachute': 'Fallschirm',
      'weather_vane': 'Wetterhahn',
      'sun_cloud': 'Sonne und Wolke',
      'snow_cloud': 'Schneewolke',
      'sunglasses': 'Sonnenbrille',
      'mittens': 'Fäustlinge',
      'satellite': 'Satellit',
      'spinning_top': 'Kreisel',
      'rubber_duck': 'Quietscheente',
      'toy_train': 'Spielzeugeisenbahn',
      'rocking_horse': 'Schaukelpferd',
      'xylophone': 'Xylofon',
      'balloons': 'Luftballons',
      'jack_in_the_box': 'Springteufel',
      'sandcastle': 'Sandburg',
      'magic_wand': 'Zauberstab',
      'unicorn': 'Einhorn',
      'dragon': 'Drache',
      'dinosaur': 'Dinosaurier',
      'wizard_hat': 'Zauberhut',
      'crown': 'Krone',
      'pirate_ship': 'Piratenschiff',
      'ufo': 'Ufo',
      'alien': 'Außerirdischer',
      'astronaut': 'Astronaut',
      'toy_piano': 'Spielzeugklavier',
      'paper_plane': 'Papierflieger',
      'cupcake': 'Cupcake',
      'ice_cream_cone': 'Eiswaffel',
      'pizza': 'Pizza',
      'donut': 'Donut',
      'cookie': 'Keks',
      'lollipop': 'Lutscher',
      'sandwich': 'Sandwich',
      'burger': 'Burger',
      'hot_dog': 'Hotdog',
      'taco': 'Taco',
      'pancakes': 'Pfannkuchen',
      'waffle': 'Waffel',
      'popcorn': 'Popcorn',
      'candy': 'Bonbon',
      'muffin': 'Muffin',
      'pretzel': 'Brezel',
      'croissant': 'Croissant',
      'cheese': 'Käse',
      'fried_egg': 'Spiegelei',
      'juice_box': 'Saftpäckchen',
      'milkshake': 'Milchshake',
      'cereal_bowl': 'Müslischale',
      'soup_bowl': 'Suppe',
      'noodles': 'Nudeln',
      'honey_pot': 'Honigtopf',
      'toast': 'Toast',
      'gingerbread_man': 'Lebkuchenmann',
      'jelly': 'Wackelpudding',
      'popsicle': 'Eis am Stiel',
      'pie': 'Kuchen',
      't_rex': 'T. rex',
      'triceratops': 'Triceratops',
      'stegosaurus': 'Stegosaurus',
      'brachiosaurus': 'Brachiosaurus',
      'pterodactyl': 'Flugsaurier',
      'ankylosaurus': 'Ankylosaurus',
      'parasaurolophus': 'Parasaurolophus',
      'velociraptor': 'Raptor',
      'diplodocus': 'Diplodocus',
      'spinosaurus': 'Spinosaurus',
      'plesiosaur': 'Plesiosaurier',
      'pachycephalosaurus': 'Pachycephalosaurus',
      'iguanodon': 'Iguanodon',
      'dimetrodon': 'Dimetrodon',
      'mosasaur': 'Mosasaurier',
      'archaeopteryx': 'Urvogel',
      'dino_egg': 'Dino-Ei',
      'hatching_dino': 'Schlüpfender Dino',
      'baby_dino': 'Dino-Baby',
      'dino_footprint': 'Dino-Fußabdruck',
      'fossil': 'Fossil',
      'dino_bone': 'Dino-Knochen',
      'ammonite': 'Ammonit',
      'trilobite': 'Trilobit',
      'dino_nest': 'Dino-Nest',
      'mammoth': 'Mammut',
      'sabre_tooth_cat': 'Säbelzahnkatze',
      'dodo': 'Dodo',
      'cave': 'Höhle',
      'cycad': 'Palmfarn',
      'guitar': 'Gitarre',
      'violin': 'Geige',
      'trumpet': 'Trompete',
      'flute': 'Querflöte',
      'saxophone': 'Saxofon',
      'tambourine': 'Tamburin',
      'maracas': 'Maracas',
      'harp': 'Harfe',
      'accordion': 'Akkordeon',
      'banjo': 'Banjo',
      'ukulele': 'Ukulele',
      'cello': 'Cello',
      'trombone': 'Posaune',
      'tuba': 'Tuba',
      'harmonica': 'Mundharmonika',
      'triangle': 'Triangel',
      'cymbals': 'Becken',
      'bongos': 'Bongos',
      'hand_bell': 'Handglocke',
      'music_notes': 'Musiknoten',
      'microphone': 'Mikrofon',
      'headphones': 'Kopfhörer',
      'radio': 'Radio',
      'record_player': 'Plattenspieler',
      'keyboard': 'Keyboard',
      'recorder': 'Blockflöte',
      'french_horn': 'Waldhorn',
      'castanets': 'Kastagnetten',
      'metronome': 'Metronom',
      'music_stand': 'Notenständer',
      'soccer_ball': 'Fußball',
      'basketball': 'Basketball',
      'rugby_ball': 'Rugbyball',
      'tennis_racket': 'Tennisschläger',
      'baseball_glove': 'Baseballhandschuh',
      'baseball_bat': 'Baseballschläger',
      'trophy': 'Pokal',
      'medal': 'Medaille',
      'roller_skates': 'Rollschuh',
      'bowling': 'Bowling',
      'golf': 'Golf',
      'hockey_stick': 'Hockeyschläger',
      'shuttlecock': 'Federball',
      'ping_pong': 'Tischtennis',
      'volleyball': 'Volleyball',
      'frisbee': 'Frisbee',
      'jump_rope': 'Springseil',
      'hula_hoop': 'Hula-Hoop-Reifen',
      'dice': 'Würfel',
      'chess_piece': 'Schachfiguren',
      'domino': 'Dominosteine',
      'whistle': 'Pfeife',
      'stopwatch': 'Stoppuhr',
      'sneaker': 'Turnschuh',
      'cricket_bat': 'Kricketschläger',
      'bike_helmet': 'Fahrradhelm',
      'water_bottle': 'Trinkflasche',
      'soccer_goal': 'Fußballtor',
      'podium': 'Siegertreppchen',
      'basketball_hoop': 'Basketballkorb',
      't_shirt': 'T-Shirt',
      'dress': 'Kleid',
      'skirt': 'Rock',
      'shorts': 'Shorts',
      'trousers': 'Hose',
      'jacket': 'Jacke',
      'sweater': 'Pullover',
      'hoodie': 'Kapuzenpulli',
      'socks': 'Socken',
      'boots': 'Stiefel',
      'sandals': 'Sandalen',
      'ballet_shoes': 'Ballettschuhe',
      'cap': 'Kappe',
      'sun_hat': 'Sonnenhut',
      'scarf': 'Schal',
      'bow_tie': 'Fliege',
      'necktie': 'Krawatte',
      'gloves': 'Handschuhe',
      'handbag': 'Handtasche',
      'hair_bow': 'Haarschleife',
      'tiara': 'Diadem',
      'superhero_cape': 'Superheldenumhang',
      'swimsuit': 'Badeanzug',
      'apron': 'Schürze',
      'overalls': 'Latzhose',
      'cowboy_hat': 'Cowboyhut',
      'bib': 'Lätzchen',
      'flip_flops': 'Flip-Flops',
      'earmuffs': 'Ohrenschützer',
      'tutu': 'Tutu',
      'chair': 'Stuhl',
      'table': 'Tisch',
      'bed': 'Bett',
      'lamp': 'Lampe',
      'sofa': 'Sofa',
      'wall_clock': 'Uhr',
      'teapot': 'Teekanne',
      'mug': 'Becher',
      'armchair': 'Sessel',
      'bookshelf': 'Bücherregal',
      'television': 'Fernseher',
      'window': 'Fenster',
      'door': 'Tür',
      'fridge': 'Kühlschrank',
      'oven': 'Herd',
      'toaster': 'Toaster',
      'kettle': 'Wasserkocher',
      'blender': 'Mixer',
      'cooking_pot': 'Kochtopf',
      'fork_spoon': 'Gabel und Löffel',
      'rocking_chair': 'Schaukelstuhl',
      'wardrobe': 'Kleiderschrank',
      'washing_machine': 'Waschmaschine',
      'vacuum_cleaner': 'Staubsauger',
      'telephone': 'Telefon',
      'picture_frame': 'Bilderrahmen',
      'house_plant': 'Zimmerpflanze',
      'stool': 'Hocker',
      'laundry_basket': 'Wäschekorb',
      'mailbox': 'Briefkasten',
      'bathtub': 'Badewanne',
      'shower': 'Dusche',
      'toothbrush': 'Zahnbürste',
      'toothpaste': 'Zahnpasta',
      'soap': 'Seife',
      'sponge': 'Schwamm',
      'towel': 'Handtuch',
      'comb': 'Kamm',
      'hairbrush': 'Haarbürste',
      'bubbles': 'Seifenblasen',
      'shampoo': 'Shampoo',
      'mirror': 'Spiegel',
      'sink': 'Waschbecken',
      'happy_tooth': 'Fröhlicher Zahn',
      'bunk_bed': 'Etagenbett',
      'crib': 'Kinderbett',
      'pillow': 'Kissen',
      'storybook': 'Märchenbuch',
      'night_light': 'Nachtlicht',
      'alarm_clock': 'Wecker',
      'pajamas': 'Schlafanzug',
      'slippers': 'Hasenhausschuhe',
      'sleep_mask': 'Schlafmaske',
      'nightcap': 'Schlafmütze',
      'hot_water_bottle': 'Wärmflasche',
      'baby_mobile': 'Mobile',
      'bath_mat': 'Badematte',
      'milk_glass': 'Milch und Kekse',
      'sleepy_moon': 'Schläfriger Mond',
      'dream_cloud': 'Traumwolke',
      'pencil': 'Bleistift',
      'crayons': 'Wachsmalstifte',
      'backpack': 'Schulranzen',
      'book': 'Buch',
      'scissors': 'Schere',
      'ruler': 'Lineal',
      'globe': 'Globus',
      'eraser': 'Radiergummi',
      'sharpener': 'Anspitzer',
      'paint_palette': 'Farbpalette',
      'paintbrush': 'Pinsel',
      'glue_stick': 'Klebestift',
      'notebook': 'Heft',
      'calculator': 'Taschenrechner',
      'school_bus': 'Schulbus',
      'lunchbox': 'Brotdose',
      'chalkboard': 'Tafel',
      'desk': 'Schulbank',
      'abacus': 'Rechenschieber',
      'magnifying_glass': 'Lupe',
      'microscope': 'Mikroskop',
      'school_bell': 'Schulglocke',
      'pencil_case': 'Federmäppchen',
      'easel': 'Staffelei',
      'paper_clip': 'Büroklammer',
      'clipboard': 'Klemmbrett',
      'graduation_cap': 'Doktorhut',
      'beaker': 'Glaskolben',
      'marker': 'Filzstift',
      'stapler': 'Hefter',
      'beach_ball': 'Wasserball',
      'bucket_spade': 'Eimer und Schaufel',
      'beach_umbrella': 'Sonnenschirm',
      'sunscreen': 'Sonnencreme',
      'seashell': 'Muschel',
      'surfboard': 'Surfbrett',
      'lifebuoy': 'Rettungsring',
      'beach_chair': 'Liegestuhl',
      'snorkel_mask': 'Taucherbrille',
      'swim_ring': 'Entenschwimmring',
      'flippers': 'Flossen',
      'beach_hut': 'Strandhütte',
      'beach_towel': 'Strandtuch',
      'cool_box': 'Kühlbox',
      'message_bottle': 'Flaschenpost',
      'lemonade': 'Limonade',
      'ice_cream_cart': 'Eiswagen',
      'beach_bag': 'Strandtasche',
      'picnic_basket': 'Picknickkorb',
      'camera': 'Kamera',
      'seagull': 'Möwe',
      'island': 'Insel',
      'wave': 'Große Welle',
      'swimming_pool': 'Planschbecken',
      'flamingo_float': 'Flamingo-Schwimmtier',
      'sprinkler': 'Rasensprenger',
      'electric_fan': 'Ventilator',
      'pinwheel': 'Windrad',
      'hermit_crab': 'Einsiedlerkrebs',
      'paddle_boat': 'Schwanentretboot',
      'birthday_cake': 'Geburtstagskuchen',
      'gift': 'Geschenk',
      'party_hat': 'Partyhut',
      'party_horn': 'Partytröte',
      'pinata': 'Piñata',
      'bunting': 'Wimpelkette',
      'invitation': 'Einladung',
      'gift_bag': 'Geschenktüte',
      'balloon_dog': 'Luftballonhund',
      'magic_hat': 'Zauberhut',
      'paper_lantern': 'Papierlaterne',
      'fireworks': 'Feuerwerk',
      'party_mask': 'Partymaske',
      'disco_ball': 'Discokugel',
      'confetti': 'Konfettikanone',
      'cake_slice': 'Kuchenstück',
      'party_cup': 'Partybecher',
      'ribbon_bow': 'Schleife',
      'music_box': 'Spieluhr',
      'candy_jar': 'Bonbonglas',
      'cookie_jar': 'Keksdose',
      'tea_set': 'Teeservice',
      'cotton_candy': 'Zuckerwatte',
      'circus_tent': 'Zirkuszelt',
      'greeting_card': 'Grußkarte',
      'ticket': 'Eintrittskarten',
      'cake_pop': 'Cake-Pops',
      'puppet_show': 'Puppentheater',
      'bouncy_castle': 'Hüpfburg',
      'cupcake_tower': 'Cupcake-Etagere',
      'fairy': 'Fee',
      'mermaid': 'Meerjungfrau',
      'fairy_castle': 'Feenschloss',
      'glass_slipper': 'Gläserner Schuh',
      'pumpkin_carriage': 'Kürbiskutsche',
      'magic_mirror': 'Zauberspiegel',
      'frog_prince': 'Froschkönig',
      'genie_lamp': 'Wunderlampe',
      'treasure_map': 'Schatzkarte',
      'flying_carpet': 'Fliegender Teppich',
      'beanstalk': 'Bohnenranke',
      'gingerbread_house': 'Lebkuchenhaus',
      'golden_egg': 'Goldenes Ei',
      'spinning_wheel': 'Spinnrad',
      'magic_potion': 'Zaubertrank',
      'crystal_ball': 'Kristallkugel',
      'fairy_door': 'Feentür',
      'toadstool_house': 'Pilzhaus',
      'pegasus': 'Pegasus',
      'knight_helmet': 'Ritterhelm',
      'shield': 'Schild',
      'spell_book': 'Zauberbuch',
      'wishing_star': 'Wunschstern',
      'enchanted_tree': 'Zauberbaum',
      'fairy_wings': 'Feenflügel',
      'throne': 'Thron',
      'magic_key': 'Zauberschlüssel',
      'princess': 'Prinzessin',
      'rapunzel_tower': 'Hoher Turm',
      'porridge_bowls': 'Drei Schüsseln',
      'sled': 'Schlitten',
      'ice_skates': 'Schlittschuhe',
      'skis': 'Skier',
      'snowboard': 'Snowboard',
      'hot_cocoa': 'Heiße Schokolade',
      'snow_globe': 'Schneekugel',
      'snow_fort': 'Schneeburg',
      'snowballs': 'Schneebälle',
      'icicles': 'Eiszapfen',
      'snowy_tree': 'Verschneiter Baum',
      'snow_shovel': 'Schneeschaufel',
      'fireplace': 'Kamin',
      'arctic_fox': 'Polarfuchs',
      'snowy_owl': 'Schneeeule',
      'reindeer': 'Rentier',
      'husky': 'Husky-Welpe',
      'sleigh': 'Pferdeschlitten',
      'candy_cane': 'Zuckerstange',
      'snow_boots': 'Schneestiefel',
      'bobble_hat': 'Bommelmütze',
      'ski_lift': 'Skilift',
      'snowplow': 'Schneepflug',
      'snowmobile': 'Schneemobil',
      'frosty_window': 'Frostiges Fenster',
      'winter_cabin': 'Verschneite Hütte',
      'arctic_hare': 'Schneehase',
      'snow_leopard': 'Schneeleopard',
      'ice_castle': 'Eisschloss',
      'thermos': 'Thermoskanne',
      'wreath': 'Winterkranz',
      'camp_tent': 'Zelt',
      'campfire': 'Lagerfeuer',
      'lantern': 'Laterne',
      'compass': 'Kompass',
      'hiking_backpack': 'Rucksack',
      'binoculars': 'Fernglas',
      'trail_map': 'Wanderkarte',
      'flashlight': 'Taschenlampe',
      'sleeping_bag': 'Schlafsack',
      'smores': 'S\'mores',
      'kayak': 'Kajak',
      'fishing_rod': 'Angel',
      'canteen': 'Feldflasche',
      'camp_chair': 'Campingstuhl',
      'hiking_boot': 'Wanderschuh',
      'log_pile': 'Holzstapel',
      'trail_sign': 'Wegweiser',
      'camper_van': 'Wohnmobil',
      'picnic_table': 'Picknicktisch',
      'bird_nest': 'Vogelnest',
      'firefly_jar': 'Glühwürmchenglas',
      'hammock': 'Hängematte',
      'camp_kettle': 'Campingkessel',
      'rope_bridge': 'Hängebrücke',
      'waterfall': 'Wasserfall',
      'telescope': 'Teleskop',
      'walking_stick': 'Wanderstock',
      'tree_stump': 'Baumstumpf',
      'life_jacket': 'Schwimmweste',
      'raft': 'Floß',
      'shape_circle': 'Kreis',
      'shape_square': 'Quadrat',
      'shape_triangle': 'Dreieck',
      'shape_rectangle': 'Rechteck',
      'shape_oval': 'Oval',
      'shape_diamond': 'Raute',
      'shape_heart': 'Herz',
      'shape_star': 'Stern',
      'shape_hexagon': 'Sechseck',
      'shape_pentagon': 'Fünfeck',
      'shape_octagon': 'Achteck',
      'shape_crescent': 'Halbmond',
      'shape_plus': 'Plus',
      'shape_arrow': 'Pfeil',
      'shape_semicircle': 'Halbkreis',
      'shape_trapezoid': 'Trapez',
      'checkerboard': 'Schachbrett',
      'polka_dots': 'Punkte',
      'zigzag': 'Zickzack',
      'mandala_flower': 'Blumenmuster',
      'mandala_star': 'Sternmuster',
      'bullseye': 'Zielscheibe',
      'quilt': 'Patchworkdecke',
      'stained_glass': 'Buntglasfenster',
      'honeycomb': 'Honigwabe',
      'wave_pattern': 'Wellenlinien',
      'kaleidoscope': 'Kaleidoskop',
      'tangram_cat': 'Formenkatze',
      'shape_robot': 'Formenroboter',
      'shape_house': 'Formenhaus',
      'one_eyed_monster': 'Einäugiges Monster',
      'furry_monster': 'Pelziges Monster',
      'horned_monster': 'Monster mit Hörnern',
      'blob_monster': 'Glibbermonster',
      'tall_monster': 'Großes Monster',
      'tentacle_monster': 'Wackelmonster',
      'spotty_monster': 'Getupftes Monster',
      'three_eyed_monster': 'Dreiäugiges Monster',
      'winged_monster': 'Fliegendes Monster',
      'fluffy_monster': 'Flauschiges Monster',
      'square_monster': 'Eckiges Monster',
      'ghost_friend': 'Freundliches Gespenst',
      'slime_monster': 'Schleimmonster',
      'toothy_monster': 'Zahnmonster',
      'sock_monster': 'Sockenpuppe',
      'robot_classic': 'Roboter',
      'robot_round': 'Runder Roboter',
      'robot_tall': 'Großer Roboter',
      'robot_wheels': 'Roboter auf Rädern',
      'robot_dog': 'Roboterhund',
      'robot_cat': 'Roboterkatze',
      'robot_arm': 'Roboterarm',
      'robot_tracks': 'Baggerroboter',
      'robot_propeller': 'Fliegender Roboter',
      'robot_bug': 'Robotermarienkäfer',
      'robot_baby': 'Roboterbaby',
      'robot_chef': 'Koch-Roboter',
      'robot_rocket': 'Raketenroboter',
      'robot_music': 'Musikroboter',
      'robot_fish': 'Roboterfisch',
      'rocket_ship': 'Rakete',
      'space_shuttle': 'Raumfähre',
      'space_station': 'Raumstation',
      'moon_rover': 'Mondauto',
      'lunar_lander': 'Mondlandefähre',
      'saturn': 'Saturn',
      'jupiter': 'Jupiter',
      'mars': 'Mars',
      'neptune': 'Neptun',
      'shooting_star': 'Sternschnuppe',
      'constellation': 'Sternbild',
      'space_helmet': 'Raumhelm',
      'rocket_launch': 'Raketenstart',
      'space_dog': 'Weltraumhund',
      'asteroid': 'Weltraumfelsen',
      'galaxy': 'Galaxie',
      'solar_system': 'Sonnensystem',
      'moon_base': 'Mondstation',
      'space_probe': 'Raumsonde',
      'jetpack': 'Raketenrucksack',
      'space_capsule': 'Raumkapsel',
      'meteor_shower': 'Sternschnuppenregen',
      'space_suit': 'Raumanzug',
      'radio_telescope': 'Radioschüssel',
      'crescent_moon': 'Schläfriger Mond',
      'space_cat': 'Weltraumkatze',
      'mission_patch': 'Weltraumabzeichen',
      'porthole': 'Raumschifffenster',
      'alien_planet': 'Fremder Planet',
      'moon_flag': 'Flagge auf dem Mond',
      'lion_cub': 'Löwenbaby',
      'tiger_cub': 'Tigerbaby',
      'bear_cub': 'Bärenjunges',
      'fox_cub': 'Fuchsbaby',
      'baby_panda': 'Pandababy',
      'baby_koala': 'Koalababy',
      'baby_elephant': 'Elefantenbaby',
      'baby_giraffe': 'Giraffenbaby',
      'baby_zebra': 'Zebrababy',
      'baby_hippo': 'Nilpferdbaby',
      'baby_rhino': 'Nashornbaby',
      'baby_monkey': 'Affenbaby',
      'baby_sloth': 'Faultierbaby',
      'joey': 'Kängurubaby',
      'fawn': 'Rehkitz',
      'foal': 'Fohlen',
      'bunny': 'Häschen',
      'duckling': 'Entenküken',
      'gosling': 'Gänseküken',
      'owlet': 'Eulenküken',
      'baby_penguin': 'Pinguinküken',
      'seal_pup': 'Robbenbaby',
      'baby_whale': 'Walbaby',
      'baby_dolphin': 'Delfinbaby',
      'baby_turtle': 'Schildkrötenbaby',
      'baby_otter': 'Otterbaby',
      'baby_hedgehog': 'Igelbaby',
      'baby_llama': 'Lamababy',
      'baby_goat': 'Zicklein',
      'wolf_pup': 'Wolfswelpe',
      'firefighter_helmet': 'Feuerwehrhelm',
      'fire_hydrant': 'Hydrant',
      'fire_extinguisher': 'Feuerlöscher',
      'police_hat': 'Polizeimütze',
      'police_badge': 'Polizeiabzeichen',
      'police_motorbike': 'Polizeimotorrad',
      'doctor_bag': 'Arzttasche',
      'stethoscope': 'Stethoskop',
      'first_aid_kit': 'Verbandskasten',
      'bandage': 'Pflaster',
      'wheelchair': 'Rollstuhl',
      'chef_hat': 'Kochmütze',
      'mail_bag': 'Posttasche',
      'envelope': 'Brief',
      'post_box': 'Briefkasten',
      'mail_van': 'Postauto',
      'pilot_cap': 'Pilotenmütze',
      'lifeguard_tower': 'Rettungsschwimmerturm',
      'rescue_boat': 'Rettungsboot',
      'rescue_helicopter': 'Rettungshubschrauber',
      'traffic_light': 'Ampel',
      'lollipop_sign': 'Schülerlotsenkelle',
      'recycling_bin': 'Recyclingtonne',
      'street_sweeper': 'Kehrmaschine',
      'barber_pole': 'Friseurstange',
      'pet_carrier': 'Transportbox',
      'dentist_chair': 'Zahnarztstuhl',
      'postal_stamp': 'Briefmarke',
      'walkie_talkie': 'Funkgerät',
      'book_cart': 'Bücherwagen',
      'crane': 'Kran',
      'bulldozer': 'Planierraupe',
      'dump_truck': 'Kipplaster',
      'road_roller': 'Straßenwalze',
      'forklift': 'Gabelstapler',
      'cherry_picker': 'Hebebühne',
      'wrecking_ball': 'Abrissbirne',
      'hard_hat': 'Bauhelm',
      'traffic_cone': 'Leitkegel',
      'toolbox': 'Werkzeugkasten',
      'hammer': 'Hammer',
      'saw': 'Säge',
      'screwdriver': 'Schraubenzieher',
      'wrench': 'Schraubenschlüssel',
      'pliers': 'Zange',
      'drill': 'Bohrmaschine',
      'paint_roller': 'Farbroller',
      'paint_tin': 'Farbeimer',
      'ladder': 'Leiter',
      'bricks': 'Ziegelsteine',
      'brick_wall': 'Ziegelmauer',
      'tape_measure': 'Maßband',
      'spirit_level': 'Wasserwaage',
      'nuts_bolts': 'Schrauben und Muttern',
      'safety_vest': 'Warnweste',
      'work_boots': 'Arbeitsstiefel',
      'roadwork_sign': 'Baustellenschild',
      'barrier': 'Absperrung',
      'scaffold': 'Gerüst',
      'jackhammer': 'Presslufthammer',
      'badger': 'Dachs',
      'chipmunk': 'Streifenhörnchen',
      'mole': 'Maulwurf',
      'porcupine': 'Stachelschwein',
      'bat': 'Fledermaus',
      'dormouse': 'Haselmaus',
      'lynx': 'Luchs',
      'brown_hare': 'Feldhase',
      'robin': 'Rotkehlchen',
      'blue_jay': 'Blauhäher',
      'pine_marten': 'Baummarder',
      'stag_beetle': 'Hirschkäfer',
      'wild_boar': 'Wildschwein',
      'opossum': 'Opossum',
      'tree_hole': 'Eule im Baum',
      'pinecone': 'Tannenzapfen',
      'maple_leaf': 'Ahornblatt',
      'oak_tree': 'Eiche',
      'birch_tree': 'Birke',
      'fern': 'Farn',
      'berry_bush': 'Beerenstrauch',
      'toadstools': 'Fliegenpilze',
      'hollow_log': 'Hohler Baumstamm',
      'spider_web': 'Spinnennetz',
      'hazelnuts': 'Haselnüsse',
      'leaf_pile': 'Laubhaufen',
      'forest_stream': 'Waldbach',
      'woodland_cottage': 'Waldhäuschen',
      'rabbit_burrow': 'Kaninchenbau',
      'autumn_tree': 'Herbstbaum',
      'chameleon': 'Chamäleon',
      'tree_frog': 'Laubfrosch',
      'orangutan': 'Orang-Utan',
      'lemur': 'Lemur',
      'tapir': 'Tapir',
      'macaw': 'Ara',
      'okapi': 'Okapi',
      'anteater': 'Ameisenbär',
      'armadillo': 'Gürteltier',
      'iguana': 'Leguan',
      'capybara': 'Wasserschwein',
      'gecko': 'Gecko',
      'jaguar': 'Jaguar',
      'red_panda': 'Roter Panda',
      'hornbill': 'Nashornvogel',
      'cockatoo': 'Kakadu',
      'tamarin': 'Tamarin',
      'kinkajou': 'Wickelbär',
      'pangolin': 'Schuppentier',
      'jungle_butterfly': 'Blauer Schmetterling',
      'leafcutter_ants': 'Blattschneiderameisen',
      'hibiscus': 'Hibiskus',
      'orchid': 'Orchidee',
      'monstera_leaf': 'Riesenblatt',
      'jungle_vines': 'Dschungellianen',
      'bromeliad': 'Bromelie',
      'cacao_pod': 'Kakaofrucht',
      'giant_waterlily': 'Riesenseerose',
      'explorer_hat': 'Forscherhut',
      'jungle_river': 'Dschungelfluss',
      'seesaw': 'Wippe',
      'sandbox': 'Sandkasten',
      'monkey_bars': 'Hangelleiter',
      'merry_go_round': 'Karussell',
      'spring_rider': 'Federwippe',
      'climbing_frame': 'Klettergerüst',
      'tire_swing': 'Reifenschaukel',
      'spiral_slide': 'Wendelrutsche',
      'park_bench': 'Parkbank',
      'duck_pond': 'Ententeich',
      'park_gate': 'Parktor',
      'lamp_post': 'Laterne',
      'bubble_wand': 'Seifenblasen',
      'tricycle': 'Dreirad',
      'wagon': 'Bollerwagen',
      'stroller': 'Kinderwagen',
      'dog_walk': 'Gassi gehen',
      'trampoline': 'Trampolin',
      'playhouse': 'Spielhaus',
      'zip_line': 'Seilbahn',
      'drinking_fountain': 'Trinkbrunnen',
      'picnic_blanket': 'Picknickdecke',
      'hopscotch': 'Himmel und Hölle',
      'toy_sailboat': 'Spielzeugsegelboot',
      'birdbath': 'Vogeltränke',
      'flower_bed': 'Blumenbeet',
      'basket_swing': 'Nestschaukel',
      'rope_net': 'Kletternetz',
      'balance_beam': 'Balancierbalken',
      'play_tunnel': 'Spieltunnel',
      'rolling_pin': 'Nudelholz',
      'whisk': 'Schneebesen',
      'mixing_bowl': 'Rührschüssel',
      'frying_pan': 'Bratpfanne',
      'spatula': 'Pfannenwender',
      'oven_mitt': 'Ofenhandschuh',
      'cutting_board': 'Schneidebrett',
      'measuring_cup': 'Messbecher',
      'egg_timer': 'Sanduhr',
      'salt_pepper': 'Salz und Pfeffer',
      'cheese_grater': 'Käsereibe',
      'ladle': 'Schöpfkelle',
      'colander': 'Sieb',
      'bread_loaf': 'Brotlaib',
      'baguette': 'Baguette',
      'bagel': 'Bagel',
      'cinnamon_roll': 'Zimtschnecke',
      'cake_stand': 'Tortenständer',
      'layer_cake': 'Schichttorte',
      'cookie_cutters': 'Ausstechformen',
      'piping_bag': 'Spritzbeutel',
      'egg_carton': 'Eierkarton',
      'milk_carton': 'Milchtüte',
      'flour_sack': 'Mehltüte',
      'butter_dish': 'Butterdose',
      'jam_jar': 'Marmeladenglas',
      'sugar_bowl': 'Zuckerdose',
      'stand_mixer': 'Küchenmaschine',
      'kitchen_scale': 'Küchenwaage',
      'baking_tray': 'Backblech',
      'clown': 'Fröhlicher Clown',
      'juggler': 'Jongleur',
      'acrobat': 'Akrobat',
      'unicycle': 'Einrad',
      'trapeze': 'Trapez',
      'tightrope': 'Hochseil',
      'stilts': 'Stelzenläufer',
      'clown_car': 'Clownauto',
      'clown_shoes': 'Clownschuhe',
      'ringmaster_hat': 'Zylinder',
      'circus_cannon': 'Zirkuskanone',
      'strongman_weights': 'Große Gewichte',
      'juggling_balls': 'Jonglierbälle',
      'juggling_pins': 'Jonglierkeulen',
      'spinning_plates': 'Drehende Teller',
      'balance_ball': 'Sternenball',
      'ring_toss': 'Ringwerfen',
      'hook_a_duck': 'Entenangeln',
      'high_striker': 'Hau den Lukas',
      'helter_skelter': 'Rutschturm',
      'bumper_car': 'Autoscooter',
      'teacup_ride': 'Teetassenkarussell',
      'candy_apple': 'Liebesapfel',
      'ticket_booth': 'Kartenhäuschen',
      'circus_train': 'Zirkuszug',
      'spotlight': 'Scheinwerfer',
      'bass_drum': 'Große Trommel',
      'prize_teddy': 'Gewinnteddy',
      'fun_house': 'Spaßhaus',
      'swing_boat': 'Schiffschaukel',
      'happy_face': 'Fröhlich',
      'sad_face': 'Traurig',
      'grumpy_face': 'Grummelig',
      'surprised_face': 'Überrascht',
      'sleepy_face': 'Müde',
      'silly_face': 'Albern',
      'laughing_face': 'Lachend',
      'loving_face': 'Verliebt',
      'shy_face': 'Schüchtern',
      'proud_face': 'Stolz',
      'worried_face': 'Besorgt',
      'excited_face': 'Aufgeregt',
      'cool_face': 'Cool',
      'winking_face': 'Zwinkernd',
      'thinking_face': 'Nachdenklich',
      'scared_face': 'Ängstlich',
      'crying_face': 'Weinend',
      'yawning_face': 'Gähnend',
      'confused_face': 'Verwirrt',
      'poorly_face': 'Krank',
      'hungry_face': 'Hungrig',
      'bored_face': 'Gelangweilt',
      'giggly_face': 'Kichernd',
      'calm_face': 'Ruhig',
      'brave_face': 'Mutig',
      'kissy_face': 'Küsschen',
      'dizzy_face': 'Schwindelig',
      'thankful_face': 'Dankbar',
      'cheeky_face': 'Frech',
      'party_face': 'Partygesicht',
      'pirate_hat': 'Piratenhut',
      'ship_wheel': 'Steuerrad',
      'spyglass': 'Fernrohr',
      'gold_coins': 'Goldmünzen',
      'pirate_cannon': 'Piratenkanone',
      'pirate_flag': 'Piratenflagge',
      'rowboat': 'Ruderboot',
      'treasure_island': 'Schatzinsel',
      'pirate_captain': 'Piratenkapitän',
      'pirate_girl': 'Piratenmädchen',
      'pirate_boots': 'Piratenstiefel',
      'water_barrel': 'Fass',
      'cannonballs': 'Kanonenkugeln',
      'crows_nest': 'Ausguck',
      'pearl_necklace': 'Perlenkette',
      'jewels': 'Edelsteine',
      'sea_serpent': 'Freundliche Seeschlange',
      'x_marks_spot': 'X markiert die Stelle',
      'pirate_cat': 'Piratenkatze',
      'ship_bell': 'Schiffsglocke',
      'ship_in_bottle': 'Buddelschiff',
      'bandana': 'Kopftuch',
      'treasure_bag': 'Schatzsack',
      'shipwreck': 'Gesunkenes Schiff',
      'pier': 'Hafen',
      'pirate_cove': 'Piratenbucht',
      'gold_cup': 'Goldener Pokal',
      'mop_bucket': 'Mopp und Eimer',
      'treasure_key': 'Schatzschlüssel',
      'ship_lantern': 'Schiffslaterne',
      'yarn_ball': 'Wollknäuel',
      'knitting': 'Stricken',
      'sewing_machine': 'Nähmaschine',
      'buttons': 'Knöpfe',
      'thread_spool': 'Garnrolle',
      'paint_tube': 'Farbtube',
      'paint_pots': 'Farbtöpfe',
      'clay_pot': 'Tontopf',
      'origami_crane': 'Papiervogel',
      'paper_chain': 'Papierkette',
      'bead_necklace': 'Perlenkette aus Holz',
      'glitter_jar': 'Glitzerglas',
      'stencil': 'Schablone',
      'sticker_sheet': 'Stickerbogen',
      'pom_poms': 'Pompons',
      'felt_pens': 'Filzstifte',
      'pottery_wheel': 'Töpferscheibe',
      'paper_bag_puppet': 'Papiertütenpuppe',
      'handprint': 'Handabdruck',
      'rainbow_painting': 'Regenbogenbild',
      'sketchbook': 'Skizzenbuch',
      'craft_box': 'Bastelkiste',
      'paper_crown': 'Papierkrone',
      'tissue_flower': 'Seidenpapierblume',
      'pencil_pot': 'Stiftebecher',
      'chalk_sticks': 'Kreide',
      'playdough': 'Knete',
      'weaving': 'Weben',
      'paper_snowflake': 'Papierschneeflocke',
      'tape_roll': 'Klebeband',
      'shopping_cart': 'Einkaufswagen',
      'shopping_basket': 'Einkaufskorb',
      'cash_register': 'Kasse',
      'market_stall': 'Marktstand',
      'fruit_crate': 'Obstkiste',
      'price_tag': 'Preisschild',
      'shopping_bag': 'Einkaufstasche',
      'piggy_bank': 'Sparschwein',
      'coin_purse': 'Geldbörse',
      'toy_shop': 'Spielzeugladen',
      'flower_shop': 'Blumenladen',
      'vending_machine': 'Snackautomat',
      'gumball_machine': 'Kaugummiautomat',
      'cereal_box': 'Müslipackung',
      'juice_bottle': 'Saftflasche',
      'cheese_wheel': 'Käse',
      'tin_cans': 'Konservendosen',
      'freezer_chest': 'Eistruhe',
      'balloon_stall': 'Ballonverkäufer',
      'sweet_shop': 'Süßwarenladen',
      'delivery_bike': 'Lieferfahrrad',
      'parcel': 'Paket',
      'veg_box': 'Gemüsekiste',
      'clothes_rail': 'Kleiderständer',
      'hat_stand': 'Hutständer',
      'shop_bell': 'Ladenglocke',
      'bread_basket': 'Brotkorb',
      'pizza_box': 'Pizzakarton',
      'popcorn_machine': 'Popcornmaschine',
      'shoe_box': 'Schuhkarton',
      'tadpole': 'Kaulquappe',
      'newt': 'Molch',
      'toad': 'Kröte',
      'heron': 'Reiher',
      'kingfisher': 'Eisvogel',
      'moorhen': 'Teichhuhn',
      'koi': 'Koi-Karpfen',
      'goldfish': 'Goldfisch',
      'frogspawn': 'Froschlaich',
      'river_otter': 'Otter',
      'water_vole': 'Schermaus',
      'crayfish': 'Flusskrebs',
      'trout': 'Forelle',
      'salmon': 'Springender Lachs',
      'pond_snail': 'Teichschnecke',
      'damselfly': 'Kleinlibelle',
      'pond_skater': 'Wasserläufer',
      'bulrushes': 'Rohrkolben',
      'water_lily': 'Seerose',
      'duck_family': 'Entenfamilie',
      'stepping_stones': 'Trittsteine',
      'wooden_bridge': 'Holzbrücke',
      'pond_net': 'Kescher',
      'water_wheel': 'Wasserrad',
      'river_rocks': 'Flusssteine',
      'paper_boat': 'Papierboot',
      'rain_ripples': 'Regen auf dem Teich',
      'willow_tree': 'Trauerweide',
      'beaver_dam': 'Biberdamm',
      'river_bear': 'Bär am Fluss',
      'suitcase': 'Koffer',
      'passport': 'Reisepass',
      'postcard': 'Postkarte',
      'world_map': 'Weltkarte',
      'travel_pillow': 'Reisekissen',
      'luggage_tag': 'Kofferanhänger',
      'control_tower': 'Kontrollturm',
      'cruise_ship': 'Kreuzfahrtschiff',
      'hotel': 'Hotel',
      'luggage_trolley': 'Gepäckwagen',
      'jumbo_jet': 'Jumbojet',
      'seaplane': 'Wasserflugzeug',
      'map_pin': 'Kartennadel',
      'roof_box_car': 'Urlaubsauto',
      'caravan': 'Wohnwagen',
      'double_decker_bus': 'Doppeldeckerbus',
      'tuk_tuk': 'Autorikscha',
      'gondola': 'Gondel',
      'eiffel_tower': 'Eiffelturm',
      'taj_mahal': 'Taj Mahal',
      'leaning_tower': 'Schiefer Turm',
      'pagoda': 'Pagode',
      'great_wall': 'Chinesische Mauer',
      'opera_house': 'Opernhaus',
      'colosseum': 'Kolosseum',
      'night_train': 'Nachtzug',
      'travel_journal': 'Reisetagebuch',
      'mountain_train': 'Bergbahn',
      'ferry': 'Fähre',
      'balloon_festival': 'Ballonfestival',
      'letter_a': 'A wie Apple (Apfel)',
      'letter_b': 'B wie Butterfly (Schmetterling)',
      'letter_c': 'C wie Cat (Katze)',
      'letter_d': 'D wie Dog (Hund)',
      'letter_e': 'E wie Elephant (Elefant)',
      'letter_f': 'F wie Frog (Frosch)',
      'letter_g': 'G wie Giraffe',
      'letter_h': 'H wie House (Haus)',
      'letter_i': 'I wie Ice Cream (Eis)',
      'letter_j': 'J wie Jellyfish (Qualle)',
      'letter_k': 'K wie Kite (Drachen)',
      'letter_l': 'L wie Lion (Löwe)',
      'letter_m': 'M wie Moon (Mond)',
      'letter_n': 'N wie Narwhal (Narwal)',
      'letter_o': 'O wie Owl (Eule)',
      'letter_p': 'P wie Penguin (Pinguin)',
      'letter_q': 'Q wie Quilt (Steppdecke)',
      'letter_r': 'R wie Rabbit (Hase)',
      'letter_s': 'S wie Sun (Sonne)',
      'letter_t': 'T wie Tiger',
      'letter_u': 'U wie Unicorn (Einhorn)',
      'letter_v': 'V wie Violin (Geige)',
      'letter_w': 'W wie Whale (Wal)',
      'letter_x': 'X wie Xylophone (Xylofon)',
      'letter_y': 'Y wie Yarn (Wolle)',
      'letter_z': 'Z wie Zebra',
      'alphabet_train': 'ABC-Zug',
      'letter_magnets': 'Buchstabenmagnete',
      'abc_book': 'ABC-Buch',
      'letter_blocks': 'Buchstabenwürfel',
      'number_0': 'Null (0)',
      'number_1': 'Eins (1)',
      'number_2': 'Zwei (2)',
      'number_3': 'Drei (3)',
      'number_4': 'Vier (4)',
      'number_5': 'Fünf (5)',
      'number_6': 'Sechs (6)',
      'number_7': 'Sieben (7)',
      'number_8': 'Acht (8)',
      'number_9': 'Neun (9)',
      'number_10': 'Zehn (10)',
      'number_11': 'Elf (11)',
      'number_12': 'Zwölf (12)',
      'number_13': 'Dreizehn (13)',
      'number_14': 'Vierzehn (14)',
      'number_15': 'Fünfzehn (15)',
      'number_16': 'Sechzehn (16)',
      'number_17': 'Siebzehn (17)',
      'number_18': 'Achtzehn (18)',
      'number_19': 'Neunzehn (19)',
      'number_20': 'Zwanzig (20)',
      'number_train': 'Zahlenzug',
      'ten_frame': 'Zehnerfeld',
      'number_cake': 'Zahlentorte',
      'counting_bears': 'Zählbären',
      'number_rocket': 'Countdown-Rakete',
      'number_line': 'Zahlenstrahl',
      'tally_marks': 'Strichliste',
      'number_house': 'Zahlenhaus',
      'number_balloons': 'Zahlenballons',
      'test_tubes': 'Reagenzgläser',
      'horseshoe_magnet': 'Magnet',
      'lab_coat': 'Laborkittel',
      'safety_goggles': 'Schutzbrille',
      'baking_soda_volcano': 'Sprudelvulkan',
      'prism_rainbow': 'Regenbogenprisma',
      'atom_model': 'Atommodell',
      'bean_jar': 'Wachsende Bohne',
      'light_bulb': 'Glühbirne',
      'battery': 'Batterie',
      'crystal_geode': 'Kristallstein',
      'rock_collection': 'Steinsammlung',
      'bug_hotel': 'Insektenhotel',
      'funnel': 'Trichter',
      'petri_dish': 'Petrischale',
      'weather_station': 'Wetterstation',
      'solar_panel': 'Solarzelle',
      'wind_turbine': 'Windrad',
      'balance_scales': 'Balkenwaage',
      'bubbling_flask': 'Blubbernder Kolben',
      'gears': 'Zahnräder',
      'pulley': 'Flaschenzug',
      'bottle_rocket': 'Flaschenrakete',
      'water_cycle': 'Wasserkreislauf',
      'sundial': 'Sonnenuhr',
      'young_scientist': 'Forscherkind',
      'circuit': 'Einfacher Stromkreis',
      'slime_jar': 'Schleimglas',
      'pipette': 'Pipette',
      'chemistry_set': 'Forscherkasten',
      'steam_engine': 'Dampflok',
      'bullet_train': 'Schnellzug',
      'freight_train': 'Güterzug',
      'train_carriage': 'Personenwagen',
      'station_platform': 'Bahnsteig',
      'railway_signal': 'Eisenbahnsignal',
      'level_crossing': 'Bahnübergang',
      'station_clock': 'Bahnhofsuhr',
      'conductor_cap': 'Lokführermütze',
      'railway_bridge': 'Eisenbahnbrücke',
      'train_tunnel': 'Tunnel',
      'monorail': 'Einschienenbahn',
      'funicular': 'Bergbahn',
      'sleeper_train': 'Schlafwagen',
      'dining_car': 'Speisewagen',
      'guards_van': 'Zugbegleiterwagen',
      'water_tower': 'Wasserturm',
      'ticket_office': 'Fahrkartenschalter',
      'model_railway': 'Spielzeugeisenbahn',
      'diesel_train': 'Diesellok',
      'train_whistle': 'Zugpfeife',
      'luggage_cart': 'Gepäckwagen',
      'snow_train': 'Schneepflugzug',
      'handcar': 'Draisine',
      'departure_board': 'Abfahrtstafel',
      'roundhouse': 'Lokschuppen',
      'mail_train': 'Postzug',
      'train_ticket': 'Fahrkarte',
      'train_driver': 'Lokführer',
      'toy_train_engine': 'Fröhlicher Zug',
      'phoenix': 'Phönix',
      'griffin': 'Greif',
      'gnome_friend': 'Zwergenfreund',
      'friendly_yeti': 'Freundlicher Yeti',
      'forest_elf': 'Waldelf',
      'pixie': 'Kobold',
      'baby_dragon': 'Babydrache',
      'unicorn_foal': 'Einhornbaby',
      'jackalope': 'Hasenhirsch',
      'cloud_whale': 'Himmelswal',
      'rainbow_snail': 'Regenbogenschnecke',
      'moon_cat': 'Mondkatze',
      'winged_kitten': 'Geflügeltes Kätzchen',
      'tooth_fairy': 'Zahnfee',
      'merpup': 'Meer-Welpe',
      'dragon_egg': 'Drachenei',
      'sea_pony': 'Meerespony',
      'flying_pig': 'Fliegendes Schwein',
      'mushroom_sprite': 'Pilzgeist',
      'lake_monster': 'Freundliches Seeungeheuer',
      'friendly_giant': 'Freundlicher Riese',
      'wizard_owl': 'Zauberer-Eule',
      'centaur': 'Zentaur',
      'cloud_sheep': 'Wolkenschaf',
      'baby_kraken': 'Baby-Krake',
      'star_bunny': 'Sternenhase',
      'fairy_ring': 'Feenkreis',
      'sleeping_dragon': 'Schläfriger Drache',
      'gnome_home': 'Zwergenhaus',
      'dragon_rider': 'Drachenflug',
      'tugboat': 'Schlepper',
      'fishing_boat': 'Fischerboot',
      'houseboat': 'Hausboot',
      'paddle_steamer': 'Raddampfer',
      'catamaran': 'Katamaran',
      'hovercraft': 'Luftkissenboot',
      'speedboat': 'Schnellboot',
      'junk_boat': 'Dschunke',
      'narrowboat': 'Kanalboot',
      'icebreaker': 'Eisbrecher',
      'container_ship': 'Containerschiff',
      'dinghy': 'Kleines Schlauchboot',
      'yacht': 'Jacht',
      'jet_ski': 'Jetski',
      'fireboat': 'Löschboot',
      'tall_ship': 'Großsegler',
      'barge': 'Flusskahn',
      'coracle': 'Rundboot',
      'dragon_boat': 'Drachenboot',
      'dhow': 'Dau',
      'outrigger_canoe': 'Auslegerkanu',
      'glass_bottom_boat': 'Glasbodenboot',
      'swan_pedalo': 'Schwanen-Tretboot',
      'bumper_boat': 'Autoscooter-Boot',
      'lifeboat': 'Rettungsboot',
      'research_ship': 'Forschungsschiff',
      'marina': 'Jachthafen',
      'sailor_kid': 'Kleiner Matrose',
      'canal_lock': 'Kanalschleuse',
      'bath_toy_boat': 'Badeboot',
      'tablet': 'Tablet',
      'laptop': 'Laptop',
      'smartphone': 'Handy',
      'game_controller': 'Controller',
      'smart_watch': 'Smartwatch',
      'drone': 'Drohne',
      'printer': 'Drucker',
      'smart_speaker': 'Intelligenter Lautsprecher',
      'desktop_computer': 'Computer',
      'computer_mouse': 'Computermaus',
      'usb_stick': 'USB-Stick',
      'phone_charger': 'Ladegerät',
      'earbuds': 'Ohrhörer',
      'vr_headset': 'VR-Brille',
      'video_camera': 'Videokamera',
      'robot_vacuum': 'Saugroboter',
      'e_reader': 'E-Reader',
      'webcam': 'Webcam',
      'game_console': 'Spielkonsole',
      'handheld_game': 'Taschenspiel',
      'tv_remote': 'Fernbedienung',
      'joystick': 'Joystick',
      'satellite_dish': 'Satellitenschüssel',
      'power_bank': 'Powerbank',
      'coding_bot': 'Programmierroboter',
      'printer_3d': '3D-Drucker',
      'projector': 'Beamer',
      'arcade_machine': 'Spielautomat',
      'wifi_router': 'WLAN-Router',
      'stylus_pen': 'Zeichentablett',
      'farmer': 'Bauer',
      'farmhouse': 'Bauernhaus',
      'milk_churn': 'Milchkanne',
      'apple_orchard': 'Apfelgarten',
      'pumpkin_patch': 'Kürbisfeld',
      'corn_field': 'Maisfeld',
      'vegetable_patch': 'Gemüsebeet',
      'green_watering_can': 'Grüne Gießkanne',
      'egg_basket': 'Eierkorb',
      'beehive_box': 'Bienenstöcke',
      'farm_gate': 'Hoftor',
      'sheepdog': 'Hütehund',
      'combine_harvester': 'Mähdrescher',
      'grain_silo': 'Getreidesilo',
      'baby_calf': 'Kleines Kalb',
      'horse_stable': 'Pferdestall',
      'farm_stall': 'Hofladen',
      'berry_picking': 'Beerenpflücken',
      'wheat_sheaf': 'Weizengarbe',
      'seed_packets': 'Samentütchen',
      'cabbage': 'Kohlkopf',
      'enormous_turnip': 'Die riesige Rübe',
      'sheep_shearing': 'Kuscheliger Pulli',
      'muddy_piglets': 'Matschige Ferkel',
      'hay_ride': 'Heuwagenfahrt',
      'rooster_vane': 'Hahn-Wetterfahne',
      'cornucopia': 'Erntekorb',
      'corn_maze': 'Maislabyrinth',
      'rooster_crow': 'Hahn am Morgen',
      'barn_owl': 'Schleiereule',
      'hero_girl': 'Superheldin',
      'hero_boy': 'Superheld',
      'flying_hero': 'Fliegender Held',
      'hero_dog': 'Superhund',
      'hero_cat': 'Superkatze',
      'hero_mask': 'Heldenmaske',
      'hero_boots': 'Heldenstiefel',
      'hero_belt': 'Heldengürtel',
      'hero_badge': 'Heldenabzeichen',
      'hero_shield': 'Heldenwappen',
      'hero_car': 'Heldenauto',
      'hero_jet': 'Heldenjet',
      'hero_hq': 'Heldenzentrale',
      'kitten_rescue': 'Kätzchen-Rettung',
      'hero_team': 'Heldenteam',
      'hero_signal': 'Heldensignal',
      'hero_bike': 'Heldenfahrrad',
      'hero_hamster': 'Superhamster',
      'robot_sidekick': 'Roboter-Helfer',
      'power_gloves': 'Heldenhandschuhe',
      'hero_watch': 'Heldenuhr',
      'hero_glider': 'Heldengleiter',
      'speedy_hero': 'Blitzschneller Held',
      'strong_hero': 'Starker Held',
      'hero_training': 'Heldentraining',
      'hero_trophy': 'Heldenpokal',
      'hero_grandma': 'Super-Oma',
      'hero_baby': 'Superbaby',
      'hero_teddy': 'Super-Teddy',
      'hero_comic': 'Heldencomic',
      'washing_hands': 'Hände waschen',
      'brushing_teeth': 'Zähne putzen',
      'healthy_plate': 'Gesunder Teller',
      'fruit_bowl': 'Obstschale',
      'glass_of_water': 'Glas Wasser',
      'morning_stretch': 'Morgendehnen',
      'tree_pose': 'Baum-Pose',
      'jogging': 'Laufen gehen',
      'bike_ride': 'Fahrradtour',
      'swimming': 'Schwimmen',
      'skipping': 'Seilspringen',
      'sleeping_well': 'Gut schlafen',
      'sun_safety': 'Sonnenschutz',
      'tissue_sneeze': 'Ins Taschentuch niesen',
      'veggie_basket': 'Gemüsekorb',
      'salad_bowl': 'Salatschüssel',
      'smoothie': 'Obst-Smoothie',
      'lunch_box': 'Gesundes Pausenbrot',
      'doctor_checkup': 'Beim Kinderarzt',
      'happy_heart': 'Fröhliches Herz',
      'strong_muscles': 'Starke Muskeln',
      'drinking_milk': 'Glas Milch',
      'nature_walk': 'Naturspaziergang',
      'breakfast_table': 'Frühstückszeit',
      'jumping_jacks': 'Hampelmann',
      'calm_breathing': 'Ruhig atmen',
      'clean_teeth_smile': 'Strahlendes Lächeln',
      'hair_brushing': 'Haare bürsten',
      'water_bottle_kid': 'Trink dein Wasser',
      'tidy_up': 'Aufräumzeit',
      'meerkat': 'Erdmännchen',
      'warthog': 'Warzenschwein',
      'gazelle': 'Gazelle',
      'wildebeest': 'Gnu',
      'fennec_fox': 'Wüstenfuchs',
      'desert_tortoise': 'Wüstenschildkröte',
      'oasis': 'Oase',
      'sand_dunes': 'Sanddünen',
      'baobab_tree': 'Affenbrotbaum',
      'acacia_tree': 'Akazie',
      'termite_mound': 'Termitenhügel',
      'jackrabbit': 'Eselhase',
      'roadrunner': 'Rennkuckuck',
      'aardvark': 'Erdferkel',
      'safari_jeep': 'Safari-Jeep',
      'safari_hat': 'Safarihut',
      'watering_hole': 'Wasserloch',
      'savanna_sunset': 'Sonnenuntergang in der Savanne',
      'prickly_pear': 'Feigenkaktus',
      'tumbleweed': 'Steppenläufer',
      'desert_flower': 'Wüstenblüte',
      'balloon_safari': 'Ballonsafari',
      'camel_caravan': 'Kamelkarawane',
      'dung_beetle': 'Rollender Käfer',
      'weaver_nest': 'Webervogelnest',
      'leopard': 'Leopard',
      'secretary_bird': 'Sekretär',
      'mongoose': 'Mungo',
      'buffalo': 'Büffel',
      'desert_camp': 'Wüstenlager',
      'happy_avocado': 'Fröhliche Avocado',
      'sushi_roll': 'Sushi-Freunde',
      'dumplings': 'Teigtaschen-Freunde',
      'rice_ball': 'Reisbällchen',
      'pineapple_pal': 'Ananas-Kumpel',
      'kiwi_slice': 'Kiwischeibe',
      'mango_smile': 'Lächelnde Mango',
      'coconut_friend': 'Kokosnuss-Freund',
      'pea_pod_family': 'Erbsen in der Schote',
      'bento_box': 'Bento-Box',
      'steamed_bun': 'Gedämpftes Brötchen',
      'pudding_cup': 'Wackelpudding',
      'macaron_stack': 'Macaron-Turm',
      'fruit_kebab': 'Obstspieß',
      'berry_tart': 'Beerentarte',
      'boba_tea': 'Bubble Tea',
      'cherry_twins': 'Kirschzwillinge',
      'fries_box': 'Fröhliche Pommes',
      'mochi_trio': 'Mochi-Freunde',
      'boiled_egg': 'Eierfreund',
      'blueberry_bunch': 'Blaubeerbande',
      'spring_roll': 'Frühlingsrollen',
      'tofu_cube': 'Tofuwürfel',
      'happy_burrito': 'Fröhlicher Burrito',
      'yogurt_pot': 'Joghurtbecher',
      'pepper_pals': 'Paprika-Freunde',
      'happy_radish': 'Fröhliches Radieschen',
      'fortune_cookie': 'Glückskeks',
      'jelly_beans': 'Gummibohnen-Glas',
      'dragon_fruit': 'Drachenfrucht',
      'ballerina': 'Ballerina',
      'tap_dancer': 'Stepptänzerin',
      'hip_hop_dancer': 'Streetdancer',
      'theatre_masks': 'Theatermasken',
      'stage_lights': 'Bühnenlichter',
      'karaoke': 'Gesangsstar',
      'show_ticket': 'Eintrittskarte',
      'magician': 'Zauberer',
      'marionette': 'Marionette',
      'costume_trunk': 'Verkleidungskiste',
      'tap_shoes': 'Steppschuhe',
      'disco_dancer': 'Discotänzer',
      'ribbon_dancer': 'Bändertänzerin',
      'cheerleader': 'Cheerleaderin',
      'dance_studio': 'Tanzstudio',
      'theatre_seats': 'Theatersitze',
      'curtain_call': 'Verbeugung',
      'folk_dancers': 'Kreistanz',
      'ice_dancer': 'Eistänzerin',
      'breakdancer': 'Breakdancer',
      'dance_mat': 'Tanzmatte',
      'music_speaker': 'Partylautsprecher',
      'dressing_room': 'Garderobenspiegel',
      'talent_show': 'Talentshow',
      'lion_dance': 'Löwentanz',
      'conga_line': 'Partytanz',
      'tambourine_dancer': 'Tamburintanz',
      'microphone_star': 'Strahlender Star',
      'marching_drummer': 'Marschtrommler',
      'shadow_puppets': 'Schattenfiguren',
      'sparrow': 'Spatz',
      'blue_tit': 'Blaumeise',
      'cardinal': 'Kardinal',
      'goldfinch': 'Stieglitz',
      'bluebird': 'Hüttensänger',
      'kookaburra': 'Kookaburra',
      'pelican': 'Pelikan',
      'magpie': 'Elster',
      'wren': 'Zaunkönig',
      'budgie': 'Wellensittich',
      'lovebirds': 'Unzertrennliche',
      'cockatiel': 'Nymphensittich',
      'canary': 'Kanarienvogel',
      'dove': 'Taube',
      'swallow': 'Schwalbe',
      'pheasant': 'Fasan',
      'quail': 'Wachtel',
      'emu': 'Emu',
      'scarlet_ibis': 'Scharlachsichler',
      'hoopoe': 'Wiedehopf',
      'bee_eater': 'Bienenfresser',
      'oriole': 'Pirol',
      'albatross': 'Albatros',
      'blackbird': 'Amsel',
      'starling': 'Star',
      'mandarin_duck': 'Mandarinente',
      'lyrebird': 'Leierschwanz',
      'dancing_crane': 'Tanzender Kranich',
      'bird_feeder': 'Vogelfutterhaus',
      'birdwatching': 'Vögel beobachten',
      'electric_car': 'Elektroauto',
      'charging_station': 'Ladestation',
      'car_wash': 'Autowaschanlage',
      'garage_workshop': 'Autowerkstatt',
      'parking_lot': 'Parkplatz',
      'roundabout': 'Kreisverkehr',
      'zebra_crossing': 'Zebrastreifen',
      'stop_sign': 'Verkehrsschilder',
      'toll_booth': 'Mautstelle',
      'highway': 'Autobahn',
      'mountain_road': 'Bergstraße',
      'convertible': 'Cabrio',
      'limousine': 'Lange Limousine',
      'pickup_truck': 'Pick-up',
      'car_transporter': 'Autotransporter',
      'concrete_truck': 'Betonmischer',
      'recycling_truck': 'Recyclingwagen',
      'go_kart': 'Gokart',
      'monster_truck': 'Monstertruck',
      'vintage_car': 'Oldtimer',
      'sports_car': 'Sportwagen',
      'steering_wheel': 'Lenkrad',
      'toy_car_track': 'Spielzeugautobahn',
      'road_trip': 'Autoreise',
      'drive_in_movie': 'Autokino',
      'bike_lane': 'Radweg',
      'petrol_pump': 'Zapfsäule',
      'tyre_change': 'Reifenwechsel',
      'car_dashboard': 'Armaturenbrett',
      'minibus': 'Kleinbus',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String categoryName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flowers_garden': 'Blumen & Garten',
      'pets_farm': 'Haustiere & Bauernhof',
      'wild_animals': 'Wilde Tiere',
      'birds_insects': 'Vögel & Insekten',
      'underwater_world': 'Unterwasserwelt',
      'vehicles': 'Fahrzeuge',
      'buildings_places': 'Gebäude & Orte',
      'fruits_vegetables': 'Obst & Gemüse',
      'sky_weather': 'Himmel & Wetter',
      'toys_imagination': 'Spielzeug & Fantasie',
      'food_treats': 'Leckereien',
      'dino_world': 'Dino-Welt',
      'music_time': 'Musikzeit',
      'sports_games': 'Sport & Spiele',
      'clothes_dressup': 'Kleidung & Verkleiden',
      'around_home': 'Rund ums Haus',
      'bath_bedtime': 'Baden & Schlafenszeit',
      'school_time': 'Schulzeit',
      'beach_summer': 'Strand & Sommer',
      'party_time': 'Partyzeit',
      'fairy_tales': 'Märchen',
      'winter_fun': 'Winterspaß',
      'camping_outdoors': 'Camping & Natur',
      'shapes_patterns': 'Formen & Muster',
      'monsters_robots': 'Monster & Roboter',
      'space_adventure': 'Weltraumabenteuer',
      'baby_animals': 'Tierbabys',
      'helpers_jobs': 'Helfer & Berufe',
      'construction_site': 'Baustelle',
      'woodland_forest': 'Waldfreunde',
      'rainforest': 'Regenwald',
      'park_playground': 'Park & Spielplatz',
      'kitchen_baking': 'Küche & Backen',
      'circus_fair': 'Zirkus & Jahrmarkt',
      'feelings_faces': 'Gefühle & Gesichter',
      'pirate_adventure': 'Piratenabenteuer',
      'arts_crafts': 'Malen & Basteln',
      'shop_market': 'Läden & Markt',
      'pond_river': 'Teich & Fluss',
      'travel_time': 'Auf Reisen',
      'alphabet_abc': 'Alphabet ABC',
      'numbers_123': 'Zahlen 123',
      'science_lab': 'Kleine Forscher',
      'trains_railway': 'Züge & Eisenbahn',
      'magical_creatures': 'Magische Wesen',
      'boats_ships': 'Boote & Schiffe',
      'tech_gadgets': 'Technik & Geräte',
      'farm_harvest': 'Hof & Ernte',
      'little_heroes': 'Kleine Helden',
      'healthy_me': 'Gesund & munter',
      'desert_savanna': 'Wüste & Savanne',
      'cute_food': 'Süße Essensfreunde',
      'dance_show': 'Tanz & Bühne',
      'bird_friends': 'Vogelfreunde',
      'cars_roads': 'Autos & Straßen',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String colorName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'red': 'Rot',
      'orange': 'Orange',
      'yellow': 'Gelb',
      'green': 'Grün',
      'light_green': 'Hellgrün',
      'blue': 'Blau',
      'sky_blue': 'Himmelblau',
      'purple': 'Lila',
      'pink': 'Rosa',
      'brown': 'Braun',
      'black': 'Schwarz',
      'white': 'Weiß',
      'grey': 'Grau',
      'peach': 'Pfirsich',
      'teal': 'Petrol',
      'dark_blue': 'Dunkelblau',
      'lavender': 'Lavendel',
      'mint': 'Mint',
      'lemon': 'Zitronengelb',
      'coral': 'Koralle',
      'magenta': 'Magenta',
      'gold': 'Gold',
      'olive': 'Oliv',
      'maroon': 'Weinrot',
      'cream': 'Creme',
      'baby_blue': 'Babyblau',
      'rose': 'Rosé',
      'sand': 'Sand',
      'forest': 'Waldgrün',
      'indigo': 'Indigo',
      'lilac': 'Flieder',
      'charcoal': 'Anthrazit',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String toolName(String tool) {
    String _temp0 = intl.Intl.selectLogic(tool, {
      'pencil': 'Bleistift',
      'crayon': 'Wachsmalstift',
      'marker': 'Filzstift',
      'watercolor': 'Wasserfarbe',
      'eraser': 'Radiergummi',
      'other': 'tool',
    });
    return '$_temp0';
  }

  @override
  String brushSizeName(String size) {
    String _temp0 = intl.Intl.selectLogic(size, {
      'small': 'Klein',
      'medium': 'Mittel',
      'large': 'Groß',
      'other': 'size',
    });
    return '$_temp0';
  }

  @override
  String stickerName(String kind) {
    String _temp0 = intl.Intl.selectLogic(kind, {
      'star': 'Stern',
      'heart': 'Herz',
      'flower': 'Blume',
      'smiley': 'Smiley',
      'rainbow': 'Regenbogen',
      'other': 'kind',
    });
    return '$_temp0';
  }
}
