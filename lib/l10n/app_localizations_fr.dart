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
