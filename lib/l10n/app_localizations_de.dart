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
