// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for French (`fr`).
class AppLocalizationsFr extends AppLocalizations {
  AppLocalizationsFr([String locale = 'fr']) : super(locale);

  @override
  String get appTitle => 'Color Sprout';

  @override
  String get back => 'Retour';

  @override
  String get cancel => 'Annuler';

  @override
  String get yes => 'Oui';

  @override
  String get no => 'Non';

  @override
  String get play => 'Jouer';

  @override
  String get keepColoring => 'Continuer';

  @override
  String keepColoringPicture(String title) {
    return 'Continuer : $title';
  }

  @override
  String get myArtwork => 'Mes dessins';

  @override
  String get grownUps => 'Parents';

  @override
  String get grownUpsSettings => 'Réglages parents';

  @override
  String get splashSemantics => 'Color Sprout démarre. Touchez pour passer.';

  @override
  String get pickAPicture => 'Choisis un dessin';

  @override
  String get continueColoring => 'Reprendre';

  @override
  String continuePicture(String title) {
    return 'Reprendre $title';
  }

  @override
  String pictureCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count dessins',
      one: '1 dessin',
    );
    return '$_temp0';
  }

  @override
  String categoryCardSemantics(String title, String pictures) {
    return '$title, $pictures';
  }

  @override
  String pictureStarted(String title) {
    return '$title, commencé';
  }

  @override
  String get sayPickColor => 'Choisis une couleur, puis pose-la sur le dessin !';

  @override
  String get startAgainQuestion => 'Recommencer ce dessin ?';

  @override
  String get startAgain => 'Recommencer';

  @override
  String get keepIt => 'Le garder';

  @override
  String get savedSay => 'Ton dessin est enregistré !';

  @override
  String get tryAgain => 'Réessayer';

  @override
  String get pictureCouldNotOpen => 'Désolé, ce dessin n\'a pas pu s\'ouvrir.';

  @override
  String get undo => 'Annuler';

  @override
  String get redo => 'Rétablir';

  @override
  String get startPictureAgain => 'Recommencer le dessin';

  @override
  String get soundOn => 'Son activé';

  @override
  String get soundOff => 'Son coupé';

  @override
  String get save => 'Enregistrer';

  @override
  String get dragColorHint => 'Glisse une couleur sur une partie ou sur le fond !';

  @override
  String get savingPicture => 'Enregistrement de ton dessin…';

  @override
  String coloringPictureSemantics(String title) {
    return 'Dessin à colorier : $title';
  }

  @override
  String get modeFill => 'Remplir';

  @override
  String get modeDraw => 'Dessiner';

  @override
  String get modeStickers => 'Autocollants';

  @override
  String modeSemantics(String mode) {
    return 'Mode $mode';
  }

  @override
  String get clear => 'Effacer';

  @override
  String get clearDrawing => 'Effacer le dessin';

  @override
  String brushSemantics(String size) {
    return 'Pinceau $size';
  }

  @override
  String stickerSemantics(String name) {
    return 'Autocollant $name';
  }

  @override
  String get moreColors => 'Plus de couleurs';

  @override
  String get sharingNotAvailable => 'Le partage n\'est pas disponible sur cet appareil.';

  @override
  String get picture => 'Dessin';

  @override
  String yourPictureSemantics(String title) {
    return 'Ton dessin : $title';
  }

  @override
  String get colorAnotherPicture => 'Colorier un autre dessin';

  @override
  String get backToGallery => 'Retour à la galerie';

  @override
  String get savePicture => 'Enregistrer le dessin';

  @override
  String get share => 'Partager';

  @override
  String get savedToPhotos => 'Enregistré dans tes photos !';

  @override
  String get savedInMyArtwork => 'Enregistré dans Mes dessins !';

  @override
  String get keptSafeInMyArtwork => 'Bien gardé dans Mes dessins';

  @override
  String get saveFailed => 'Oups ! Ça n\'a pas été enregistré.';

  @override
  String get savedInAppDetail => 'Tu peux le partager d\'ici quand tu veux.';

  @override
  String get permissionDeniedDetail =>
      'L\'accès aux photos est désactivé, le dessin n\'a donc pas été ajouté à la galerie. Un adulte peut l\'autoriser dans les Réglages, ou utilise Partager.';

  @override
  String get saveFailedDetail => 'Ton dessin est toujours là. Réessaie.';

  @override
  String get yourPicturesLiveHere => 'Tes dessins vivront ici !';

  @override
  String get startColoring => 'Commencer à colorier';

  @override
  String get throwAwayQuestion => 'Jeter ce dessin ?';

  @override
  String get throwAway => 'Jeter';

  @override
  String lookAtPicture(String title) {
    return 'Voir $title';
  }

  @override
  String get continueColoringTooltip => 'Continuer à colorier';

  @override
  String get preview => 'Aperçu';

  @override
  String get delete => 'Supprimer';

  @override
  String get forGrownUps => 'Pour les parents';

  @override
  String parentGateQuestion(int a, int b) {
    return 'Pour continuer, touchez le résultat de $a + $b.';
  }

  @override
  String get dragColorOntoPicture => 'Glisse une couleur sur le dessin';

  @override
  String get settingsTitle => 'Pour les parents';

  @override
  String get sectionLanguage => 'Langue';

  @override
  String get languageNote => 'Change tous les mots de l\'application et les messages parlés.';

  @override
  String get sectionAppearance => 'Apparence';

  @override
  String get themeSystem => 'Auto';

  @override
  String get themeLight => 'Clair';

  @override
  String get themeDark => 'Sombre';

  @override
  String get themeSystemNote => 'Suit le mode clair ou sombre de l\'appareil.';

  @override
  String get themeLightNote => 'Lumineux et ensoleillé, idéal le jour.';

  @override
  String get themeDarkNote => 'Des couleurs douces, plus reposantes le soir.';

  @override
  String get sectionSoundAndFeel => 'Son et sensations';

  @override
  String get music => 'Musique';

  @override
  String get musicNote => 'Une douce mélodie de fond';

  @override
  String get soundEffects => 'Effets sonores';

  @override
  String get soundEffectsNote => 'Petits clics et carillons';

  @override
  String get spokenPrompts => 'Messages parlés';

  @override
  String get spokenPromptsNote => 'Dit le nom des couleurs et de petits conseils';

  @override
  String get vibration => 'Vibration';

  @override
  String get vibrationNote => 'Une légère vibration au toucher';

  @override
  String get reduceMotion => 'Réduire les animations';

  @override
  String get reduceMotionNote => 'Moins d\'animations et d\'étincelles';

  @override
  String get sectionHelp => 'Aide pour votre enfant';

  @override
  String get howToPlay => 'Comment jouer';

  @override
  String get howToPlayNote => 'Un petit guide illustré à regarder avec votre enfant';

  @override
  String get demonstration => 'Démonstration';

  @override
  String get demonstrationNote => 'Montre comment glisser une couleur la première fois';

  @override
  String get showDemoAgain => 'Revoir la démonstration';

  @override
  String get demoWillPlay => 'Elle s\'affichera à la prochaine ouverture d\'un dessin.';

  @override
  String get automaticHints => 'Indices automatiques';

  @override
  String get automaticHintsNote => 'Met doucement en valeur une partie à colorier après une pause';

  @override
  String get sectionAgeMode => 'Mode selon l\'âge';

  @override
  String get ageLittleArtist => 'Petit artiste';

  @override
  String get ageLittleArtistAges => '2–3 ans';

  @override
  String get ageCreativeExplorer => 'Explorateur créatif';

  @override
  String get ageCreativeExplorerAges => '4–5 ans';

  @override
  String get ageLittleNote => 'Boutons de couleur plus grands, trois outils simples, pas d’autocollants.';

  @override
  String get ageExplorerNote =>
      'Les quatre outils, les tailles de pinceau, plus de couleurs et les autocollants.';

  @override
  String get sectionCreativeTools => 'Outils créatifs';

  @override
  String get drawingTools => 'Outils de dessin';

  @override
  String get drawingToolsNote => 'Crayon, craie grasse, feutre, aquarelle et gomme';

  @override
  String get stickers => 'Autocollants';

  @override
  String get stickersNote => 'Plateau d\'autocollants (Explorateur créatif)';

  @override
  String get defaultBrushSize => 'Taille de pinceau par défaut';

  @override
  String get sectionStorage => 'Stockage des dessins';

  @override
  String picturesSavedOnDevice(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count dessins enregistrés sur cet appareil',
      one: '1 dessin enregistré sur cet appareil',
      zero: 'Aucun dessin enregistré sur cet appareil',
    );
    return '$_temp0';
  }

  @override
  String get storageNote =>
      'Les dessins modifiables sont stockés en privé dans l\'application. Les PNG enregistrés vont dans la galerie photo si c\'est autorisé, et une copie reste dans l\'application pour le partage.';

  @override
  String get deleteAllArtwork => 'Supprimer tous les dessins';

  @override
  String get deleteAllNote => 'Les dessins déjà enregistrés dans la galerie ne sont pas touchés.';

  @override
  String get deleteAllQuestion => 'Supprimer tous les dessins ?';

  @override
  String get deleteAllWarning =>
      'Cela supprime tous les dessins modifiables de cet appareil. Action irréversible.';

  @override
  String get deleteAll => 'Tout supprimer';

  @override
  String get sectionPrivacy => 'Confidentialité';

  @override
  String get privacyNote =>
      'Color Sprout fonctionne entièrement hors ligne. Pas de compte, pas de publicité, pas d\'achats intégrés, pas de statistiques ni de suivi, et l\'application ne demande jamais de nom, de photos, de contacts ni le micro. L\'accès aux photos n\'est demandé que pour ajouter un dessin à la galerie quand on touche Enregistrer le dessin, et le refuser ne bloque rien.';

  @override
  String get howToPlayTitle => 'Comment jouer';

  @override
  String get howStep1Title => 'Choisis un dessin';

  @override
  String get howStep1Body => 'Touche Jouer, choisis un groupe, puis touche un dessin pour l’ouvrir.';

  @override
  String get howStep2Title => 'Choisis une couleur';

  @override
  String get howStep2Body =>
      'Touche une couleur en bas de l\'écran. Une coche montre celle que tu as choisie.';

  @override
  String get howStep3Title => 'Remplis-le';

  @override
  String get howStep3Body => 'Touche une partie du dessin, ou glisse la couleur dessus, pour la remplir.';

  @override
  String get howStep4Title => 'Dessine et colle des autocollants';

  @override
  String get howStep4Body =>
      'Passe en mode Dessiner pour utiliser craies, crayons et plus. Les autocollants ajoutent étoiles, cœurs et arcs-en-ciel.';

  @override
  String get howStep5Title => 'Oups ? Pas de souci !';

  @override
  String get howStep5Body =>
      'Touche Annuler pour défaire le dernier geste, ou Recommencer pour une page toute neuve.';

  @override
  String get howStep6Title => 'Enregistre et partage';

  @override
  String get howStep6Body =>
      'Touche Enregistrer pour garder ton dessin dans Mes dessins. Un adulte peut le partager avec la famille.';

  @override
  String get next => 'Suivant';

  @override
  String get previous => 'Précédent';

  @override
  String get letsPlay => 'On joue !';

  @override
  String stepOf(int current, int total) {
    return 'Étape $current sur $total';
  }

  @override
  String pictureName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flower': 'Fleur',
      'flower_pot': 'Pot de fleurs',
      'tree': 'Arbre',
      'mushroom': 'Champignon',
      'leaf': 'Feuille',
      'tulip': 'Tulipe',
      'sunflower': 'Tournesol',
      'cactus': 'Cactus',
      'rose': 'Rose',
      'daisy': 'Marguerite',
      'cat': 'Chat',
      'dog': 'Chien',
      'cow': 'Vache',
      'pig': 'Cochon',
      'chicken': 'Poule',
      'horse': 'Cheval',
      'sheep': 'Mouton',
      'rabbit': 'Lapin',
      'goat': 'Chèvre',
      'mouse': 'Souris',
      'elephant': 'Éléphant',
      'turtle': 'Tortue',
      'lion': 'Lion',
      'monkey': 'Singe',
      'giraffe': 'Girafe',
      'zebra': 'Zèbre',
      'panda': 'Panda',
      'fox': 'Renard',
      'hippo': 'Hippopotame',
      'koala': 'Koala',
      'bird': 'Oiseau',
      'duck': 'Canard',
      'owl': 'Hibou',
      'butterfly': 'Papillon',
      'bee': 'Abeille',
      'ladybug': 'Coccinelle',
      'snail': 'Escargot',
      'parrot': 'Perroquet',
      'penguin': 'Pingouin',
      'dragonfly': 'Libellule',
      'fish': 'Poisson',
      'octopus': 'Pieuvre',
      'whale': 'Baleine',
      'crab': 'Crabe',
      'seahorse': 'Hippocampe',
      'starfish': 'Étoile de mer',
      'dolphin': 'Dauphin',
      'jellyfish': 'Méduse',
      'shark': 'Requin',
      'clam': 'Palourde',
      'car': 'Voiture',
      'bus': 'Bus',
      'train': 'Train',
      'airplane': 'Avion',
      'boat': 'Bateau',
      'bicycle': 'Vélo',
      'truck': 'Camion',
      'helicopter': 'Hélicoptère',
      'motorcycle': 'Moto',
      'submarine': 'Sous-marin',
      'house': 'Maison',
      'school': 'École',
      'castle': 'Château',
      'shop': 'Magasin',
      'windmill': 'Moulin',
      'barn': 'Grange',
      'lighthouse': 'Phare',
      'igloo': 'Igloo',
      'tent': 'Tente',
      'bridge': 'Pont',
      'apple': 'Pomme',
      'banana': 'Banane',
      'strawberry': 'Fraise',
      'carrot': 'Carotte',
      'corn': 'Maïs',
      'grapes': 'Raisins',
      'watermelon': 'Pastèque',
      'pear': 'Poire',
      'tomato': 'Tomate',
      'broccoli': 'Brocoli',
      'sun': 'Soleil',
      'cloud': 'Nuage',
      'rainbow': 'Arc-en-ciel',
      'moon': 'Lune',
      'snowman': 'Bonhomme de neige',
      'star_sky': 'Étoile',
      'lightning': 'Éclair',
      'umbrella': 'Parapluie',
      'hot_air_balloon': 'Montgolfière',
      'raincloud': 'Nuage de pluie',
      'teddy_bear': 'Nounours',
      'ball': 'Ballon',
      'kite': 'Cerf-volant',
      'toy_robot': 'Robot jouet',
      'toy_rocket': 'Fusée jouet',
      'drum': 'Tambour',
      'blocks': 'Cubes',
      'doll': 'Poupée',
      'yo_yo': 'Yo-yo',
      'puzzle': 'Puzzle',
      'dandelion': 'Pissenlit',
      'lotus': 'Lotus',
      'poppy': 'Coquelicot',
      'bluebell': 'Jacinthe des bois',
      'cherry_blossom': 'Fleur de cerisier',
      'bouquet': 'Bouquet',
      'watering_can': 'Arrosoir',
      'wheelbarrow': 'Brouette',
      'birdhouse': 'Nichoir',
      'garden_gnome': 'Nain de jardin',
      'pine_tree': 'Sapin',
      'palm_tree': 'Palmier',
      'acorn': 'Gland',
      'clover': 'Trèfle',
      'seedling': 'Pousse',
      'shovel': 'Pelle',
      'garden_bench': 'Banc de jardin',
      'beehive': 'Ruche',
      'lily_pad': 'Nénuphar',
      'lavender': 'Lavande',
      'hamster': 'Hamster',
      'guinea_pig': 'Cochon d\'Inde',
      'fish_bowl': 'Bocal à poisson',
      'donkey': 'Âne',
      'llama': 'Lama',
      'rooster': 'Coq',
      'chick': 'Poussin',
      'turkey': 'Dinde',
      'goose': 'Oie',
      'lamb': 'Agneau',
      'piglet': 'Porcelet',
      'puppy': 'Chiot',
      'kitten': 'Chaton',
      'pony': 'Poney',
      'calf': 'Veau',
      'tractor': 'Tracteur',
      'scarecrow': 'Épouvantail',
      'dog_house': 'Niche',
      'hay_bale': 'Botte de foin',
      'hen_house': 'Poulailler',
      'tiger': 'Tigre',
      'bear': 'Ours',
      'rhino': 'Rhinocéros',
      'kangaroo': 'Kangourou',
      'crocodile': 'Crocodile',
      'camel': 'Chameau',
      'deer': 'Cerf',
      'wolf': 'Loup',
      'raccoon': 'Raton laveur',
      'squirrel': 'Écureuil',
      'hedgehog': 'Hérisson',
      'sloth': 'Paresseux',
      'gorilla': 'Gorille',
      'cheetah': 'Guépard',
      'polar_bear': 'Ours polaire',
      'frog': 'Grenouille',
      'snake': 'Serpent',
      'moose': 'Élan',
      'beaver': 'Castor',
      'skunk': 'Mouffette',
      'flamingo': 'Flamant rose',
      'peacock': 'Paon',
      'swan': 'Cygne',
      'eagle': 'Aigle',
      'toucan': 'Toucan',
      'hummingbird': 'Colibri',
      'woodpecker': 'Pic-vert',
      'pigeon': 'Pigeon',
      'ostrich': 'Autruche',
      'stork': 'Cigogne',
      'puffin': 'Macareux',
      'crow': 'Corbeau',
      'ant': 'Fourmi',
      'caterpillar': 'Chenille',
      'grasshopper': 'Sauterelle',
      'spider': 'Araignée',
      'firefly': 'Luciole',
      'beetle': 'Scarabée',
      'moth': 'Papillon de nuit',
      'worm': 'Ver de terre',
      'sea_turtle': 'Tortue de mer',
      'squid': 'Calmar',
      'lobster': 'Homard',
      'shrimp': 'Crevette',
      'stingray': 'Raie',
      'pufferfish': 'Poisson-globe',
      'clownfish': 'Poisson-clown',
      'angelfish': 'Poisson-ange',
      'swordfish': 'Espadon',
      'seal': 'Phoque',
      'walrus': 'Morse',
      'narwhal': 'Narval',
      'eel': 'Anguille',
      'coral': 'Corail',
      'sea_urchin': 'Oursin',
      'conch': 'Coquillage',
      'anchor': 'Ancre',
      'treasure_chest': 'Coffre au trésor',
      'sea_otter': 'Loutre de mer',
      'seaweed': 'Algue',
      'fire_truck': 'Camion de pompiers',
      'police_car': 'Voiture de police',
      'ambulance': 'Ambulance',
      'taxi': 'Taxi',
      'digger': 'Pelleteuse',
      'cement_mixer': 'Bétonnière',
      'race_car': 'Voiture de course',
      'van': 'Camionnette',
      'jeep': 'Jeep',
      'garbage_truck': 'Camion poubelle',
      'ice_cream_truck': 'Camion de glaces',
      'tow_truck': 'Dépanneuse',
      'sailboat': 'Voilier',
      'ship': 'Navire',
      'canoe': 'Canoë',
      'scooter': 'Trottinette',
      'skateboard': 'Skateboard',
      'tram': 'Tramway',
      'cable_car': 'Téléphérique',
      'blimp': 'Dirigeable',
      'hospital': 'Hôpital',
      'fire_station': 'Caserne de pompiers',
      'skyscraper': 'Gratte-ciel',
      'apartment': 'Immeuble',
      'cottage': 'Chaumière',
      'treehouse': 'Cabane dans l\'arbre',
      'pyramid': 'Pyramide',
      'library': 'Bibliothèque',
      'bakery': 'Boulangerie',
      'cafe': 'Café',
      'wishing_well': 'Puits à souhaits',
      'fountain': 'Fontaine',
      'gazebo': 'Kiosque',
      'log_cabin': 'Cabane en rondins',
      'clock_tower': 'Tour de l\'horloge',
      'hut': 'Hutte',
      'playground_slide': 'Toboggan',
      'swing_set': 'Balançoire',
      'carousel': 'Manège',
      'ferris_wheel': 'Grande roue',
      'orange': 'Orange',
      'lemon': 'Citron',
      'cherry': 'Cerises',
      'pineapple': 'Ananas',
      'peach': 'Pêche',
      'plum': 'Prune',
      'kiwi': 'Kiwi',
      'mango': 'Mangue',
      'coconut': 'Noix de coco',
      'avocado': 'Avocat',
      'blueberries': 'Myrtilles',
      'pumpkin': 'Citrouille',
      'eggplant': 'Aubergine',
      'potato': 'Pomme de terre',
      'onion': 'Oignon',
      'peas': 'Petits pois',
      'bell_pepper': 'Poivron',
      'cucumber': 'Concombre',
      'radish': 'Radis',
      'lettuce': 'Laitue',
      'snowflake': 'Flocon de neige',
      'tornado': 'Tornade',
      'windsock': 'Manche à air',
      'planet': 'Planète',
      'comet': 'Comète',
      'earth': 'Terre',
      'raindrop': 'Goutte de pluie',
      'rain_boots': 'Bottes de pluie',
      'raincoat': 'Imperméable',
      'thermometer': 'Thermomètre',
      'mountain': 'Montagne',
      'volcano': 'Volcan',
      'sunset': 'Coucher de soleil',
      'parachute': 'Parachute',
      'weather_vane': 'Girouette',
      'sun_cloud': 'Soleil et nuage',
      'snow_cloud': 'Nuage de neige',
      'sunglasses': 'Lunettes de soleil',
      'mittens': 'Moufles',
      'satellite': 'Satellite',
      'spinning_top': 'Toupie',
      'rubber_duck': 'Canard en caoutchouc',
      'toy_train': 'Train jouet',
      'rocking_horse': 'Cheval à bascule',
      'xylophone': 'Xylophone',
      'balloons': 'Ballons',
      'jack_in_the_box': 'Diable en boîte',
      'sandcastle': 'Château de sable',
      'magic_wand': 'Baguette magique',
      'unicorn': 'Licorne',
      'dragon': 'Dragon',
      'dinosaur': 'Dinosaure',
      'wizard_hat': 'Chapeau de sorcier',
      'crown': 'Couronne',
      'pirate_ship': 'Bateau pirate',
      'ufo': 'Ovni',
      'alien': 'Extraterrestre',
      'astronaut': 'Astronaute',
      'toy_piano': 'Piano jouet',
      'paper_plane': 'Avion en papier',
      'cupcake': 'Cupcake',
      'ice_cream_cone': 'Cornet de glace',
      'pizza': 'Pizza',
      'donut': 'Beignet',
      'cookie': 'Cookie',
      'lollipop': 'Sucette',
      'sandwich': 'Sandwich',
      'burger': 'Burger',
      'hot_dog': 'Hot-dog',
      'taco': 'Taco',
      'pancakes': 'Crêpes',
      'waffle': 'Gaufre',
      'popcorn': 'Pop-corn',
      'candy': 'Bonbon',
      'muffin': 'Muffin',
      'pretzel': 'Bretzel',
      'croissant': 'Croissant',
      'cheese': 'Fromage',
      'fried_egg': 'Œuf au plat',
      'juice_box': 'Brique de jus',
      'milkshake': 'Milkshake',
      'cereal_bowl': 'Bol de céréales',
      'soup_bowl': 'Soupe',
      'noodles': 'Nouilles',
      'honey_pot': 'Pot de miel',
      'toast': 'Tartine',
      'gingerbread_man': 'Bonhomme en pain d\'épice',
      'jelly': 'Gelée',
      'popsicle': 'Glace à l\'eau',
      'pie': 'Tarte',
      't_rex': 'T. rex',
      'triceratops': 'Tricératops',
      'stegosaurus': 'Stégosaure',
      'brachiosaurus': 'Brachiosaure',
      'pterodactyl': 'Ptérodactyle',
      'ankylosaurus': 'Ankylosaure',
      'parasaurolophus': 'Parasaurolophus',
      'velociraptor': 'Raptor',
      'diplodocus': 'Diplodocus',
      'spinosaurus': 'Spinosaure',
      'plesiosaur': 'Plésiosaure',
      'pachycephalosaurus': 'Pachycéphalosaure',
      'iguanodon': 'Iguanodon',
      'dimetrodon': 'Dimétrodon',
      'mosasaur': 'Mosasaure',
      'archaeopteryx': 'Archéoptéryx',
      'dino_egg': 'Œuf de dino',
      'hatching_dino': 'Bébé dino qui éclot',
      'baby_dino': 'Bébé dino',
      'dino_footprint': 'Empreinte de dino',
      'fossil': 'Fossile',
      'dino_bone': 'Os de dino',
      'ammonite': 'Ammonite',
      'trilobite': 'Trilobite',
      'dino_nest': 'Nid de dino',
      'mammoth': 'Mammouth',
      'sabre_tooth_cat': 'Tigre à dents de sabre',
      'dodo': 'Dodo',
      'cave': 'Grotte',
      'cycad': 'Cycas',
      'guitar': 'Guitare',
      'violin': 'Violon',
      'trumpet': 'Trompette',
      'flute': 'Flûte',
      'saxophone': 'Saxophone',
      'tambourine': 'Tambourin',
      'maracas': 'Maracas',
      'harp': 'Harpe',
      'accordion': 'Accordéon',
      'banjo': 'Banjo',
      'ukulele': 'Ukulélé',
      'cello': 'Violoncelle',
      'trombone': 'Trombone',
      'tuba': 'Tuba',
      'harmonica': 'Harmonica',
      'triangle': 'Triangle',
      'cymbals': 'Cymbales',
      'bongos': 'Bongos',
      'hand_bell': 'Clochette',
      'music_notes': 'Notes de musique',
      'microphone': 'Micro',
      'headphones': 'Casque audio',
      'radio': 'Radio',
      'record_player': 'Tourne-disque',
      'keyboard': 'Clavier',
      'recorder': 'Flûte à bec',
      'french_horn': 'Cor',
      'castanets': 'Castagnettes',
      'metronome': 'Métronome',
      'music_stand': 'Pupitre',
      'soccer_ball': 'Ballon de foot',
      'basketball': 'Ballon de basket',
      'rugby_ball': 'Ballon de rugby',
      'tennis_racket': 'Raquette de tennis',
      'baseball_glove': 'Gant de baseball',
      'baseball_bat': 'Batte de baseball',
      'trophy': 'Trophée',
      'medal': 'Médaille',
      'roller_skates': 'Patin à roulettes',
      'bowling': 'Bowling',
      'golf': 'Golf',
      'hockey_stick': 'Crosse de hockey',
      'shuttlecock': 'Volant',
      'ping_pong': 'Tennis de table',
      'volleyball': 'Ballon de volley',
      'frisbee': 'Disque volant',
      'jump_rope': 'Corde à sauter',
      'hula_hoop': 'Cerceau',
      'dice': 'Dés',
      'chess_piece': 'Pièces d\'échecs',
      'domino': 'Dominos',
      'whistle': 'Sifflet',
      'stopwatch': 'Chronomètre',
      'sneaker': 'Basket',
      'cricket_bat': 'Batte de cricket',
      'bike_helmet': 'Casque de vélo',
      'water_bottle': 'Gourde',
      'soccer_goal': 'But de foot',
      'podium': 'Podium',
      'basketball_hoop': 'Panier de basket',
      't_shirt': 'T-shirt',
      'dress': 'Robe',
      'skirt': 'Jupe',
      'shorts': 'Short',
      'trousers': 'Pantalon',
      'jacket': 'Veste',
      'sweater': 'Pull',
      'hoodie': 'Sweat à capuche',
      'socks': 'Chaussettes',
      'boots': 'Bottes',
      'sandals': 'Sandales',
      'ballet_shoes': 'Chaussons de danse',
      'cap': 'Casquette',
      'sun_hat': 'Chapeau de soleil',
      'scarf': 'Écharpe',
      'bow_tie': 'Nœud papillon',
      'necktie': 'Cravate',
      'gloves': 'Gants',
      'handbag': 'Sac à main',
      'hair_bow': 'Nœud pour cheveux',
      'tiara': 'Diadème',
      'superhero_cape': 'Cape de super-héros',
      'swimsuit': 'Maillot de bain',
      'apron': 'Tablier',
      'overalls': 'Salopette',
      'cowboy_hat': 'Chapeau de cow-boy',
      'bib': 'Bavoir',
      'flip_flops': 'Tongs',
      'earmuffs': 'Cache-oreilles',
      'tutu': 'Tutu',
      'chair': 'Chaise',
      'table': 'Table',
      'bed': 'Lit',
      'lamp': 'Lampe',
      'sofa': 'Canapé',
      'wall_clock': 'Horloge',
      'teapot': 'Théière',
      'mug': 'Tasse',
      'armchair': 'Fauteuil',
      'bookshelf': 'Bibliothèque',
      'television': 'Télévision',
      'window': 'Fenêtre',
      'door': 'Porte',
      'fridge': 'Frigo',
      'oven': 'Cuisinière',
      'toaster': 'Grille-pain',
      'kettle': 'Bouilloire',
      'blender': 'Mixeur',
      'cooking_pot': 'Casserole',
      'fork_spoon': 'Fourchette et cuillère',
      'rocking_chair': 'Fauteuil à bascule',
      'wardrobe': 'Armoire',
      'washing_machine': 'Machine à laver',
      'vacuum_cleaner': 'Aspirateur',
      'telephone': 'Téléphone',
      'picture_frame': 'Cadre photo',
      'house_plant': 'Plante d\'intérieur',
      'stool': 'Tabouret',
      'laundry_basket': 'Panier à linge',
      'mailbox': 'Boîte aux lettres',
      'bathtub': 'Baignoire',
      'shower': 'Douche',
      'toothbrush': 'Brosse à dents',
      'toothpaste': 'Dentifrice',
      'soap': 'Savon',
      'sponge': 'Éponge',
      'towel': 'Serviette',
      'comb': 'Peigne',
      'hairbrush': 'Brosse à cheveux',
      'bubbles': 'Bulles',
      'shampoo': 'Shampoing',
      'mirror': 'Miroir',
      'sink': 'Lavabo',
      'happy_tooth': 'Dent joyeuse',
      'bunk_bed': 'Lits superposés',
      'crib': 'Lit de bébé',
      'pillow': 'Oreiller',
      'storybook': 'Livre d\'histoires',
      'night_light': 'Veilleuse',
      'alarm_clock': 'Réveil',
      'pajamas': 'Pyjama',
      'slippers': 'Chaussons lapin',
      'sleep_mask': 'Masque de nuit',
      'nightcap': 'Bonnet de nuit',
      'hot_water_bottle': 'Bouillotte',
      'baby_mobile': 'Mobile de bébé',
      'bath_mat': 'Tapis de bain',
      'milk_glass': 'Lait et biscuits',
      'sleepy_moon': 'Lune endormie',
      'dream_cloud': 'Nuage de rêve',
      'pencil': 'Crayon',
      'crayons': 'Crayons de cire',
      'backpack': 'Cartable',
      'book': 'Livre',
      'scissors': 'Ciseaux',
      'ruler': 'Règle',
      'globe': 'Globe',
      'eraser': 'Gomme',
      'sharpener': 'Taille-crayon',
      'paint_palette': 'Palette de peinture',
      'paintbrush': 'Pinceau',
      'glue_stick': 'Bâton de colle',
      'notebook': 'Cahier',
      'calculator': 'Calculatrice',
      'school_bus': 'Bus scolaire',
      'lunchbox': 'Boîte à goûter',
      'chalkboard': 'Tableau noir',
      'desk': 'Pupitre',
      'abacus': 'Boulier',
      'magnifying_glass': 'Loupe',
      'microscope': 'Microscope',
      'school_bell': 'Cloche de l\'école',
      'pencil_case': 'Trousse',
      'easel': 'Chevalet',
      'paper_clip': 'Trombone',
      'clipboard': 'Porte-bloc',
      'graduation_cap': 'Toque de diplômé',
      'beaker': 'Fiole de science',
      'marker': 'Feutre',
      'stapler': 'Agrafeuse',
      'beach_ball': 'Ballon de plage',
      'bucket_spade': 'Seau et pelle',
      'beach_umbrella': 'Parasol',
      'sunscreen': 'Crème solaire',
      'seashell': 'Coquillage',
      'surfboard': 'Planche de surf',
      'lifebuoy': 'Bouée de sauvetage',
      'beach_chair': 'Transat',
      'snorkel_mask': 'Masque de plongée',
      'swim_ring': 'Bouée canard',
      'flippers': 'Palmes',
      'beach_hut': 'Cabine de plage',
      'beach_towel': 'Serviette de plage',
      'cool_box': 'Glacière',
      'message_bottle': 'Bouteille à la mer',
      'lemonade': 'Limonade',
      'ice_cream_cart': 'Chariot de glaces',
      'beach_bag': 'Sac de plage',
      'picnic_basket': 'Panier de pique-nique',
      'camera': 'Appareil photo',
      'seagull': 'Mouette',
      'island': 'Île',
      'wave': 'Grosse vague',
      'swimming_pool': 'Pataugeoire',
      'flamingo_float': 'Bouée flamant rose',
      'sprinkler': 'Arroseur',
      'electric_fan': 'Ventilateur',
      'pinwheel': 'Moulin à vent',
      'hermit_crab': 'Bernard-l\'ermite',
      'paddle_boat': 'Pédalo cygne',
      'birthday_cake': 'Gâteau d\'anniversaire',
      'gift': 'Cadeau',
      'party_hat': 'Chapeau de fête',
      'party_horn': 'Langue de belle-mère',
      'pinata': 'Piñata',
      'bunting': 'Guirlande de fanions',
      'invitation': 'Invitation',
      'gift_bag': 'Sac cadeau',
      'balloon_dog': 'Chien en ballon',
      'magic_hat': 'Chapeau magique',
      'paper_lantern': 'Lanterne en papier',
      'fireworks': 'Feux d\'artifice',
      'party_mask': 'Masque de fête',
      'disco_ball': 'Boule disco',
      'confetti': 'Lanceur de confettis',
      'cake_slice': 'Part de gâteau',
      'party_cup': 'Gobelet de fête',
      'ribbon_bow': 'Nœud de ruban',
      'music_box': 'Boîte à musique',
      'candy_jar': 'Bocal de bonbons',
      'cookie_jar': 'Boîte à biscuits',
      'tea_set': 'Service à thé',
      'cotton_candy': 'Barbe à papa',
      'circus_tent': 'Chapiteau',
      'greeting_card': 'Carte de vœux',
      'ticket': 'Tickets',
      'cake_pop': 'Cake pops',
      'puppet_show': 'Spectacle de marionnettes',
      'bouncy_castle': 'Château gonflable',
      'cupcake_tower': 'Présentoir à cupcakes',
      'fairy': 'Fée',
      'mermaid': 'Sirène',
      'fairy_castle': 'Château de fée',
      'glass_slipper': 'Pantoufle de verre',
      'pumpkin_carriage': 'Carrosse citrouille',
      'magic_mirror': 'Miroir magique',
      'frog_prince': 'Prince grenouille',
      'genie_lamp': 'Lampe magique',
      'treasure_map': 'Carte au trésor',
      'flying_carpet': 'Tapis volant',
      'beanstalk': 'Haricot magique',
      'gingerbread_house': 'Maison en pain d\'épice',
      'golden_egg': 'Œuf d\'or',
      'spinning_wheel': 'Rouet',
      'magic_potion': 'Potion magique',
      'crystal_ball': 'Boule de cristal',
      'fairy_door': 'Porte de fée',
      'toadstool_house': 'Maison champignon',
      'pegasus': 'Pégase',
      'knight_helmet': 'Casque de chevalier',
      'shield': 'Bouclier',
      'spell_book': 'Grimoire',
      'wishing_star': 'Étoile à vœux',
      'enchanted_tree': 'Arbre magique',
      'fairy_wings': 'Ailes de fée',
      'throne': 'Trône',
      'magic_key': 'Clé magique',
      'princess': 'Princesse',
      'rapunzel_tower': 'Haute tour',
      'porridge_bowls': 'Trois bols',
      'sled': 'Luge',
      'ice_skates': 'Patins à glace',
      'skis': 'Skis',
      'snowboard': 'Snowboard',
      'hot_cocoa': 'Chocolat chaud',
      'snow_globe': 'Boule à neige',
      'snow_fort': 'Fort de neige',
      'snowballs': 'Boules de neige',
      'icicles': 'Glaçons',
      'snowy_tree': 'Sapin enneigé',
      'snow_shovel': 'Pelle à neige',
      'fireplace': 'Cheminée',
      'arctic_fox': 'Renard polaire',
      'snowy_owl': 'Harfang des neiges',
      'reindeer': 'Renne',
      'husky': 'Chiot husky',
      'sleigh': 'Traîneau',
      'candy_cane': 'Sucre d\'orge',
      'snow_boots': 'Bottes de neige',
      'bobble_hat': 'Bonnet à pompon',
      'ski_lift': 'Télécabine',
      'snowplow': 'Chasse-neige',
      'snowmobile': 'Motoneige',
      'frosty_window': 'Fenêtre givrée',
      'winter_cabin': 'Chalet enneigé',
      'arctic_hare': 'Lapin des neiges',
      'snow_leopard': 'Panthère des neiges',
      'ice_castle': 'Château de glace',
      'thermos': 'Thermos',
      'wreath': 'Couronne d\'hiver',
      'camp_tent': 'Tente',
      'campfire': 'Feu de camp',
      'lantern': 'Lanterne',
      'compass': 'Boussole',
      'hiking_backpack': 'Sac à dos',
      'binoculars': 'Jumelles',
      'trail_map': 'Carte de randonnée',
      'flashlight': 'Lampe de poche',
      'sleeping_bag': 'Sac de couchage',
      'smores': 'S\'mores',
      'kayak': 'Kayak',
      'fishing_rod': 'Canne à pêche',
      'canteen': 'Gourde de camping',
      'camp_chair': 'Chaise de camping',
      'hiking_boot': 'Chaussure de randonnée',
      'log_pile': 'Tas de bûches',
      'trail_sign': 'Panneau de sentier',
      'camper_van': 'Camping-car',
      'picnic_table': 'Table de pique-nique',
      'bird_nest': 'Nid d\'oiseau',
      'firefly_jar': 'Bocal de lucioles',
      'hammock': 'Hamac',
      'camp_kettle': 'Bouilloire de camp',
      'rope_bridge': 'Pont de corde',
      'waterfall': 'Cascade',
      'telescope': 'Télescope',
      'walking_stick': 'Bâton de marche',
      'tree_stump': 'Souche d\'arbre',
      'life_jacket': 'Gilet de sauvetage',
      'raft': 'Radeau',
      'shape_circle': 'Cercle',
      'shape_square': 'Carré',
      'shape_triangle': 'Triangle',
      'shape_rectangle': 'Rectangle',
      'shape_oval': 'Ovale',
      'shape_diamond': 'Losange',
      'shape_heart': 'Cœur',
      'shape_star': 'Étoile',
      'shape_hexagon': 'Hexagone',
      'shape_pentagon': 'Pentagone',
      'shape_octagon': 'Octogone',
      'shape_crescent': 'Croissant de lune',
      'shape_plus': 'Plus',
      'shape_arrow': 'Flèche',
      'shape_semicircle': 'Demi-cercle',
      'shape_trapezoid': 'Trapèze',
      'checkerboard': 'Damier',
      'polka_dots': 'Pois',
      'zigzag': 'Zigzag',
      'mandala_flower': 'Motif de fleur',
      'mandala_star': 'Motif d\'étoile',
      'bullseye': 'Cible',
      'quilt': 'Courtepointe',
      'stained_glass': 'Vitrail',
      'honeycomb': 'Nid d\'abeilles',
      'wave_pattern': 'Lignes ondulées',
      'kaleidoscope': 'Kaléidoscope',
      'tangram_cat': 'Chat en formes',
      'shape_robot': 'Robot en formes',
      'shape_house': 'Maison en formes',
      'one_eyed_monster': 'Monstre à un œil',
      'furry_monster': 'Monstre poilu',
      'horned_monster': 'Monstre à cornes',
      'blob_monster': 'Monstre gélatine',
      'tall_monster': 'Grand monstre',
      'tentacle_monster': 'Monstre gigoteur',
      'spotty_monster': 'Monstre à taches',
      'three_eyed_monster': 'Monstre à trois yeux',
      'winged_monster': 'Monstre volant',
      'fluffy_monster': 'Monstre tout doux',
      'square_monster': 'Monstre carré',
      'ghost_friend': 'Gentil fantôme',
      'slime_monster': 'Monstre gluant',
      'toothy_monster': 'Monstre à dents',
      'sock_monster': 'Marionnette chaussette',
      'robot_classic': 'Robot',
      'robot_round': 'Robot rond',
      'robot_tall': 'Grand robot',
      'robot_wheels': 'Robot à roues',
      'robot_dog': 'Chien robot',
      'robot_cat': 'Chat robot',
      'robot_arm': 'Bras robot',
      'robot_tracks': 'Robot pelleteuse',
      'robot_propeller': 'Robot volant',
      'robot_bug': 'Coccinelle robot',
      'robot_baby': 'Bébé robot',
      'robot_chef': 'Robot cuisinier',
      'robot_rocket': 'Robot fusée',
      'robot_music': 'Robot musicien',
      'robot_fish': 'Poisson robot',
      'rocket_ship': 'Fusée',
      'space_shuttle': 'Navette spatiale',
      'space_station': 'Station spatiale',
      'moon_rover': 'Rover lunaire',
      'lunar_lander': 'Module lunaire',
      'saturn': 'Saturne',
      'jupiter': 'Jupiter',
      'mars': 'Mars',
      'neptune': 'Neptune',
      'shooting_star': 'Étoile filante',
      'constellation': 'Constellation',
      'space_helmet': 'Casque spatial',
      'rocket_launch': 'Décollage de fusée',
      'space_dog': 'Chiot de l\'espace',
      'asteroid': 'Rocher spatial',
      'galaxy': 'Galaxie',
      'solar_system': 'Système solaire',
      'moon_base': 'Base lunaire',
      'space_probe': 'Sonde spatiale',
      'jetpack': 'Réacteur dorsal',
      'space_capsule': 'Capsule spatiale',
      'meteor_shower': 'Pluie d\'étoiles filantes',
      'space_suit': 'Combinaison spatiale',
      'radio_telescope': 'Antenne radio',
      'crescent_moon': 'Lune endormie',
      'space_cat': 'Chaton de l\'espace',
      'mission_patch': 'Écusson spatial',
      'porthole': 'Hublot spatial',
      'alien_planet': 'Planète extraterrestre',
      'moon_flag': 'Drapeau sur la Lune',
      'lion_cub': 'Lionceau',
      'tiger_cub': 'Bébé tigre',
      'bear_cub': 'Ourson',
      'fox_cub': 'Renardeau',
      'baby_panda': 'Bébé panda',
      'baby_koala': 'Bébé koala',
      'baby_elephant': 'Éléphanteau',
      'baby_giraffe': 'Girafon',
      'baby_zebra': 'Bébé zèbre',
      'baby_hippo': 'Bébé hippopotame',
      'baby_rhino': 'Bébé rhinocéros',
      'baby_monkey': 'Bébé singe',
      'baby_sloth': 'Bébé paresseux',
      'joey': 'Bébé kangourou',
      'fawn': 'Faon',
      'foal': 'Poulain',
      'bunny': 'Lapereau',
      'duckling': 'Caneton',
      'gosling': 'Oison',
      'owlet': 'Bébé chouette',
      'baby_penguin': 'Bébé manchot',
      'seal_pup': 'Bébé phoque',
      'baby_whale': 'Baleineau',
      'baby_dolphin': 'Bébé dauphin',
      'baby_turtle': 'Bébé tortue',
      'baby_otter': 'Bébé loutre',
      'baby_hedgehog': 'Bébé hérisson',
      'baby_llama': 'Bébé lama',
      'baby_goat': 'Chevreau',
      'wolf_pup': 'Louveteau',
      'firefighter_helmet': 'Casque de pompier',
      'fire_hydrant': 'Bouche d\'incendie',
      'fire_extinguisher': 'Extincteur',
      'police_hat': 'Casquette de police',
      'police_badge': 'Insigne de police',
      'police_motorbike': 'Moto de police',
      'doctor_bag': 'Sacoche de docteur',
      'stethoscope': 'Stéthoscope',
      'first_aid_kit': 'Trousse de secours',
      'bandage': 'Pansement',
      'wheelchair': 'Fauteuil roulant',
      'chef_hat': 'Toque de chef',
      'mail_bag': 'Sacoche de facteur',
      'envelope': 'Lettre',
      'post_box': 'Boîte aux lettres',
      'mail_van': 'Camionnette de la poste',
      'pilot_cap': 'Casquette de pilote',
      'lifeguard_tower': 'Poste de maître-nageur',
      'rescue_boat': 'Bateau de sauvetage',
      'rescue_helicopter': 'Hélicoptère de secours',
      'traffic_light': 'Feu tricolore',
      'lollipop_sign': 'Panneau de passage',
      'recycling_bin': 'Bac de recyclage',
      'street_sweeper': 'Balayeuse',
      'barber_pole': 'Enseigne de barbier',
      'pet_carrier': 'Caisse de transport',
      'dentist_chair': 'Fauteuil de dentiste',
      'postal_stamp': 'Timbre',
      'walkie_talkie': 'Talkie-walkie',
      'book_cart': 'Chariot à livres',
      'crane': 'Grue',
      'bulldozer': 'Bulldozer',
      'dump_truck': 'Camion-benne',
      'road_roller': 'Rouleau compresseur',
      'forklift': 'Chariot élévateur',
      'cherry_picker': 'Nacelle',
      'wrecking_ball': 'Boule de démolition',
      'hard_hat': 'Casque de chantier',
      'traffic_cone': 'Cône de chantier',
      'toolbox': 'Boîte à outils',
      'hammer': 'Marteau',
      'saw': 'Scie',
      'screwdriver': 'Tournevis',
      'wrench': 'Clé plate',
      'pliers': 'Pince',
      'drill': 'Perceuse',
      'paint_roller': 'Rouleau à peinture',
      'paint_tin': 'Pot de peinture',
      'ladder': 'Échelle',
      'bricks': 'Briques',
      'brick_wall': 'Mur de briques',
      'tape_measure': 'Mètre ruban',
      'spirit_level': 'Niveau à bulle',
      'nuts_bolts': 'Écrous et boulons',
      'safety_vest': 'Gilet de sécurité',
      'work_boots': 'Chaussures de chantier',
      'roadwork_sign': 'Panneau de travaux',
      'barrier': 'Barrière',
      'scaffold': 'Échafaudage',
      'jackhammer': 'Marteau-piqueur',
      'badger': 'Blaireau',
      'chipmunk': 'Tamia',
      'mole': 'Taupe',
      'porcupine': 'Porc-épic',
      'bat': 'Chauve-souris',
      'dormouse': 'Loir',
      'lynx': 'Lynx',
      'brown_hare': 'Lièvre',
      'robin': 'Rouge-gorge',
      'blue_jay': 'Geai bleu',
      'pine_marten': 'Martre',
      'stag_beetle': 'Lucane',
      'wild_boar': 'Sanglier',
      'opossum': 'Opossum',
      'tree_hole': 'Hibou dans l\'arbre',
      'pinecone': 'Pomme de pin',
      'maple_leaf': 'Feuille d\'érable',
      'oak_tree': 'Chêne',
      'birch_tree': 'Bouleau',
      'fern': 'Fougère',
      'berry_bush': 'Buisson de baies',
      'toadstools': 'Champignons',
      'hollow_log': 'Tronc creux',
      'spider_web': 'Toile d\'araignée',
      'hazelnuts': 'Noisettes',
      'leaf_pile': 'Tas de feuilles',
      'forest_stream': 'Ruisseau de la forêt',
      'woodland_cottage': 'Maisonnette des bois',
      'rabbit_burrow': 'Terrier de lapin',
      'autumn_tree': 'Arbre d\'automne',
      'chameleon': 'Caméléon',
      'tree_frog': 'Rainette',
      'orangutan': 'Orang-outan',
      'lemur': 'Lémurien',
      'tapir': 'Tapir',
      'macaw': 'Ara',
      'okapi': 'Okapi',
      'anteater': 'Fourmilier',
      'armadillo': 'Tatou',
      'iguana': 'Iguane',
      'capybara': 'Capybara',
      'gecko': 'Gecko',
      'jaguar': 'Jaguar',
      'red_panda': 'Panda roux',
      'hornbill': 'Calao',
      'cockatoo': 'Cacatoès',
      'tamarin': 'Tamarin',
      'kinkajou': 'Kinkajou',
      'pangolin': 'Pangolin',
      'jungle_butterfly': 'Papillon bleu',
      'leafcutter_ants': 'Fourmis coupe-feuilles',
      'hibiscus': 'Hibiscus',
      'orchid': 'Orchidée',
      'monstera_leaf': 'Feuille géante',
      'jungle_vines': 'Lianes de la jungle',
      'bromeliad': 'Broméliacée',
      'cacao_pod': 'Cabosse de cacao',
      'giant_waterlily': 'Nénuphar géant',
      'explorer_hat': 'Chapeau d\'explorateur',
      'jungle_river': 'Rivière de la jungle',
      'seesaw': 'Bascule',
      'sandbox': 'Bac à sable',
      'monkey_bars': 'Échelle horizontale',
      'merry_go_round': 'Tourniquet',
      'spring_rider': 'Jeu à ressort',
      'climbing_frame': 'Cage à grimper',
      'tire_swing': 'Balançoire pneu',
      'spiral_slide': 'Toboggan en spirale',
      'park_bench': 'Banc public',
      'duck_pond': 'Mare aux canards',
      'park_gate': 'Portail du parc',
      'lamp_post': 'Lampadaire',
      'bubble_wand': 'Bulles de savon',
      'tricycle': 'Tricycle',
      'wagon': 'Chariot',
      'stroller': 'Landau',
      'dog_walk': 'Promenade du chien',
      'trampoline': 'Trampoline',
      'playhouse': 'Cabane de jeu',
      'zip_line': 'Tyrolienne',
      'drinking_fountain': 'Fontaine à eau',
      'picnic_blanket': 'Couverture de pique-nique',
      'hopscotch': 'Marelle',
      'toy_sailboat': 'Voilier miniature',
      'birdbath': 'Bain d\'oiseaux',
      'flower_bed': 'Parterre de fleurs',
      'basket_swing': 'Balançoire nid',
      'rope_net': 'Filet d\'escalade',
      'balance_beam': 'Poutre d\'équilibre',
      'play_tunnel': 'Tunnel de jeu',
      'rolling_pin': 'Rouleau à pâtisserie',
      'whisk': 'Fouet',
      'mixing_bowl': 'Saladier',
      'frying_pan': 'Poêle',
      'spatula': 'Spatule',
      'oven_mitt': 'Gant de cuisine',
      'cutting_board': 'Planche à découper',
      'measuring_cup': 'Verre doseur',
      'egg_timer': 'Sablier',
      'salt_pepper': 'Sel et poivre',
      'cheese_grater': 'Râpe à fromage',
      'ladle': 'Louche',
      'colander': 'Passoire',
      'bread_loaf': 'Pain',
      'baguette': 'Baguette',
      'bagel': 'Bagel',
      'cinnamon_roll': 'Roulé à la cannelle',
      'cake_stand': 'Présentoir à gâteau',
      'layer_cake': 'Gâteau à étages',
      'cookie_cutters': 'Emporte-pièces',
      'piping_bag': 'Poche à douille',
      'egg_carton': 'Boîte à œufs',
      'milk_carton': 'Brique de lait',
      'flour_sack': 'Sac de farine',
      'butter_dish': 'Beurrier',
      'jam_jar': 'Pot de confiture',
      'sugar_bowl': 'Sucrier',
      'stand_mixer': 'Robot pâtissier',
      'kitchen_scale': 'Balance de cuisine',
      'baking_tray': 'Plaque de cuisson',
      'clown': 'Clown joyeux',
      'juggler': 'Jongleur',
      'acrobat': 'Acrobate',
      'unicycle': 'Monocycle',
      'trapeze': 'Trapèze',
      'tightrope': 'Funambule',
      'stilts': 'Échassier',
      'clown_car': 'Voiture de clown',
      'clown_shoes': 'Chaussures de clown',
      'ringmaster_hat': 'Chapeau haut-de-forme',
      'circus_cannon': 'Canon de cirque',
      'strongman_weights': 'Gros haltères',
      'juggling_balls': 'Balles de jonglage',
      'juggling_pins': 'Massues de jonglage',
      'spinning_plates': 'Assiettes tournantes',
      'balance_ball': 'Ballon étoilé',
      'ring_toss': 'Lancer d\'anneaux',
      'hook_a_duck': 'Pêche aux canards',
      'high_striker': 'Test de force',
      'helter_skelter': 'Toboggan de fête',
      'bumper_car': 'Auto tamponneuse',
      'teacup_ride': 'Tasses tournantes',
      'candy_apple': 'Pomme d\'amour',
      'ticket_booth': 'Guichet',
      'circus_train': 'Train du cirque',
      'spotlight': 'Projecteur',
      'bass_drum': 'Grosse caisse',
      'prize_teddy': 'Nounours gagné',
      'fun_house': 'Maison du rire',
      'swing_boat': 'Bateau balançoire',
      'happy_face': 'Joyeux',
      'sad_face': 'Triste',
      'grumpy_face': 'Grognon',
      'surprised_face': 'Surpris',
      'sleepy_face': 'Endormi',
      'silly_face': 'Rigolo',
      'laughing_face': 'Rieur',
      'loving_face': 'Amoureux',
      'shy_face': 'Timide',
      'proud_face': 'Fier',
      'worried_face': 'Inquiet',
      'excited_face': 'Excité',
      'cool_face': 'Cool',
      'winking_face': 'Clin d\'œil',
      'thinking_face': 'Pensif',
      'scared_face': 'Effrayé',
      'crying_face': 'En pleurs',
      'yawning_face': 'Qui bâille',
      'confused_face': 'Perplexe',
      'poorly_face': 'Pas bien',
      'hungry_face': 'Affamé',
      'bored_face': 'Qui s\'ennuie',
      'giggly_face': 'Gloussant',
      'calm_face': 'Calme',
      'brave_face': 'Courageux',
      'kissy_face': 'Bisou',
      'dizzy_face': 'Étourdi',
      'thankful_face': 'Reconnaissant',
      'cheeky_face': 'Coquin',
      'party_face': 'Visage de fête',
      'pirate_hat': 'Chapeau de pirate',
      'ship_wheel': 'Gouvernail',
      'spyglass': 'Longue-vue',
      'gold_coins': 'Pièces d\'or',
      'pirate_cannon': 'Canon de pirate',
      'pirate_flag': 'Drapeau de pirate',
      'rowboat': 'Barque',
      'treasure_island': 'Île au trésor',
      'pirate_captain': 'Capitaine pirate',
      'pirate_girl': 'Fille pirate',
      'pirate_boots': 'Bottes de pirate',
      'water_barrel': 'Tonneau',
      'cannonballs': 'Boulets de canon',
      'crows_nest': 'Nid-de-pie',
      'pearl_necklace': 'Collier de perles',
      'jewels': 'Bijoux',
      'sea_serpent': 'Gentil serpent de mer',
      'x_marks_spot': 'Le trésor est sous la croix',
      'pirate_cat': 'Chat pirate',
      'ship_bell': 'Cloche du navire',
      'ship_in_bottle': 'Bateau en bouteille',
      'bandana': 'Bandana',
      'treasure_bag': 'Sac de trésor',
      'shipwreck': 'Épave',
      'pier': 'Port',
      'pirate_cove': 'Crique des pirates',
      'gold_cup': 'Coupe en or',
      'mop_bucket': 'Serpillière et seau',
      'treasure_key': 'Clé du trésor',
      'ship_lantern': 'Lanterne de navire',
      'yarn_ball': 'Pelote de laine',
      'knitting': 'Tricot',
      'sewing_machine': 'Machine à coudre',
      'buttons': 'Boutons',
      'thread_spool': 'Bobine de fil',
      'paint_tube': 'Tube de peinture',
      'paint_pots': 'Pots de peinture',
      'clay_pot': 'Pot en argile',
      'origami_crane': 'Oiseau en papier',
      'paper_chain': 'Guirlande en papier',
      'bead_necklace': 'Collier de perles en bois',
      'glitter_jar': 'Pot à paillettes',
      'stencil': 'Pochoir',
      'sticker_sheet': 'Planche d\'autocollants',
      'pom_poms': 'Pompons',
      'felt_pens': 'Feutres',
      'pottery_wheel': 'Tour de potier',
      'paper_bag_puppet': 'Marionnette en sac',
      'handprint': 'Empreinte de main',
      'rainbow_painting': 'Peinture arc-en-ciel',
      'sketchbook': 'Carnet de croquis',
      'craft_box': 'Boîte de bricolage',
      'paper_crown': 'Couronne en papier',
      'tissue_flower': 'Fleur en papier de soie',
      'pencil_pot': 'Pot à crayons',
      'chalk_sticks': 'Craies',
      'playdough': 'Pâte à modeler',
      'weaving': 'Tissage',
      'paper_snowflake': 'Flocon en papier',
      'tape_roll': 'Ruban adhésif',
      'shopping_cart': 'Chariot de courses',
      'shopping_basket': 'Panier de courses',
      'cash_register': 'Caisse enregistreuse',
      'market_stall': 'Étal de marché',
      'fruit_crate': 'Cageot de fruits',
      'price_tag': 'Étiquette de prix',
      'shopping_bag': 'Sac de courses',
      'piggy_bank': 'Tirelire',
      'coin_purse': 'Porte-monnaie',
      'toy_shop': 'Magasin de jouets',
      'flower_shop': 'Fleuriste',
      'vending_machine': 'Distributeur',
      'gumball_machine': 'Distributeur de chewing-gums',
      'cereal_box': 'Boîte de céréales',
      'juice_bottle': 'Bouteille de jus',
      'cheese_wheel': 'Fromage',
      'tin_cans': 'Boîtes de conserve',
      'freezer_chest': 'Congélateur à glaces',
      'balloon_stall': 'Marchand de ballons',
      'sweet_shop': 'Confiserie',
      'delivery_bike': 'Vélo de livraison',
      'parcel': 'Colis',
      'veg_box': 'Panier de légumes',
      'clothes_rail': 'Portant à vêtements',
      'hat_stand': 'Porte-chapeaux',
      'shop_bell': 'Clochette de magasin',
      'bread_basket': 'Corbeille à pain',
      'pizza_box': 'Boîte à pizza',
      'popcorn_machine': 'Machine à pop-corn',
      'shoe_box': 'Boîte à chaussures',
      'tadpole': 'Têtard',
      'newt': 'Triton',
      'toad': 'Crapaud',
      'heron': 'Héron',
      'kingfisher': 'Martin-pêcheur',
      'moorhen': 'Poule d\'eau',
      'koi': 'Carpe koï',
      'goldfish': 'Poisson rouge',
      'frogspawn': 'Œufs de grenouille',
      'river_otter': 'Loutre',
      'water_vole': 'Campagnol aquatique',
      'crayfish': 'Écrevisse',
      'trout': 'Truite',
      'salmon': 'Saumon sauteur',
      'pond_snail': 'Escargot d\'eau',
      'damselfly': 'Demoiselle',
      'pond_skater': 'Gerris',
      'bulrushes': 'Massettes',
      'water_lily': 'Nénuphar',
      'duck_family': 'Famille canard',
      'stepping_stones': 'Pierres de gué',
      'wooden_bridge': 'Pont en bois',
      'pond_net': 'Épuisette',
      'water_wheel': 'Roue à aubes',
      'river_rocks': 'Rochers de la rivière',
      'paper_boat': 'Bateau en papier',
      'rain_ripples': 'Pluie sur la mare',
      'willow_tree': 'Saule pleureur',
      'beaver_dam': 'Barrage de castor',
      'river_bear': 'Ours à la rivière',
      'suitcase': 'Valise',
      'passport': 'Passeport',
      'postcard': 'Carte postale',
      'world_map': 'Carte du monde',
      'travel_pillow': 'Coussin de voyage',
      'luggage_tag': 'Étiquette de bagage',
      'control_tower': 'Tour de contrôle',
      'cruise_ship': 'Bateau de croisière',
      'hotel': 'Hôtel',
      'luggage_trolley': 'Chariot à bagages',
      'jumbo_jet': 'Gros avion',
      'seaplane': 'Hydravion',
      'map_pin': 'Repère sur la carte',
      'roof_box_car': 'Voiture de vacances',
      'caravan': 'Caravane',
      'double_decker_bus': 'Bus à impériale',
      'tuk_tuk': 'Tuk-tuk',
      'gondola': 'Gondole',
      'eiffel_tower': 'Tour Eiffel',
      'taj_mahal': 'Taj Mahal',
      'leaning_tower': 'Tour penchée',
      'pagoda': 'Pagode',
      'great_wall': 'Grande Muraille',
      'opera_house': 'Opéra',
      'colosseum': 'Colisée',
      'night_train': 'Train de nuit',
      'travel_journal': 'Carnet de voyage',
      'mountain_train': 'Train de montagne',
      'ferry': 'Ferry',
      'balloon_festival': 'Festival de montgolfières',
      'letter_a': 'A comme Apple (pomme)',
      'letter_b': 'B comme Butterfly (papillon)',
      'letter_c': 'C comme Cat (chat)',
      'letter_d': 'D comme Dog (chien)',
      'letter_e': 'E comme Elephant (éléphant)',
      'letter_f': 'F comme Frog (grenouille)',
      'letter_g': 'G comme Giraffe (girafe)',
      'letter_h': 'H comme House (maison)',
      'letter_i': 'I comme Ice Cream (glace)',
      'letter_j': 'J comme Jellyfish (méduse)',
      'letter_k': 'K comme Kite (cerf-volant)',
      'letter_l': 'L comme Lion',
      'letter_m': 'M comme Moon (lune)',
      'letter_n': 'N comme Narwhal (narval)',
      'letter_o': 'O comme Owl (hibou)',
      'letter_p': 'P comme Penguin (pingouin)',
      'letter_q': 'Q comme Quilt (courtepointe)',
      'letter_r': 'R comme Rabbit (lapin)',
      'letter_s': 'S comme Sun (soleil)',
      'letter_t': 'T comme Tiger (tigre)',
      'letter_u': 'U comme Unicorn (licorne)',
      'letter_v': 'V comme Violin (violon)',
      'letter_w': 'W comme Whale (baleine)',
      'letter_x': 'X comme Xylophone (xylophone)',
      'letter_y': 'Y comme Yarn (pelote de laine)',
      'letter_z': 'Z comme Zebra (zèbre)',
      'alphabet_train': 'Train de l\'alphabet',
      'letter_magnets': 'Lettres aimantées',
      'abc_book': 'Abécédaire',
      'letter_blocks': 'Cubes de lettres',
      'number_0': 'Zéro (0)',
      'number_1': 'Un (1)',
      'number_2': 'Deux (2)',
      'number_3': 'Trois (3)',
      'number_4': 'Quatre (4)',
      'number_5': 'Cinq (5)',
      'number_6': 'Six (6)',
      'number_7': 'Sept (7)',
      'number_8': 'Huit (8)',
      'number_9': 'Neuf (9)',
      'number_10': 'Dix (10)',
      'number_11': 'Onze (11)',
      'number_12': 'Douze (12)',
      'number_13': 'Treize (13)',
      'number_14': 'Quatorze (14)',
      'number_15': 'Quinze (15)',
      'number_16': 'Seize (16)',
      'number_17': 'Dix-sept (17)',
      'number_18': 'Dix-huit (18)',
      'number_19': 'Dix-neuf (19)',
      'number_20': 'Vingt (20)',
      'number_train': 'Train des chiffres',
      'ten_frame': 'Grille de dix',
      'number_cake': 'Gâteau chiffre',
      'counting_bears': 'Oursons à compter',
      'number_rocket': 'Fusée du compte à rebours',
      'number_line': 'Ligne des nombres',
      'tally_marks': 'Bâtons de comptage',
      'number_house': 'Maison des chiffres',
      'number_balloons': 'Ballons chiffres',
      'test_tubes': 'Éprouvettes',
      'horseshoe_magnet': 'Aimant',
      'lab_coat': 'Blouse de labo',
      'safety_goggles': 'Lunettes de protection',
      'baking_soda_volcano': 'Volcan pétillant',
      'prism_rainbow': 'Prisme arc-en-ciel',
      'atom_model': 'Modèle d\'atome',
      'bean_jar': 'Haricot qui pousse',
      'light_bulb': 'Ampoule',
      'battery': 'Pile',
      'crystal_geode': 'Géode de cristal',
      'rock_collection': 'Collection de cailloux',
      'bug_hotel': 'Hôtel à insectes',
      'funnel': 'Entonnoir',
      'petri_dish': 'Boîte de Petri',
      'weather_station': 'Station météo',
      'solar_panel': 'Panneau solaire',
      'wind_turbine': 'Éolienne',
      'balance_scales': 'Balance',
      'bubbling_flask': 'Fiole qui bouillonne',
      'gears': 'Engrenages',
      'pulley': 'Poulie',
      'bottle_rocket': 'Fusée bouteille',
      'water_cycle': 'Cycle de l\'eau',
      'sundial': 'Cadran solaire',
      'young_scientist': 'Jeune scientifique',
      'circuit': 'Circuit simple',
      'slime_jar': 'Pot de slime',
      'pipette': 'Pipette',
      'chemistry_set': 'Kit de chimie',
      'steam_engine': 'Locomotive à vapeur',
      'bullet_train': 'Train à grande vitesse',
      'freight_train': 'Train de marchandises',
      'train_carriage': 'Wagon de voyageurs',
      'station_platform': 'Quai de gare',
      'railway_signal': 'Signal ferroviaire',
      'level_crossing': 'Passage à niveau',
      'station_clock': 'Horloge de gare',
      'conductor_cap': 'Casquette de conducteur',
      'railway_bridge': 'Pont ferroviaire',
      'train_tunnel': 'Tunnel',
      'monorail': 'Monorail',
      'funicular': 'Funiculaire',
      'sleeper_train': 'Wagon-lit',
      'dining_car': 'Wagon-restaurant',
      'guards_van': 'Fourgon de queue',
      'water_tower': 'Château d\'eau',
      'ticket_office': 'Guichet',
      'model_railway': 'Train miniature',
      'diesel_train': 'Train diesel',
      'train_whistle': 'Sifflet de train',
      'luggage_cart': 'Chariot à bagages',
      'snow_train': 'Train chasse-neige',
      'handcar': 'Draisine',
      'departure_board': 'Tableau des départs',
      'roundhouse': 'Dépôt de locomotives',
      'mail_train': 'Train postal',
      'train_ticket': 'Billet de train',
      'train_driver': 'Conducteur de train',
      'toy_train_engine': 'Train joyeux',
      'phoenix': 'Phénix',
      'griffin': 'Griffon',
      'gnome_friend': 'Ami lutin',
      'friendly_yeti': 'Yéti gentil',
      'forest_elf': 'Elfe de la forêt',
      'pixie': 'Lutine',
      'baby_dragon': 'Bébé dragon',
      'unicorn_foal': 'Bébé licorne',
      'jackalope': 'Lièvre à bois',
      'cloud_whale': 'Baleine du ciel',
      'rainbow_snail': 'Escargot arc-en-ciel',
      'moon_cat': 'Chat de la lune',
      'winged_kitten': 'Chaton ailé',
      'tooth_fairy': 'Fée des dents',
      'merpup': 'Chiot sirène',
      'dragon_egg': 'Œuf de dragon',
      'sea_pony': 'Poney des mers',
      'flying_pig': 'Cochon volant',
      'mushroom_sprite': 'Lutin champignon',
      'lake_monster': 'Gentil monstre du lac',
      'friendly_giant': 'Gentil géant',
      'wizard_owl': 'Hibou magicien',
      'centaur': 'Centaure',
      'cloud_sheep': 'Mouton nuage',
      'baby_kraken': 'Bébé kraken',
      'star_bunny': 'Lapin des étoiles',
      'fairy_ring': 'Rond de fées',
      'sleeping_dragon': 'Dragon endormi',
      'gnome_home': 'Maison de lutin',
      'dragon_rider': 'Balade à dos de dragon',
      'tugboat': 'Remorqueur',
      'fishing_boat': 'Bateau de pêche',
      'houseboat': 'Péniche habitable',
      'paddle_steamer': 'Bateau à aubes',
      'catamaran': 'Catamaran',
      'hovercraft': 'Aéroglisseur',
      'speedboat': 'Hors-bord',
      'junk_boat': 'Jonque',
      'narrowboat': 'Bateau de canal',
      'icebreaker': 'Brise-glace',
      'container_ship': 'Porte-conteneurs',
      'dinghy': 'Petit canot',
      'yacht': 'Yacht',
      'jet_ski': 'Jet-ski',
      'fireboat': 'Bateau-pompe',
      'tall_ship': 'Grand voilier',
      'barge': 'Barge fluviale',
      'coracle': 'Coracle',
      'dragon_boat': 'Bateau-dragon',
      'dhow': 'Boutre',
      'outrigger_canoe': 'Pirogue à balancier',
      'glass_bottom_boat': 'Bateau à fond de verre',
      'swan_pedalo': 'Pédalo cygne',
      'bumper_boat': 'Bateau tamponneur',
      'lifeboat': 'Canot de sauvetage',
      'research_ship': 'Navire scientifique',
      'marina': 'Marina',
      'sailor_kid': 'Petit matelot',
      'canal_lock': 'Écluse',
      'bath_toy_boat': 'Bateau de bain',
      'tablet': 'Tablette',
      'laptop': 'Ordinateur portable',
      'smartphone': 'Téléphone',
      'game_controller': 'Manette de jeu',
      'smart_watch': 'Montre connectée',
      'drone': 'Drone',
      'printer': 'Imprimante',
      'smart_speaker': 'Enceinte connectée',
      'desktop_computer': 'Ordinateur',
      'computer_mouse': 'Souris d\'ordinateur',
      'usb_stick': 'Clé USB',
      'phone_charger': 'Chargeur',
      'earbuds': 'Écouteurs',
      'vr_headset': 'Casque de réalité virtuelle',
      'video_camera': 'Caméra',
      'robot_vacuum': 'Robot aspirateur',
      'e_reader': 'Liseuse',
      'webcam': 'Webcam',
      'game_console': 'Console de jeux',
      'handheld_game': 'Console portable',
      'tv_remote': 'Télécommande',
      'joystick': 'Joystick',
      'satellite_dish': 'Antenne parabolique',
      'power_bank': 'Batterie externe',
      'coding_bot': 'Robot codeur',
      'printer_3d': 'Imprimante 3D',
      'projector': 'Projecteur',
      'arcade_machine': 'Borne d\'arcade',
      'wifi_router': 'Box wifi',
      'stylus_pen': 'Tablette à dessin',
      'farmer': 'Fermier',
      'farmhouse': 'Ferme',
      'milk_churn': 'Bidon à lait',
      'apple_orchard': 'Verger de pommiers',
      'pumpkin_patch': 'Champ de citrouilles',
      'corn_field': 'Champ de maïs',
      'vegetable_patch': 'Potager',
      'green_watering_can': 'Arrosoir vert',
      'egg_basket': 'Panier d\'œufs',
      'beehive_box': 'Ruches',
      'farm_gate': 'Barrière de ferme',
      'sheepdog': 'Chien de berger',
      'combine_harvester': 'Moissonneuse-batteuse',
      'grain_silo': 'Silo à grain',
      'baby_calf': 'Petit veau',
      'horse_stable': 'Écurie',
      'farm_stall': 'Étal de la ferme',
      'berry_picking': 'Cueillette de baies',
      'wheat_sheaf': 'Gerbe de blé',
      'seed_packets': 'Sachets de graines',
      'cabbage': 'Chou',
      'enormous_turnip': 'Le navet géant',
      'sheep_shearing': 'Pull en laine',
      'muddy_piglets': 'Porcelets dans la boue',
      'hay_ride': 'Balade en charrette de foin',
      'rooster_vane': 'Girouette coq',
      'cornucopia': 'Panier de récolte',
      'corn_maze': 'Labyrinthe de maïs',
      'rooster_crow': 'Coq du matin',
      'barn_owl': 'Chouette effraie',
      'hero_girl': 'Super-héroïne',
      'hero_boy': 'Super-héros',
      'flying_hero': 'Héros volant',
      'hero_dog': 'Super-chiot',
      'hero_cat': 'Super-chaton',
      'hero_mask': 'Masque de héros',
      'hero_boots': 'Bottes de héros',
      'hero_belt': 'Ceinture de héros',
      'hero_badge': 'Badge de héros',
      'hero_shield': 'Blason de héros',
      'hero_car': 'Voiture de héros',
      'hero_jet': 'Jet de héros',
      'hero_hq': 'Quartier des héros',
      'kitten_rescue': 'Sauvetage du chaton',
      'hero_team': 'Équipe de héros',
      'hero_signal': 'Signal de héros',
      'hero_bike': 'Vélo de héros',
      'hero_hamster': 'Super-hamster',
      'robot_sidekick': 'Robot acolyte',
      'power_gloves': 'Gants de héros',
      'hero_watch': 'Montre de héros',
      'hero_glider': 'Planeur de héros',
      'speedy_hero': 'Héros rapide',
      'strong_hero': 'Héros costaud',
      'hero_training': 'Entraînement de héros',
      'hero_trophy': 'Trophée de héros',
      'hero_grandma': 'Super mamie',
      'hero_baby': 'Super bébé',
      'hero_teddy': 'Super nounours',
      'hero_comic': 'BD de héros',
      'washing_hands': 'Se laver les mains',
      'brushing_teeth': 'Se brosser les dents',
      'healthy_plate': 'Assiette équilibrée',
      'fruit_bowl': 'Corbeille de fruits',
      'glass_of_water': 'Verre d\'eau',
      'morning_stretch': 'Étirements du matin',
      'tree_pose': 'Posture de l\'arbre',
      'jogging': 'Aller courir',
      'bike_ride': 'Balade à vélo',
      'swimming': 'Natation',
      'skipping': 'Corde à sauter',
      'sleeping_well': 'Bien dormir',
      'sun_safety': 'Protection solaire',
      'tissue_sneeze': 'Éternuer dans un mouchoir',
      'veggie_basket': 'Panier de légumes',
      'salad_bowl': 'Saladier',
      'smoothie': 'Smoothie aux fruits',
      'lunch_box': 'Déjeuner sain',
      'doctor_checkup': 'Visite chez le docteur',
      'happy_heart': 'Cœur heureux',
      'strong_muscles': 'Muscles forts',
      'drinking_milk': 'Verre de lait',
      'nature_walk': 'Balade dans la nature',
      'breakfast_table': 'L\'heure du petit-déjeuner',
      'jumping_jacks': 'Sauts en étoile',
      'calm_breathing': 'Respirer calmement',
      'clean_teeth_smile': 'Sourire étincelant',
      'hair_brushing': 'Se brosser les cheveux',
      'water_bottle_kid': 'Bois ton eau',
      'tidy_up': 'L\'heure du rangement',
      'meerkat': 'Suricate',
      'warthog': 'Phacochère',
      'gazelle': 'Gazelle',
      'wildebeest': 'Gnou',
      'fennec_fox': 'Fennec',
      'desert_tortoise': 'Tortue du désert',
      'oasis': 'Oasis',
      'sand_dunes': 'Dunes de sable',
      'baobab_tree': 'Baobab',
      'acacia_tree': 'Acacia',
      'termite_mound': 'Termitière',
      'jackrabbit': 'Lièvre du désert',
      'roadrunner': 'Grand géocoucou',
      'aardvark': 'Oryctérope',
      'safari_jeep': 'Jeep de safari',
      'safari_hat': 'Chapeau de safari',
      'watering_hole': 'Point d\'eau',
      'savanna_sunset': 'Coucher de soleil sur la savane',
      'prickly_pear': 'Figuier de Barbarie',
      'tumbleweed': 'Virevoltant',
      'desert_flower': 'Fleur du désert',
      'balloon_safari': 'Safari en montgolfière',
      'camel_caravan': 'Caravane de chameaux',
      'dung_beetle': 'Bousier',
      'weaver_nest': 'Nid de tisserin',
      'leopard': 'Léopard',
      'secretary_bird': 'Serpentaire',
      'mongoose': 'Mangouste',
      'buffalo': 'Buffle',
      'desert_camp': 'Campement dans le désert',
      'happy_avocado': 'Avocat joyeux',
      'sushi_roll': 'Amis sushis',
      'dumplings': 'Copains raviolis',
      'rice_ball': 'Boulette de riz',
      'pineapple_pal': 'Copain ananas',
      'kiwi_slice': 'Tranche de kiwi',
      'mango_smile': 'Mangue souriante',
      'coconut_friend': 'Ami noix de coco',
      'pea_pod_family': 'Petits pois dans la cosse',
      'bento_box': 'Boîte bento',
      'steamed_bun': 'Brioche vapeur',
      'pudding_cup': 'Flan tremblotant',
      'macaron_stack': 'Tour de macarons',
      'fruit_kebab': 'Brochette de fruits',
      'berry_tart': 'Tarte aux fruits rouges',
      'boba_tea': 'Thé aux perles',
      'cherry_twins': 'Cerises jumelles',
      'fries_box': 'Frites joyeuses',
      'mochi_trio': 'Copains mochis',
      'boiled_egg': 'Copain l\'œuf',
      'blueberry_bunch': 'Bande de myrtilles',
      'spring_roll': 'Rouleaux de printemps',
      'tofu_cube': 'Cube de tofu',
      'happy_burrito': 'Burrito joyeux',
      'yogurt_pot': 'Pot de yaourt',
      'pepper_pals': 'Copains poivrons',
      'happy_radish': 'Radis joyeux',
      'fortune_cookie': 'Biscuit chinois',
      'jelly_beans': 'Bocal de bonbons',
      'dragon_fruit': 'Fruit du dragon',
      'ballerina': 'Ballerine',
      'tap_dancer': 'Danseuse de claquettes',
      'hip_hop_dancer': 'Danseur de rue',
      'theatre_masks': 'Masques de théâtre',
      'stage_lights': 'Projecteurs de scène',
      'karaoke': 'Star de la chanson',
      'show_ticket': 'Billet de spectacle',
      'magician': 'Magicien',
      'marionette': 'Marionnette',
      'costume_trunk': 'Malle à déguisements',
      'tap_shoes': 'Chaussures de claquettes',
      'disco_dancer': 'Danseur disco',
      'ribbon_dancer': 'Danseuse au ruban',
      'cheerleader': 'Pom-pom girl',
      'dance_studio': 'Studio de danse',
      'theatre_seats': 'Fauteuils de théâtre',
      'curtain_call': 'Le salut final',
      'folk_dancers': 'Ronde dansante',
      'ice_dancer': 'Danseuse sur glace',
      'breakdancer': 'Breakdanceur',
      'dance_mat': 'Tapis de danse',
      'music_speaker': 'Enceinte de fête',
      'dressing_room': 'Miroir de loge',
      'talent_show': 'Spectacle de talents',
      'lion_dance': 'Danse du lion',
      'conga_line': 'Danse de fête',
      'tambourine_dancer': 'Danse au tambourin',
      'microphone_star': 'Star qui brille',
      'marching_drummer': 'Tambour de défilé',
      'shadow_puppets': 'Ombres chinoises',
      'sparrow': 'Moineau',
      'blue_tit': 'Mésange bleue',
      'cardinal': 'Cardinal rouge',
      'goldfinch': 'Chardonneret',
      'bluebird': 'Merlebleu',
      'kookaburra': 'Kookaburra',
      'pelican': 'Pélican',
      'magpie': 'Pie',
      'wren': 'Roitelet',
      'budgie': 'Perruche',
      'lovebirds': 'Inséparables',
      'cockatiel': 'Calopsitte',
      'canary': 'Canari',
      'dove': 'Colombe',
      'swallow': 'Hirondelle',
      'pheasant': 'Faisan',
      'quail': 'Caille',
      'emu': 'Émeu',
      'scarlet_ibis': 'Ibis rouge',
      'hoopoe': 'Huppe',
      'bee_eater': 'Guêpier',
      'oriole': 'Loriot',
      'albatross': 'Albatros',
      'blackbird': 'Merle',
      'starling': 'Étourneau',
      'mandarin_duck': 'Canard mandarin',
      'lyrebird': 'Oiseau-lyre',
      'dancing_crane': 'Grue qui danse',
      'bird_feeder': 'Mangeoire',
      'birdwatching': 'Observer les oiseaux',
      'electric_car': 'Voiture électrique',
      'charging_station': 'Borne de recharge',
      'car_wash': 'Lavage auto',
      'garage_workshop': 'Garage auto',
      'parking_lot': 'Parking',
      'roundabout': 'Rond-point',
      'zebra_crossing': 'Passage piéton',
      'stop_sign': 'Panneaux de signalisation',
      'toll_booth': 'Péage',
      'highway': 'Autoroute',
      'mountain_road': 'Route de montagne',
      'convertible': 'Cabriolet',
      'limousine': 'Longue limousine',
      'pickup_truck': 'Pick-up',
      'car_transporter': 'Camion porte-voitures',
      'concrete_truck': 'Bétonnière',
      'recycling_truck': 'Camion de recyclage',
      'go_kart': 'Kart',
      'monster_truck': 'Monster truck',
      'vintage_car': 'Voiture d\'époque',
      'sports_car': 'Voiture de sport',
      'steering_wheel': 'Volant',
      'toy_car_track': 'Circuit de petites voitures',
      'road_trip': 'Voyage en voiture',
      'drive_in_movie': 'Cinéma en plein air',
      'bike_lane': 'Piste cyclable',
      'petrol_pump': 'Pompe à essence',
      'tyre_change': 'Changer un pneu',
      'car_dashboard': 'Tableau de bord',
      'minibus': 'Minibus',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String categoryName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flowers_garden': 'Fleurs et jardin',
      'pets_farm': 'Animaux de la ferme',
      'wild_animals': 'Animaux sauvages',
      'birds_insects': 'Oiseaux et insectes',
      'underwater_world': 'Monde sous-marin',
      'vehicles': 'Véhicules',
      'buildings_places': 'Bâtiments et lieux',
      'fruits_vegetables': 'Fruits et légumes',
      'sky_weather': 'Ciel et météo',
      'toys_imagination': 'Jouets et imagination',
      'food_treats': 'Bonnes gourmandises',
      'dino_world': 'Monde des dinos',
      'music_time': 'L\'heure de la musique',
      'sports_games': 'Sports et jeux',
      'clothes_dressup': 'Vêtements et déguisements',
      'around_home': 'À la maison',
      'bath_bedtime': 'Bain et dodo',
      'school_time': 'L\'école',
      'beach_summer': 'Plage et été',
      'party_time': 'C\'est la fête',
      'fairy_tales': 'Contes de fées',
      'winter_fun': 'Plaisirs d\'hiver',
      'camping_outdoors': 'Camping et nature',
      'shapes_patterns': 'Formes et motifs',
      'monsters_robots': 'Monstres et robots',
      'space_adventure': 'Aventure spatiale',
      'baby_animals': 'Bébés animaux',
      'helpers_jobs': 'Métiers et héros du quotidien',
      'construction_site': 'Chantier',
      'woodland_forest': 'Amis de la forêt',
      'rainforest': 'Forêt tropicale',
      'park_playground': 'Parc et aire de jeux',
      'kitchen_baking': 'Cuisine et pâtisserie',
      'circus_fair': 'Cirque et fête foraine',
      'feelings_faces': 'Émotions et visages',
      'pirate_adventure': 'Aventure de pirates',
      'arts_crafts': 'Arts et bricolage',
      'shop_market': 'Boutiques et marché',
      'pond_river': 'Mare et rivière',
      'travel_time': 'En voyage',
      'alphabet_abc': 'Alphabet ABC',
      'numbers_123': 'Chiffres 123',
      'science_lab': 'Petits scientifiques',
      'trains_railway': 'Trains et chemins de fer',
      'magical_creatures': 'Créatures magiques',
      'boats_ships': 'Bateaux et navires',
      'tech_gadgets': 'Technologie et gadgets',
      'farm_harvest': 'Ferme et récolte',
      'little_heroes': 'Petits héros',
      'healthy_me': 'En pleine forme',
      'desert_savanna': 'Désert et savane',
      'cute_food': 'Petits amis gourmands',
      'dance_show': 'Danse et spectacle',
      'bird_friends': 'Amis à plumes',
      'cars_roads': 'Voitures et routes',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String colorName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'red': 'Rouge',
      'orange': 'Orange',
      'yellow': 'Jaune',
      'green': 'Vert',
      'light_green': 'Vert clair',
      'blue': 'Bleu',
      'sky_blue': 'Bleu ciel',
      'purple': 'Violet',
      'pink': 'Rose',
      'brown': 'Marron',
      'black': 'Noir',
      'white': 'Blanc',
      'grey': 'Gris',
      'peach': 'Pêche',
      'teal': 'Bleu canard',
      'dark_blue': 'Bleu foncé',
      'lavender': 'Lavande',
      'mint': 'Menthe',
      'lemon': 'Citron',
      'coral': 'Corail',
      'magenta': 'Magenta',
      'gold': 'Doré',
      'olive': 'Olive',
      'maroon': 'Bordeaux',
      'cream': 'Crème',
      'baby_blue': 'Bleu layette',
      'rose': 'Rose poudré',
      'sand': 'Sable',
      'forest': 'Vert forêt',
      'indigo': 'Indigo',
      'lilac': 'Lilas',
      'charcoal': 'Anthracite',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String toolName(String tool) {
    String _temp0 = intl.Intl.selectLogic(tool, {
      'pencil': 'Crayon',
      'crayon': 'Craie grasse',
      'marker': 'Feutre',
      'watercolor': 'Aquarelle',
      'eraser': 'Gomme',
      'other': 'tool',
    });
    return '$_temp0';
  }

  @override
  String brushSizeName(String size) {
    String _temp0 = intl.Intl.selectLogic(size, {
      'small': 'Petit',
      'medium': 'Moyen',
      'large': 'Grand',
      'other': 'size',
    });
    return '$_temp0';
  }

  @override
  String stickerName(String kind) {
    String _temp0 = intl.Intl.selectLogic(kind, {
      'star': 'étoile',
      'heart': 'cœur',
      'flower': 'fleur',
      'smiley': 'sourire',
      'rainbow': 'arc-en-ciel',
      'other': 'kind',
    });
    return '$_temp0';
  }
}
