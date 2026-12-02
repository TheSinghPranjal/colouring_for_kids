// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Spanish Castilian (`es`).
class AppLocalizationsEs extends AppLocalizations {
  AppLocalizationsEs([String locale = 'es']) : super(locale);

  @override
  String get appTitle => 'Color Sprout';

  @override
  String get back => 'Atrás';

  @override
  String get cancel => 'Cancelar';

  @override
  String get yes => 'Sí';

  @override
  String get no => 'No';

  @override
  String get play => 'Jugar';

  @override
  String get keepColoring => 'Seguir coloreando';

  @override
  String keepColoringPicture(String title) {
    return 'Seguir coloreando: $title';
  }

  @override
  String get myArtwork => 'Mis dibujos';

  @override
  String get grownUps => 'Adultos';

  @override
  String get grownUpsSettings => 'Ajustes para adultos';

  @override
  String get splashSemantics => 'Color Sprout se está abriendo. Toca para saltar.';

  @override
  String get pickAPicture => 'Elige un dibujo';

  @override
  String get continueColoring => 'Continuar';

  @override
  String continuePicture(String title) {
    return 'Continuar $title';
  }

  @override
  String pictureCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count dibujos',
      one: '1 dibujo',
    );
    return '$_temp0';
  }

  @override
  String categoryCardSemantics(String title, String pictures) {
    return '$title, $pictures';
  }

  @override
  String pictureStarted(String title) {
    return '$title, empezado';
  }

  @override
  String get sayPickColor => '¡Elige un color y ponlo en el dibujo!';

  @override
  String get startAgainQuestion => '¿Empezar este dibujo de nuevo?';

  @override
  String get startAgain => 'Empezar de nuevo';

  @override
  String get keepIt => 'Guardarlo';

  @override
  String get savedSay => '¡Tu dibujo está guardado!';

  @override
  String get tryAgain => 'Reintentar';

  @override
  String get pictureCouldNotOpen => 'Lo siento, este dibujo no se pudo abrir.';

  @override
  String get undo => 'Deshacer';

  @override
  String get redo => 'Rehacer';

  @override
  String get startPictureAgain => 'Empezar el dibujo de nuevo';

  @override
  String get soundOn => 'Sonido activado';

  @override
  String get soundOff => 'Sonido desactivado';

  @override
  String get save => 'Guardar';

  @override
  String get dragColorHint => '¡Arrastra un color a una parte o al fondo!';

  @override
  String get savingPicture => 'Guardando tu dibujo…';

  @override
  String coloringPictureSemantics(String title) {
    return 'Dibujo para colorear: $title';
  }

  @override
  String get modeFill => 'Rellenar';

  @override
  String get modeDraw => 'Dibujar';

  @override
  String get modeStickers => 'Pegatinas';

  @override
  String modeSemantics(String mode) {
    return 'Modo $mode';
  }

  @override
  String get clear => 'Borrar';

  @override
  String get clearDrawing => 'Borrar el dibujo';

  @override
  String brushSemantics(String size) {
    return 'Pincel $size';
  }

  @override
  String stickerSemantics(String name) {
    return 'Pegatina de $name';
  }

  @override
  String get moreColors => 'Más colores';

  @override
  String get sharingNotAvailable => 'No se puede compartir en este dispositivo.';

  @override
  String get picture => 'Dibujo';

  @override
  String yourPictureSemantics(String title) {
    return 'Tu dibujo de $title';
  }

  @override
  String get colorAnotherPicture => 'Colorear otro dibujo';

  @override
  String get backToGallery => 'Volver a la galería';

  @override
  String get savePicture => 'Guardar dibujo';

  @override
  String get share => 'Compartir';

  @override
  String get savedToPhotos => '¡Guardado en tus fotos!';

  @override
  String get savedInMyArtwork => '¡Guardado en Mis dibujos!';

  @override
  String get keptSafeInMyArtwork => 'A salvo en Mis dibujos';

  @override
  String get saveFailed => '¡Uy! No se guardó.';

  @override
  String get savedInAppDetail => 'Puedes compartirlo desde aquí cuando quieras.';

  @override
  String get permissionDeniedDetail =>
      'El acceso a fotos está desactivado, así que el dibujo no se añadió a la galería. Un adulto puede permitirlo en Ajustes, o usa Compartir.';

  @override
  String get saveFailedDetail => 'Tu dibujo sigue aquí. Inténtalo de nuevo.';

  @override
  String get yourPicturesLiveHere => '¡Aquí vivirán tus dibujos!';

  @override
  String get startColoring => 'Empezar a colorear';

  @override
  String get throwAwayQuestion => '¿Tirar este dibujo?';

  @override
  String get throwAway => 'Tirar';

  @override
  String lookAtPicture(String title) {
    return 'Ver $title';
  }

  @override
  String get continueColoringTooltip => 'Seguir coloreando';

  @override
  String get preview => 'Vista previa';

  @override
  String get delete => 'Eliminar';

  @override
  String get forGrownUps => 'Para adultos';

  @override
  String parentGateQuestion(int a, int b) {
    return 'Para continuar, toca el resultado de $a + $b.';
  }

  @override
  String get dragColorOntoPicture => 'Arrastra un color al dibujo';

  @override
  String get settingsTitle => 'Para adultos';

  @override
  String get sectionLanguage => 'Idioma';

  @override
  String get languageNote => 'Cambia todas las palabras de la app y los mensajes hablados.';

  @override
  String get sectionAppearance => 'Apariencia';

  @override
  String get themeSystem => 'Auto';

  @override
  String get themeLight => 'Claro';

  @override
  String get themeDark => 'Oscuro';

  @override
  String get themeSystemNote => 'Sigue el modo claro u oscuro de este dispositivo.';

  @override
  String get themeLightNote => 'Luminoso y soleado, ideal de día.';

  @override
  String get themeDarkNote => 'Colores suaves, más cómodos para la vista de noche.';

  @override
  String get sectionSoundAndFeel => 'Sonido y tacto';

  @override
  String get music => 'Música';

  @override
  String get musicNote => 'Una melodía tranquila de fondo';

  @override
  String get soundEffects => 'Efectos de sonido';

  @override
  String get soundEffectsNote => 'Clics y campanitas suaves';

  @override
  String get spokenPrompts => 'Mensajes hablados';

  @override
  String get spokenPromptsNote => 'Dice los nombres de los colores y consejos cortos';

  @override
  String get vibration => 'Vibración';

  @override
  String get vibrationNote => 'Una vibración suave al tocar';

  @override
  String get reduceMotion => 'Reducir movimiento';

  @override
  String get reduceMotionNote => 'Menos animaciones y destellos';

  @override
  String get sectionHelp => 'Ayuda para tu peque';

  @override
  String get howToPlay => 'Cómo jugar';

  @override
  String get howToPlayNote => 'Una guía ilustrada rápida para ver con tu peque';

  @override
  String get demonstration => 'Demostración';

  @override
  String get demonstrationNote => 'Muestra cómo arrastrar un color la primera vez';

  @override
  String get showDemoAgain => 'Mostrar la demostración otra vez';

  @override
  String get demoWillPlay => 'Se verá la próxima vez que se abra un dibujo.';

  @override
  String get automaticHints => 'Pistas automáticas';

  @override
  String get automaticHintsNote => 'Resalta suavemente una parte para colorear tras una pausa';

  @override
  String get sectionAgeMode => 'Modo por edad';

  @override
  String get ageLittleArtist => 'Pequeño artista';

  @override
  String get ageLittleArtistAges => '2–3 años';

  @override
  String get ageCreativeExplorer => 'Explorador creativo';

  @override
  String get ageCreativeExplorerAges => '4–5 años';

  @override
  String get ageLittleNote => 'Botones de color más grandes, tres herramientas sencillas y sin pegatinas.';

  @override
  String get ageExplorerNote => 'Las cuatro herramientas, tamaños de pincel, más colores y pegatinas.';

  @override
  String get sectionCreativeTools => 'Herramientas creativas';

  @override
  String get drawingTools => 'Herramientas de dibujo';

  @override
  String get drawingToolsNote => 'Lápiz, cera, rotulador, acuarela y goma';

  @override
  String get stickers => 'Pegatinas';

  @override
  String get stickersNote => 'Bandeja de pegatinas opcional (Explorador creativo)';

  @override
  String get defaultBrushSize => 'Tamaño de pincel inicial';

  @override
  String get sectionStorage => 'Almacenamiento de dibujos';

  @override
  String picturesSavedOnDevice(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count dibujos guardados en este dispositivo',
      one: '1 dibujo guardado en este dispositivo',
      zero: 'No hay dibujos guardados en este dispositivo',
    );
    return '$_temp0';
  }

  @override
  String get storageNote =>
      'Los dibujos editables se guardan en privado dentro de la app. Los PNG guardados van a la galería si se permite, y se guarda una copia en la app para compartir.';

  @override
  String get deleteAllArtwork => 'Eliminar todos los dibujos';

  @override
  String get deleteAllNote => 'No afecta a los dibujos ya guardados en la galería.';

  @override
  String get deleteAllQuestion => '¿Eliminar todos los dibujos?';

  @override
  String get deleteAllWarning =>
      'Esto borra todos los dibujos editables de este dispositivo. No se puede deshacer.';

  @override
  String get deleteAll => 'Eliminar todo';

  @override
  String get sectionPrivacy => 'Privacidad';

  @override
  String get privacyNote =>
      'Color Sprout funciona totalmente sin conexión. No tiene cuentas, anuncios, compras integradas, analíticas ni rastreo, y nunca pide un nombre, fotos, contactos ni el micrófono. Solo pide acceso a fotos para añadir un dibujo a la galería al tocar Guardar dibujo, y si se rechaza todo sigue funcionando.';

  @override
  String get howToPlayTitle => 'Cómo jugar';

  @override
  String get howStep1Title => 'Elige un dibujo';

  @override
  String get howStep1Body => 'Toca Jugar, elige un grupo que te guste y toca un dibujo para abrirlo.';

  @override
  String get howStep2Title => 'Elige un color';

  @override
  String get howStep2Body => 'Toca un color en la parte de abajo. Una marca te muestra cuál elegiste.';

  @override
  String get howStep3Title => 'Rellénalo';

  @override
  String get howStep3Body => 'Toca una parte del dibujo, o arrastra el color encima, para rellenarla.';

  @override
  String get howStep4Title => 'Dibuja y pon pegatinas';

  @override
  String get howStep4Body =>
      'Cambia a Dibujar para usar ceras, lápices y más. Las pegatinas añaden estrellas, corazones y arcoíris.';

  @override
  String get howStep5Title => '¿Uy? ¡No pasa nada!';

  @override
  String get howStep5Body =>
      'Toca Deshacer para quitar el último cambio, o Empezar de nuevo para una hoja limpia.';

  @override
  String get howStep6Title => 'Guarda y comparte';

  @override
  String get howStep6Body =>
      'Toca Guardar para tener tu dibujo en Mis dibujos. Un adulto puede compartirlo con la familia.';

  @override
  String get next => 'Siguiente';

  @override
  String get previous => 'Atrás';

  @override
  String get letsPlay => '¡A jugar!';

  @override
  String stepOf(int current, int total) {
    return 'Paso $current de $total';
  }

  @override
  String pictureName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flower': 'Flor',
      'flower_pot': 'Maceta',
      'tree': 'Árbol',
      'mushroom': 'Seta',
      'leaf': 'Hoja',
      'tulip': 'Tulipán',
      'sunflower': 'Girasol',
      'cactus': 'Cactus',
      'rose': 'Rosa',
      'daisy': 'Margarita',
      'cat': 'Gato',
      'dog': 'Perro',
      'cow': 'Vaca',
      'pig': 'Cerdo',
      'chicken': 'Gallina',
      'horse': 'Caballo',
      'sheep': 'Oveja',
      'rabbit': 'Conejo',
      'goat': 'Cabra',
      'mouse': 'Ratón',
      'elephant': 'Elefante',
      'turtle': 'Tortuga',
      'lion': 'León',
      'monkey': 'Mono',
      'giraffe': 'Jirafa',
      'zebra': 'Cebra',
      'panda': 'Panda',
      'fox': 'Zorro',
      'hippo': 'Hipopótamo',
      'koala': 'Koala',
      'bird': 'Pájaro',
      'duck': 'Pato',
      'owl': 'Búho',
      'butterfly': 'Mariposa',
      'bee': 'Abeja',
      'ladybug': 'Mariquita',
      'snail': 'Caracol',
      'parrot': 'Loro',
      'penguin': 'Pingüino',
      'dragonfly': 'Libélula',
      'fish': 'Pez',
      'octopus': 'Pulpo',
      'whale': 'Ballena',
      'crab': 'Cangrejo',
      'seahorse': 'Caballito de mar',
      'starfish': 'Estrella de mar',
      'dolphin': 'Delfín',
      'jellyfish': 'Medusa',
      'shark': 'Tiburón',
      'clam': 'Almeja',
      'car': 'Coche',
      'bus': 'Autobús',
      'train': 'Tren',
      'airplane': 'Avión',
      'boat': 'Barco',
      'bicycle': 'Bicicleta',
      'truck': 'Camión',
      'helicopter': 'Helicóptero',
      'motorcycle': 'Moto',
      'submarine': 'Submarino',
      'house': 'Casa',
      'school': 'Escuela',
      'castle': 'Castillo',
      'shop': 'Tienda',
      'windmill': 'Molino',
      'barn': 'Granero',
      'lighthouse': 'Faro',
      'igloo': 'Iglú',
      'tent': 'Tienda de campaña',
      'bridge': 'Puente',
      'apple': 'Manzana',
      'banana': 'Plátano',
      'strawberry': 'Fresa',
      'carrot': 'Zanahoria',
      'corn': 'Maíz',
      'grapes': 'Uvas',
      'watermelon': 'Sandía',
      'pear': 'Pera',
      'tomato': 'Tomate',
      'broccoli': 'Brócoli',
      'sun': 'Sol',
      'cloud': 'Nube',
      'rainbow': 'Arcoíris',
      'moon': 'Luna',
      'snowman': 'Muñeco de nieve',
      'star_sky': 'Estrella',
      'lightning': 'Rayo',
      'umbrella': 'Paraguas',
      'hot_air_balloon': 'Globo',
      'raincloud': 'Nube de lluvia',
      'teddy_bear': 'Osito de peluche',
      'ball': 'Pelota',
      'kite': 'Cometa',
      'toy_robot': 'Robot de juguete',
      'toy_rocket': 'Cohete de juguete',
      'drum': 'Tambor',
      'blocks': 'Bloques',
      'doll': 'Muñeca',
      'yo_yo': 'Yoyó',
      'puzzle': 'Rompecabezas',
      'dandelion': 'Diente de león',
      'lotus': 'Loto',
      'poppy': 'Amapola',
      'bluebell': 'Campanilla',
      'cherry_blossom': 'Flor de cerezo',
      'bouquet': 'Ramo de flores',
      'watering_can': 'Regadera',
      'wheelbarrow': 'Carretilla',
      'birdhouse': 'Casita de pájaros',
      'garden_gnome': 'Gnomo de jardín',
      'pine_tree': 'Pino',
      'palm_tree': 'Palmera',
      'acorn': 'Bellota',
      'clover': 'Trébol',
      'seedling': 'Brote',
      'shovel': 'Pala',
      'garden_bench': 'Banco de jardín',
      'beehive': 'Colmena',
      'lily_pad': 'Nenúfar',
      'lavender': 'Lavanda',
      'hamster': 'Hámster',
      'guinea_pig': 'Cobaya',
      'fish_bowl': 'Pecera',
      'donkey': 'Burro',
      'llama': 'Llama',
      'rooster': 'Gallo',
      'chick': 'Pollito',
      'turkey': 'Pavo',
      'goose': 'Ganso',
      'lamb': 'Cordero',
      'piglet': 'Cerdito',
      'puppy': 'Cachorro',
      'kitten': 'Gatito',
      'pony': 'Poni',
      'calf': 'Ternero',
      'tractor': 'Tractor',
      'scarecrow': 'Espantapájaros',
      'dog_house': 'Caseta de perro',
      'hay_bale': 'Fardo de heno',
      'hen_house': 'Gallinero',
      'tiger': 'Tigre',
      'bear': 'Oso',
      'rhino': 'Rinoceronte',
      'kangaroo': 'Canguro',
      'crocodile': 'Cocodrilo',
      'camel': 'Camello',
      'deer': 'Ciervo',
      'wolf': 'Lobo',
      'raccoon': 'Mapache',
      'squirrel': 'Ardilla',
      'hedgehog': 'Erizo',
      'sloth': 'Perezoso',
      'gorilla': 'Gorila',
      'cheetah': 'Guepardo',
      'polar_bear': 'Oso polar',
      'frog': 'Rana',
      'snake': 'Serpiente',
      'moose': 'Alce',
      'beaver': 'Castor',
      'skunk': 'Mofeta',
      'flamingo': 'Flamenco',
      'peacock': 'Pavo real',
      'swan': 'Cisne',
      'eagle': 'Águila',
      'toucan': 'Tucán',
      'hummingbird': 'Colibrí',
      'woodpecker': 'Pájaro carpintero',
      'pigeon': 'Paloma',
      'ostrich': 'Avestruz',
      'stork': 'Cigüeña',
      'puffin': 'Frailecillo',
      'crow': 'Cuervo',
      'ant': 'Hormiga',
      'caterpillar': 'Oruga',
      'grasshopper': 'Saltamontes',
      'spider': 'Araña',
      'firefly': 'Luciérnaga',
      'beetle': 'Escarabajo',
      'moth': 'Polilla',
      'worm': 'Gusano',
      'sea_turtle': 'Tortuga marina',
      'squid': 'Calamar',
      'lobster': 'Langosta',
      'shrimp': 'Camarón',
      'stingray': 'Mantarraya',
      'pufferfish': 'Pez globo',
      'clownfish': 'Pez payaso',
      'angelfish': 'Pez ángel',
      'swordfish': 'Pez espada',
      'seal': 'Foca',
      'walrus': 'Morsa',
      'narwhal': 'Narval',
      'eel': 'Anguila',
      'coral': 'Coral',
      'sea_urchin': 'Erizo de mar',
      'conch': 'Concha',
      'anchor': 'Ancla',
      'treasure_chest': 'Cofre del tesoro',
      'sea_otter': 'Nutria marina',
      'seaweed': 'Alga',
      'fire_truck': 'Camión de bomberos',
      'police_car': 'Coche de policía',
      'ambulance': 'Ambulancia',
      'taxi': 'Taxi',
      'digger': 'Excavadora',
      'cement_mixer': 'Hormigonera',
      'race_car': 'Coche de carreras',
      'van': 'Furgoneta',
      'jeep': 'Jeep',
      'garbage_truck': 'Camión de basura',
      'ice_cream_truck': 'Camión de helados',
      'tow_truck': 'Grúa',
      'sailboat': 'Velero',
      'ship': 'Barco grande',
      'canoe': 'Canoa',
      'scooter': 'Patinete',
      'skateboard': 'Monopatín',
      'tram': 'Tranvía',
      'cable_car': 'Teleférico',
      'blimp': 'Dirigible',
      'hospital': 'Hospital',
      'fire_station': 'Estación de bomberos',
      'skyscraper': 'Rascacielos',
      'apartment': 'Edificio',
      'cottage': 'Casita de campo',
      'treehouse': 'Casa del árbol',
      'pyramid': 'Pirámide',
      'library': 'Biblioteca',
      'bakery': 'Panadería',
      'cafe': 'Cafetería',
      'wishing_well': 'Pozo de los deseos',
      'fountain': 'Fuente',
      'gazebo': 'Glorieta',
      'log_cabin': 'Cabaña de troncos',
      'clock_tower': 'Torre del reloj',
      'hut': 'Choza',
      'playground_slide': 'Tobogán',
      'swing_set': 'Columpio',
      'carousel': 'Tiovivo',
      'ferris_wheel': 'Noria',
      'orange': 'Naranja',
      'lemon': 'Limón',
      'cherry': 'Cerezas',
      'pineapple': 'Piña',
      'peach': 'Melocotón',
      'plum': 'Ciruela',
      'kiwi': 'Kiwi',
      'mango': 'Mango',
      'coconut': 'Coco',
      'avocado': 'Aguacate',
      'blueberries': 'Arándanos',
      'pumpkin': 'Calabaza',
      'eggplant': 'Berenjena',
      'potato': 'Papa',
      'onion': 'Cebolla',
      'peas': 'Guisantes',
      'bell_pepper': 'Pimiento',
      'cucumber': 'Pepino',
      'radish': 'Rábano',
      'lettuce': 'Lechuga',
      'snowflake': 'Copo de nieve',
      'tornado': 'Tornado',
      'windsock': 'Manga de viento',
      'planet': 'Planeta',
      'comet': 'Cometa',
      'earth': 'Tierra',
      'raindrop': 'Gota de lluvia',
      'rain_boots': 'Botas de lluvia',
      'raincoat': 'Impermeable',
      'thermometer': 'Termómetro',
      'mountain': 'Montaña',
      'volcano': 'Volcán',
      'sunset': 'Atardecer',
      'parachute': 'Paracaídas',
      'weather_vane': 'Veleta',
      'sun_cloud': 'Sol y nube',
      'snow_cloud': 'Nube de nieve',
      'sunglasses': 'Gafas de sol',
      'mittens': 'Manoplas',
      'satellite': 'Satélite',
      'spinning_top': 'Peonza',
      'rubber_duck': 'Patito de goma',
      'toy_train': 'Tren de juguete',
      'rocking_horse': 'Caballito balancín',
      'xylophone': 'Xilófono',
      'balloons': 'Globos',
      'jack_in_the_box': 'Caja sorpresa',
      'sandcastle': 'Castillo de arena',
      'magic_wand': 'Varita mágica',
      'unicorn': 'Unicornio',
      'dragon': 'Dragón',
      'dinosaur': 'Dinosaurio',
      'wizard_hat': 'Sombrero de mago',
      'crown': 'Corona',
      'pirate_ship': 'Barco pirata',
      'ufo': 'Ovni',
      'alien': 'Extraterrestre',
      'astronaut': 'Astronauta',
      'toy_piano': 'Piano de juguete',
      'paper_plane': 'Avión de papel',
      'cupcake': 'Magdalena',
      'ice_cream_cone': 'Cucurucho de helado',
      'pizza': 'Pizza',
      'donut': 'Dónut',
      'cookie': 'Galleta',
      'lollipop': 'Piruleta',
      'sandwich': 'Sándwich',
      'burger': 'Hamburguesa',
      'hot_dog': 'Perrito caliente',
      'taco': 'Taco',
      'pancakes': 'Tortitas',
      'waffle': 'Gofre',
      'popcorn': 'Palomitas',
      'candy': 'Caramelo',
      'muffin': 'Muffin',
      'pretzel': 'Pretzel',
      'croissant': 'Cruasán',
      'cheese': 'Queso',
      'fried_egg': 'Huevo frito',
      'juice_box': 'Zumo en caja',
      'milkshake': 'Batido',
      'cereal_bowl': 'Bol de cereales',
      'soup_bowl': 'Sopa',
      'noodles': 'Fideos',
      'honey_pot': 'Tarro de miel',
      'toast': 'Tostada',
      'gingerbread_man': 'Galleta de jengibre',
      'jelly': 'Gelatina',
      'popsicle': 'Polo',
      'pie': 'Tarta',
      't_rex': 'T. rex',
      'triceratops': 'Triceratops',
      'stegosaurus': 'Estegosaurio',
      'brachiosaurus': 'Braquiosaurio',
      'pterodactyl': 'Pterodáctilo',
      'ankylosaurus': 'Anquilosaurio',
      'parasaurolophus': 'Parasaurolophus',
      'velociraptor': 'Raptor',
      'diplodocus': 'Diplodocus',
      'spinosaurus': 'Espinosaurio',
      'plesiosaur': 'Plesiosaurio',
      'pachycephalosaurus': 'Paquicefalosaurio',
      'iguanodon': 'Iguanodonte',
      'dimetrodon': 'Dimetrodon',
      'mosasaur': 'Mosasaurio',
      'archaeopteryx': 'Arqueópterix',
      'dino_egg': 'Huevo de dino',
      'hatching_dino': 'Dino saliendo del huevo',
      'baby_dino': 'Bebé dino',
      'dino_footprint': 'Huella de dino',
      'fossil': 'Fósil',
      'dino_bone': 'Hueso de dino',
      'ammonite': 'Amonita',
      'trilobite': 'Trilobites',
      'dino_nest': 'Nido de dino',
      'mammoth': 'Mamut',
      'sabre_tooth_cat': 'Tigre dientes de sable',
      'dodo': 'Dodo',
      'cave': 'Cueva',
      'cycad': 'Cícada',
      'guitar': 'Guitarra',
      'violin': 'Violín',
      'trumpet': 'Trompeta',
      'flute': 'Flauta',
      'saxophone': 'Saxofón',
      'tambourine': 'Pandereta',
      'maracas': 'Maracas',
      'harp': 'Arpa',
      'accordion': 'Acordeón',
      'banjo': 'Banjo',
      'ukulele': 'Ukelele',
      'cello': 'Violonchelo',
      'trombone': 'Trombón',
      'tuba': 'Tuba',
      'harmonica': 'Armónica',
      'triangle': 'Triángulo',
      'cymbals': 'Platillos',
      'bongos': 'Bongós',
      'hand_bell': 'Campana de mano',
      'music_notes': 'Notas musicales',
      'microphone': 'Micrófono',
      'headphones': 'Auriculares',
      'radio': 'Radio',
      'record_player': 'Tocadiscos',
      'keyboard': 'Teclado',
      'recorder': 'Flauta dulce',
      'french_horn': 'Trompa',
      'castanets': 'Castañuelas',
      'metronome': 'Metrónomo',
      'music_stand': 'Atril',
      'soccer_ball': 'Balón de fútbol',
      'basketball': 'Balón de baloncesto',
      'rugby_ball': 'Balón de rugby',
      'tennis_racket': 'Raqueta de tenis',
      'baseball_glove': 'Guante de béisbol',
      'baseball_bat': 'Bate de béisbol',
      'trophy': 'Trofeo',
      'medal': 'Medalla',
      'roller_skates': 'Patín',
      'bowling': 'Bolos',
      'golf': 'Golf',
      'hockey_stick': 'Palo de hockey',
      'shuttlecock': 'Volante',
      'ping_pong': 'Ping-pong',
      'volleyball': 'Balón de voleibol',
      'frisbee': 'Disco volador',
      'jump_rope': 'Comba',
      'hula_hoop': 'Aro',
      'dice': 'Dados',
      'chess_piece': 'Piezas de ajedrez',
      'domino': 'Dominó',
      'whistle': 'Silbato',
      'stopwatch': 'Cronómetro',
      'sneaker': 'Zapatilla',
      'cricket_bat': 'Bate de críquet',
      'bike_helmet': 'Casco de bici',
      'water_bottle': 'Botella de agua',
      'soccer_goal': 'Portería',
      'podium': 'Podio',
      'basketball_hoop': 'Canasta',
      't_shirt': 'Camiseta',
      'dress': 'Vestido',
      'skirt': 'Falda',
      'shorts': 'Pantalón corto',
      'trousers': 'Pantalón',
      'jacket': 'Chaqueta',
      'sweater': 'Jersey',
      'hoodie': 'Sudadera',
      'socks': 'Calcetines',
      'boots': 'Botas',
      'sandals': 'Sandalias',
      'ballet_shoes': 'Zapatillas de ballet',
      'cap': 'Gorra',
      'sun_hat': 'Sombrero de sol',
      'scarf': 'Bufanda',
      'bow_tie': 'Pajarita',
      'necktie': 'Corbata',
      'gloves': 'Guantes',
      'handbag': 'Bolso',
      'hair_bow': 'Lazo para el pelo',
      'tiara': 'Tiara',
      'superhero_cape': 'Capa de superhéroe',
      'swimsuit': 'Bañador',
      'apron': 'Delantal',
      'overalls': 'Peto',
      'cowboy_hat': 'Sombrero vaquero',
      'bib': 'Babero',
      'flip_flops': 'Chanclas',
      'earmuffs': 'Orejeras',
      'tutu': 'Tutú',
      'chair': 'Silla',
      'table': 'Mesa',
      'bed': 'Cama',
      'lamp': 'Lámpara',
      'sofa': 'Sofá',
      'wall_clock': 'Reloj',
      'teapot': 'Tetera',
      'mug': 'Taza',
      'armchair': 'Sillón',
      'bookshelf': 'Estantería',
      'television': 'Televisión',
      'window': 'Ventana',
      'door': 'Puerta',
      'fridge': 'Nevera',
      'oven': 'Cocina',
      'toaster': 'Tostadora',
      'kettle': 'Hervidor',
      'blender': 'Batidora',
      'cooking_pot': 'Olla',
      'fork_spoon': 'Tenedor y cuchara',
      'rocking_chair': 'Mecedora',
      'wardrobe': 'Armario',
      'washing_machine': 'Lavadora',
      'vacuum_cleaner': 'Aspiradora',
      'telephone': 'Teléfono',
      'picture_frame': 'Marco de fotos',
      'house_plant': 'Planta de interior',
      'stool': 'Taburete',
      'laundry_basket': 'Cesto de la ropa',
      'mailbox': 'Buzón',
      'bathtub': 'Bañera',
      'shower': 'Ducha',
      'toothbrush': 'Cepillo de dientes',
      'toothpaste': 'Pasta de dientes',
      'soap': 'Jabón',
      'sponge': 'Esponja',
      'towel': 'Toalla',
      'comb': 'Peine',
      'hairbrush': 'Cepillo del pelo',
      'bubbles': 'Pompas',
      'shampoo': 'Champú',
      'mirror': 'Espejo',
      'sink': 'Lavabo',
      'happy_tooth': 'Diente feliz',
      'bunk_bed': 'Litera',
      'crib': 'Cuna',
      'pillow': 'Almohada',
      'storybook': 'Libro de cuentos',
      'night_light': 'Lamparita de noche',
      'alarm_clock': 'Despertador',
      'pajamas': 'Pijama',
      'slippers': 'Zapatillas de conejito',
      'sleep_mask': 'Antifaz para dormir',
      'nightcap': 'Gorro de dormir',
      'hot_water_bottle': 'Bolsa de agua caliente',
      'baby_mobile': 'Móvil de bebé',
      'bath_mat': 'Alfombra de baño',
      'milk_glass': 'Leche y galletas',
      'sleepy_moon': 'Luna dormilona',
      'dream_cloud': 'Nube de sueños',
      'pencil': 'Lápiz',
      'crayons': 'Ceras',
      'backpack': 'Mochila',
      'book': 'Libro',
      'scissors': 'Tijeras',
      'ruler': 'Regla',
      'globe': 'Globo terráqueo',
      'eraser': 'Goma de borrar',
      'sharpener': 'Sacapuntas',
      'paint_palette': 'Paleta de pintura',
      'paintbrush': 'Pincel',
      'glue_stick': 'Barra de pegamento',
      'notebook': 'Cuaderno',
      'calculator': 'Calculadora',
      'school_bus': 'Autobús escolar',
      'lunchbox': 'Fiambrera',
      'chalkboard': 'Pizarra',
      'desk': 'Pupitre',
      'abacus': 'Ábaco',
      'magnifying_glass': 'Lupa',
      'microscope': 'Microscopio',
      'school_bell': 'Campana del cole',
      'pencil_case': 'Estuche',
      'easel': 'Caballete',
      'paper_clip': 'Clip',
      'clipboard': 'Tablilla',
      'graduation_cap': 'Birrete',
      'beaker': 'Matraz',
      'marker': 'Rotulador',
      'stapler': 'Grapadora',
      'beach_ball': 'Pelota de playa',
      'bucket_spade': 'Cubo y pala',
      'beach_umbrella': 'Sombrilla',
      'sunscreen': 'Crema solar',
      'seashell': 'Concha',
      'surfboard': 'Tabla de surf',
      'lifebuoy': 'Salvavidas',
      'beach_chair': 'Tumbona',
      'snorkel_mask': 'Gafas de buceo',
      'swim_ring': 'Flotador de pato',
      'flippers': 'Aletas',
      'beach_hut': 'Caseta de playa',
      'beach_towel': 'Toalla de playa',
      'cool_box': 'Nevera portátil',
      'message_bottle': 'Mensaje en una botella',
      'lemonade': 'Limonada',
      'ice_cream_cart': 'Carrito de helados',
      'beach_bag': 'Bolsa de playa',
      'picnic_basket': 'Cesta de pícnic',
      'camera': 'Cámara',
      'seagull': 'Gaviota',
      'island': 'Isla',
      'wave': 'Gran ola',
      'swimming_pool': 'Piscina hinchable',
      'flamingo_float': 'Flotador de flamenco',
      'sprinkler': 'Aspersor',
      'electric_fan': 'Ventilador',
      'pinwheel': 'Molinillo',
      'hermit_crab': 'Cangrejo ermitaño',
      'paddle_boat': 'Barca de cisne',
      'birthday_cake': 'Tarta de cumpleaños',
      'gift': 'Regalo',
      'party_hat': 'Gorro de fiesta',
      'party_horn': 'Matasuegras',
      'pinata': 'Piñata',
      'bunting': 'Banderines',
      'invitation': 'Invitación',
      'gift_bag': 'Bolsa de regalo',
      'balloon_dog': 'Perro de globo',
      'magic_hat': 'Sombrero mágico',
      'paper_lantern': 'Farolillo de papel',
      'fireworks': 'Fuegos artificiales',
      'party_mask': 'Antifaz de fiesta',
      'disco_ball': 'Bola de discoteca',
      'confetti': 'Lanzador de confeti',
      'cake_slice': 'Trozo de tarta',
      'party_cup': 'Vaso de fiesta',
      'ribbon_bow': 'Lazo',
      'music_box': 'Caja de música',
      'candy_jar': 'Tarro de caramelos',
      'cookie_jar': 'Tarro de galletas',
      'tea_set': 'Juego de té',
      'cotton_candy': 'Algodón de azúcar',
      'circus_tent': 'Carpa de circo',
      'greeting_card': 'Tarjeta de felicitación',
      'ticket': 'Entradas',
      'cake_pop': 'Cake pops',
      'puppet_show': 'Teatro de títeres',
      'bouncy_castle': 'Castillo hinchable',
      'cupcake_tower': 'Torre de magdalenas',
      'fairy': 'Hada',
      'mermaid': 'Sirena',
      'fairy_castle': 'Castillo de hadas',
      'glass_slipper': 'Zapato de cristal',
      'pumpkin_carriage': 'Carroza de calabaza',
      'magic_mirror': 'Espejo mágico',
      'frog_prince': 'Príncipe rana',
      'genie_lamp': 'Lámpara mágica',
      'treasure_map': 'Mapa del tesoro',
      'flying_carpet': 'Alfombra voladora',
      'beanstalk': 'Habichuela mágica',
      'gingerbread_house': 'Casita de jengibre',
      'golden_egg': 'Huevo de oro',
      'spinning_wheel': 'Rueca',
      'magic_potion': 'Poción mágica',
      'crystal_ball': 'Bola de cristal',
      'fairy_door': 'Puerta de hadas',
      'toadstool_house': 'Casa seta',
      'pegasus': 'Pegaso',
      'knight_helmet': 'Casco de caballero',
      'shield': 'Escudo',
      'spell_book': 'Libro de hechizos',
      'wishing_star': 'Estrella de los deseos',
      'enchanted_tree': 'Árbol mágico',
      'fairy_wings': 'Alas de hada',
      'throne': 'Trono',
      'magic_key': 'Llave mágica',
      'princess': 'Princesa',
      'rapunzel_tower': 'Torre alta',
      'porridge_bowls': 'Tres cuencos',
      'sled': 'Trineo',
      'ice_skates': 'Patines de hielo',
      'skis': 'Esquís',
      'snowboard': 'Tabla de snowboard',
      'hot_cocoa': 'Chocolate caliente',
      'snow_globe': 'Bola de nieve',
      'snow_fort': 'Fuerte de nieve',
      'snowballs': 'Bolas de nieve',
      'icicles': 'Carámbanos',
      'snowy_tree': 'Árbol nevado',
      'snow_shovel': 'Pala de nieve',
      'fireplace': 'Chimenea',
      'arctic_fox': 'Zorro ártico',
      'snowy_owl': 'Búho nival',
      'reindeer': 'Reno',
      'husky': 'Cachorro husky',
      'sleigh': 'Trineo de regalos',
      'candy_cane': 'Bastón de caramelo',
      'snow_boots': 'Botas de nieve',
      'bobble_hat': 'Gorro de pompón',
      'ski_lift': 'Telesilla',
      'snowplow': 'Quitanieves',
      'snowmobile': 'Moto de nieve',
      'frosty_window': 'Ventana helada',
      'winter_cabin': 'Cabaña nevada',
      'arctic_hare': 'Conejito de nieve',
      'snow_leopard': 'Leopardo de las nieves',
      'ice_castle': 'Castillo de hielo',
      'thermos': 'Termo',
      'wreath': 'Corona de invierno',
      'camp_tent': 'Tienda de campaña',
      'campfire': 'Fogata',
      'lantern': 'Farol',
      'compass': 'Brújula',
      'hiking_backpack': 'Mochila de excursión',
      'binoculars': 'Prismáticos',
      'trail_map': 'Mapa de senderos',
      'flashlight': 'Linterna',
      'sleeping_bag': 'Saco de dormir',
      'smores': 'S\'mores',
      'kayak': 'Kayak',
      'fishing_rod': 'Caña de pescar',
      'canteen': 'Cantimplora',
      'camp_chair': 'Silla de camping',
      'hiking_boot': 'Bota de montaña',
      'log_pile': 'Montón de leña',
      'trail_sign': 'Señal de sendero',
      'camper_van': 'Autocaravana',
      'picnic_table': 'Mesa de pícnic',
      'bird_nest': 'Nido de pájaro',
      'firefly_jar': 'Tarro de luciérnagas',
      'hammock': 'Hamaca',
      'camp_kettle': 'Tetera de campamento',
      'rope_bridge': 'Puente colgante',
      'waterfall': 'Cascada',
      'telescope': 'Telescopio',
      'walking_stick': 'Bastón',
      'tree_stump': 'Tocón',
      'life_jacket': 'Chaleco salvavidas',
      'raft': 'Balsa',
      'shape_circle': 'Círculo',
      'shape_square': 'Cuadrado',
      'shape_triangle': 'Triángulo',
      'shape_rectangle': 'Rectángulo',
      'shape_oval': 'Óvalo',
      'shape_diamond': 'Rombo',
      'shape_heart': 'Corazón',
      'shape_star': 'Estrella',
      'shape_hexagon': 'Hexágono',
      'shape_pentagon': 'Pentágono',
      'shape_octagon': 'Octógono',
      'shape_crescent': 'Media luna',
      'shape_plus': 'Más',
      'shape_arrow': 'Flecha',
      'shape_semicircle': 'Semicírculo',
      'shape_trapezoid': 'Trapecio',
      'checkerboard': 'Tablero de cuadros',
      'polka_dots': 'Lunares',
      'zigzag': 'Zigzag',
      'mandala_flower': 'Patrón de flor',
      'mandala_star': 'Patrón de estrella',
      'bullseye': 'Diana',
      'quilt': 'Colcha',
      'stained_glass': 'Vidriera',
      'honeycomb': 'Panal',
      'wave_pattern': 'Líneas onduladas',
      'kaleidoscope': 'Caleidoscopio',
      'tangram_cat': 'Gato de formas',
      'shape_robot': 'Robot de formas',
      'shape_house': 'Casa de formas',
      'one_eyed_monster': 'Monstruo de un ojo',
      'furry_monster': 'Monstruo peludo',
      'horned_monster': 'Monstruo con cuernos',
      'blob_monster': 'Monstruo blandito',
      'tall_monster': 'Monstruo alto',
      'tentacle_monster': 'Monstruo ondulante',
      'spotty_monster': 'Monstruo con manchas',
      'three_eyed_monster': 'Monstruo de tres ojos',
      'winged_monster': 'Monstruo volador',
      'fluffy_monster': 'Monstruo esponjoso',
      'square_monster': 'Monstruo cuadrado',
      'ghost_friend': 'Fantasma amigo',
      'slime_monster': 'Monstruo viscoso',
      'toothy_monster': 'Monstruo dentón',
      'sock_monster': 'Títere de calcetín',
      'robot_classic': 'Robot',
      'robot_round': 'Robot redondo',
      'robot_tall': 'Robot alto',
      'robot_wheels': 'Robot con ruedas',
      'robot_dog': 'Perro robot',
      'robot_cat': 'Gato robot',
      'robot_arm': 'Brazo robot',
      'robot_tracks': 'Robot excavador',
      'robot_propeller': 'Robot volador',
      'robot_bug': 'Mariquita robot',
      'robot_baby': 'Bebé robot',
      'robot_chef': 'Robot cocinero',
      'robot_rocket': 'Robot cohete',
      'robot_music': 'Robot musical',
      'robot_fish': 'Pez robot',
      'rocket_ship': 'Cohete',
      'space_shuttle': 'Transbordador espacial',
      'space_station': 'Estación espacial',
      'moon_rover': 'Vehículo lunar',
      'lunar_lander': 'Módulo lunar',
      'saturn': 'Saturno',
      'jupiter': 'Júpiter',
      'mars': 'Marte',
      'neptune': 'Neptuno',
      'shooting_star': 'Estrella fugaz',
      'constellation': 'Constelación',
      'space_helmet': 'Casco espacial',
      'rocket_launch': 'Despegue',
      'space_dog': 'Perrito espacial',
      'asteroid': 'Roca espacial',
      'galaxy': 'Galaxia',
      'solar_system': 'Sistema solar',
      'moon_base': 'Base lunar',
      'space_probe': 'Sonda espacial',
      'jetpack': 'Mochila cohete',
      'space_capsule': 'Cápsula espacial',
      'meteor_shower': 'Lluvia de meteoros',
      'space_suit': 'Traje espacial',
      'radio_telescope': 'Antena espacial',
      'crescent_moon': 'Luna dormilona',
      'space_cat': 'Gatito espacial',
      'mission_patch': 'Insignia espacial',
      'porthole': 'Ventana espacial',
      'alien_planet': 'Planeta alienígena',
      'moon_flag': 'Bandera en la Luna',
      'lion_cub': 'Cachorro de león',
      'tiger_cub': 'Cachorro de tigre',
      'bear_cub': 'Osezno',
      'fox_cub': 'Cachorro de zorro',
      'baby_panda': 'Panda bebé',
      'baby_koala': 'Koala bebé',
      'baby_elephant': 'Elefante bebé',
      'baby_giraffe': 'Jirafa bebé',
      'baby_zebra': 'Cebra bebé',
      'baby_hippo': 'Hipopótamo bebé',
      'baby_rhino': 'Rinoceronte bebé',
      'baby_monkey': 'Monito bebé',
      'baby_sloth': 'Perezoso bebé',
      'joey': 'Canguro bebé',
      'fawn': 'Cervatillo',
      'foal': 'Potrillo',
      'bunny': 'Conejito',
      'duckling': 'Patito',
      'gosling': 'Ansarino',
      'owlet': 'Búho bebé',
      'baby_penguin': 'Pingüino bebé',
      'seal_pup': 'Cría de foca',
      'baby_whale': 'Ballena bebé',
      'baby_dolphin': 'Delfín bebé',
      'baby_turtle': 'Tortuga bebé',
      'baby_otter': 'Nutria bebé',
      'baby_hedgehog': 'Erizo bebé',
      'baby_llama': 'Llama bebé',
      'baby_goat': 'Cabrito',
      'wolf_pup': 'Lobezno',
      'firefighter_helmet': 'Casco de bombero',
      'fire_hydrant': 'Boca de incendios',
      'fire_extinguisher': 'Extintor',
      'police_hat': 'Gorra de policía',
      'police_badge': 'Placa de policía',
      'police_motorbike': 'Moto de policía',
      'doctor_bag': 'Maletín de médico',
      'stethoscope': 'Estetoscopio',
      'first_aid_kit': 'Botiquín',
      'bandage': 'Tirita',
      'wheelchair': 'Silla de ruedas',
      'chef_hat': 'Gorro de chef',
      'mail_bag': 'Bolsa de cartero',
      'envelope': 'Carta',
      'post_box': 'Buzón',
      'mail_van': 'Furgoneta de correos',
      'pilot_cap': 'Gorra de piloto',
      'lifeguard_tower': 'Torre de socorrista',
      'rescue_boat': 'Barco de rescate',
      'rescue_helicopter': 'Helicóptero de rescate',
      'traffic_light': 'Semáforo',
      'lollipop_sign': 'Señal de paso',
      'recycling_bin': 'Contenedor de reciclaje',
      'street_sweeper': 'Barredora',
      'barber_pole': 'Poste de barbero',
      'pet_carrier': 'Transportín',
      'dentist_chair': 'Sillón de dentista',
      'postal_stamp': 'Sello',
      'walkie_talkie': 'Walkie-talkie',
      'book_cart': 'Carrito de libros',
      'crane': 'Grúa',
      'bulldozer': 'Excavadora',
      'dump_truck': 'Volquete',
      'road_roller': 'Apisonadora',
      'forklift': 'Carretilla elevadora',
      'cherry_picker': 'Plataforma elevadora',
      'wrecking_ball': 'Bola de demolición',
      'hard_hat': 'Casco de obra',
      'traffic_cone': 'Cono',
      'toolbox': 'Caja de herramientas',
      'hammer': 'Martillo',
      'saw': 'Sierra',
      'screwdriver': 'Destornillador',
      'wrench': 'Llave inglesa',
      'pliers': 'Alicates',
      'drill': 'Taladro',
      'paint_roller': 'Rodillo de pintura',
      'paint_tin': 'Bote de pintura',
      'ladder': 'Escalera',
      'bricks': 'Ladrillos',
      'brick_wall': 'Muro de ladrillos',
      'tape_measure': 'Cinta métrica',
      'spirit_level': 'Nivel',
      'nuts_bolts': 'Tuercas y tornillos',
      'safety_vest': 'Chaleco reflectante',
      'work_boots': 'Botas de trabajo',
      'roadwork_sign': 'Señal de obras',
      'barrier': 'Barrera',
      'scaffold': 'Andamio',
      'jackhammer': 'Martillo neumático',
      'badger': 'Tejón',
      'chipmunk': 'Ardilla listada',
      'mole': 'Topo',
      'porcupine': 'Puercoespín',
      'bat': 'Murciélago',
      'dormouse': 'Lirón',
      'lynx': 'Lince',
      'brown_hare': 'Liebre',
      'robin': 'Petirrojo',
      'blue_jay': 'Arrendajo azul',
      'pine_marten': 'Marta',
      'stag_beetle': 'Ciervo volante',
      'wild_boar': 'Jabalí',
      'opossum': 'Zarigüeya',
      'tree_hole': 'Búho en el árbol',
      'pinecone': 'Piña',
      'maple_leaf': 'Hoja de arce',
      'oak_tree': 'Roble',
      'birch_tree': 'Abedul',
      'fern': 'Helecho',
      'berry_bush': 'Arbusto de bayas',
      'toadstools': 'Setas',
      'hollow_log': 'Tronco hueco',
      'spider_web': 'Telaraña',
      'hazelnuts': 'Avellanas',
      'leaf_pile': 'Montón de hojas',
      'forest_stream': 'Arroyo del bosque',
      'woodland_cottage': 'Casita del bosque',
      'rabbit_burrow': 'Madriguera',
      'autumn_tree': 'Árbol de otoño',
      'chameleon': 'Camaleón',
      'tree_frog': 'Rana arborícola',
      'orangutan': 'Orangután',
      'lemur': 'Lémur',
      'tapir': 'Tapir',
      'macaw': 'Guacamayo',
      'okapi': 'Okapi',
      'anteater': 'Oso hormiguero',
      'armadillo': 'Armadillo',
      'iguana': 'Iguana',
      'capybara': 'Capibara',
      'gecko': 'Geco',
      'jaguar': 'Jaguar',
      'red_panda': 'Panda rojo',
      'hornbill': 'Cálao',
      'cockatoo': 'Cacatúa',
      'tamarin': 'Tamarino',
      'kinkajou': 'Kinkajú',
      'pangolin': 'Pangolín',
      'jungle_butterfly': 'Mariposa azul',
      'leafcutter_ants': 'Hormigas cortadoras',
      'hibiscus': 'Hibisco',
      'orchid': 'Orquídea',
      'monstera_leaf': 'Hoja gigante',
      'jungle_vines': 'Lianas de la selva',
      'bromeliad': 'Bromelia',
      'cacao_pod': 'Mazorca de cacao',
      'giant_waterlily': 'Nenúfar gigante',
      'explorer_hat': 'Sombrero de explorador',
      'jungle_river': 'Río de la selva',
      'seesaw': 'Balancín',
      'sandbox': 'Arenero',
      'monkey_bars': 'Barras de mono',
      'merry_go_round': 'Tiovivo',
      'spring_rider': 'Balancín de muelle',
      'climbing_frame': 'Estructura para trepar',
      'tire_swing': 'Columpio de neumático',
      'spiral_slide': 'Tobogán en espiral',
      'park_bench': 'Banco del parque',
      'duck_pond': 'Estanque de patos',
      'park_gate': 'Puerta del parque',
      'lamp_post': 'Farola',
      'bubble_wand': 'Pompas de jabón',
      'tricycle': 'Triciclo',
      'wagon': 'Carrito',
      'stroller': 'Carrito de bebé',
      'dog_walk': 'Paseo con el perro',
      'trampoline': 'Cama elástica',
      'playhouse': 'Casita de juegos',
      'zip_line': 'Tirolina',
      'drinking_fountain': 'Fuente de agua',
      'picnic_blanket': 'Manta de pícnic',
      'hopscotch': 'Rayuela',
      'toy_sailboat': 'Velero de juguete',
      'birdbath': 'Bebedero de pájaros',
      'flower_bed': 'Macizo de flores',
      'basket_swing': 'Columpio nido',
      'rope_net': 'Red para trepar',
      'balance_beam': 'Barra de equilibrio',
      'play_tunnel': 'Túnel de juegos',
      'rolling_pin': 'Rodillo',
      'whisk': 'Batidor',
      'mixing_bowl': 'Bol para mezclar',
      'frying_pan': 'Sartén',
      'spatula': 'Espátula',
      'oven_mitt': 'Manopla de cocina',
      'cutting_board': 'Tabla de cortar',
      'measuring_cup': 'Jarra medidora',
      'egg_timer': 'Reloj de arena',
      'salt_pepper': 'Sal y pimienta',
      'cheese_grater': 'Rallador',
      'ladle': 'Cucharón',
      'colander': 'Colador',
      'bread_loaf': 'Hogaza de pan',
      'baguette': 'Barra de pan',
      'bagel': 'Bagel',
      'cinnamon_roll': 'Rollo de canela',
      'cake_stand': 'Soporte para tartas',
      'layer_cake': 'Tarta de pisos',
      'cookie_cutters': 'Cortadores de galletas',
      'piping_bag': 'Manga pastelera',
      'egg_carton': 'Huevera',
      'milk_carton': 'Cartón de leche',
      'flour_sack': 'Bolsa de harina',
      'butter_dish': 'Mantequera',
      'jam_jar': 'Tarro de mermelada',
      'sugar_bowl': 'Azucarero',
      'stand_mixer': 'Batidora',
      'kitchen_scale': 'Báscula de cocina',
      'baking_tray': 'Bandeja de horno',
      'clown': 'Payaso alegre',
      'juggler': 'Malabarista',
      'acrobat': 'Acróbata',
      'unicycle': 'Monociclo',
      'trapeze': 'Trapecio',
      'tightrope': 'Cuerda floja',
      'stilts': 'Zancudo',
      'clown_car': 'Coche de payaso',
      'clown_shoes': 'Zapatos de payaso',
      'ringmaster_hat': 'Sombrero de copa',
      'circus_cannon': 'Cañón de circo',
      'strongman_weights': 'Pesas grandes',
      'juggling_balls': 'Pelotas de malabares',
      'juggling_pins': 'Mazas de malabares',
      'spinning_plates': 'Platos giratorios',
      'balance_ball': 'Pelota de estrellas',
      'ring_toss': 'Lanzar aros',
      'hook_a_duck': 'Pesca de patitos',
      'high_striker': 'Medidor de fuerza',
      'helter_skelter': 'Tobogán de feria',
      'bumper_car': 'Coche de choque',
      'teacup_ride': 'Tazas giratorias',
      'candy_apple': 'Manzana de caramelo',
      'ticket_booth': 'Taquilla',
      'circus_train': 'Tren del circo',
      'spotlight': 'Foco',
      'bass_drum': 'Bombo',
      'prize_teddy': 'Osito de premio',
      'fun_house': 'Casa de la risa',
      'swing_boat': 'Barca columpio',
      'happy_face': 'Feliz',
      'sad_face': 'Triste',
      'grumpy_face': 'Gruñón',
      'surprised_face': 'Sorprendido',
      'sleepy_face': 'Con sueño',
      'silly_face': 'Tontorrón',
      'laughing_face': 'Riendo',
      'loving_face': 'Cariñoso',
      'shy_face': 'Tímido',
      'proud_face': 'Orgulloso',
      'worried_face': 'Preocupado',
      'excited_face': 'Emocionado',
      'cool_face': 'Guay',
      'winking_face': 'Guiñando',
      'thinking_face': 'Pensativo',
      'scared_face': 'Asustado',
      'crying_face': 'Llorando',
      'yawning_face': 'Bostezando',
      'confused_face': 'Confundido',
      'poorly_face': 'Malito',
      'hungry_face': 'Hambriento',
      'bored_face': 'Aburrido',
      'giggly_face': 'Risueño',
      'calm_face': 'Tranquilo',
      'brave_face': 'Valiente',
      'kissy_face': 'Besito',
      'dizzy_face': 'Mareado',
      'thankful_face': 'Agradecido',
      'cheeky_face': 'Pícaro',
      'party_face': 'Cara de fiesta',
      'pirate_hat': 'Sombrero pirata',
      'ship_wheel': 'Timón',
      'spyglass': 'Catalejo',
      'gold_coins': 'Monedas de oro',
      'pirate_cannon': 'Cañón pirata',
      'pirate_flag': 'Bandera pirata',
      'rowboat': 'Bote de remos',
      'treasure_island': 'Isla del tesoro',
      'pirate_captain': 'Capitán pirata',
      'pirate_girl': 'Niña pirata',
      'pirate_boots': 'Botas de pirata',
      'water_barrel': 'Barril',
      'cannonballs': 'Balas de cañón',
      'crows_nest': 'Puesto de vigía',
      'pearl_necklace': 'Collar de perlas',
      'jewels': 'Joyas',
      'sea_serpent': 'Serpiente marina amistosa',
      'x_marks_spot': 'La X marca el lugar',
      'pirate_cat': 'Gato pirata',
      'ship_bell': 'Campana del barco',
      'ship_in_bottle': 'Barco en una botella',
      'bandana': 'Pañuelo',
      'treasure_bag': 'Saco del tesoro',
      'shipwreck': 'Barco hundido',
      'pier': 'Puerto',
      'pirate_cove': 'Cala pirata',
      'gold_cup': 'Copa dorada',
      'mop_bucket': 'Fregona y cubo',
      'treasure_key': 'Llave del tesoro',
      'ship_lantern': 'Farol del barco',
      'yarn_ball': 'Ovillo de lana',
      'knitting': 'Tejer',
      'sewing_machine': 'Máquina de coser',
      'buttons': 'Botones',
      'thread_spool': 'Carrete de hilo',
      'paint_tube': 'Tubo de pintura',
      'paint_pots': 'Botes de pintura',
      'clay_pot': 'Maceta de barro',
      'origami_crane': 'Pájaro de papel',
      'paper_chain': 'Cadena de papel',
      'bead_necklace': 'Collar de cuentas',
      'glitter_jar': 'Frasco de purpurina',
      'stencil': 'Plantilla',
      'sticker_sheet': 'Hoja de pegatinas',
      'pom_poms': 'Pompones',
      'felt_pens': 'Rotuladores',
      'pottery_wheel': 'Torno de alfarero',
      'paper_bag_puppet': 'Títere de bolsa',
      'handprint': 'Huella de mano',
      'rainbow_painting': 'Pintura de arcoíris',
      'sketchbook': 'Cuaderno de dibujo',
      'craft_box': 'Caja de manualidades',
      'paper_crown': 'Corona de papel',
      'tissue_flower': 'Flor de papel seda',
      'pencil_pot': 'Lapicero',
      'chalk_sticks': 'Tizas',
      'playdough': 'Plastilina',
      'weaving': 'Tejido',
      'paper_snowflake': 'Copo de papel',
      'tape_roll': 'Cinta adhesiva',
      'shopping_cart': 'Carro de la compra',
      'shopping_basket': 'Cesta de la compra',
      'cash_register': 'Caja registradora',
      'market_stall': 'Puesto del mercado',
      'fruit_crate': 'Caja de fruta',
      'price_tag': 'Etiqueta de precio',
      'shopping_bag': 'Bolsa de la compra',
      'piggy_bank': 'Hucha',
      'coin_purse': 'Monedero',
      'toy_shop': 'Juguetería',
      'flower_shop': 'Floristería',
      'vending_machine': 'Máquina expendedora',
      'gumball_machine': 'Máquina de chicles',
      'cereal_box': 'Caja de cereales',
      'juice_bottle': 'Botella de zumo',
      'cheese_wheel': 'Queso',
      'tin_cans': 'Latas',
      'freezer_chest': 'Congelador de polos',
      'balloon_stall': 'Vendedor de globos',
      'sweet_shop': 'Tienda de golosinas',
      'delivery_bike': 'Bici de reparto',
      'parcel': 'Paquete',
      'veg_box': 'Caja de verduras',
      'clothes_rail': 'Perchero',
      'hat_stand': 'Perchero de sombreros',
      'shop_bell': 'Campanilla de la tienda',
      'bread_basket': 'Cesta de pan',
      'pizza_box': 'Caja de pizza',
      'popcorn_machine': 'Máquina de palomitas',
      'shoe_box': 'Caja de zapatos',
      'tadpole': 'Renacuajo',
      'newt': 'Tritón',
      'toad': 'Sapo',
      'heron': 'Garza',
      'kingfisher': 'Martín pescador',
      'moorhen': 'Polla de agua',
      'koi': 'Pez koi',
      'goldfish': 'Pez dorado',
      'frogspawn': 'Huevos de rana',
      'river_otter': 'Nutria',
      'water_vole': 'Rata de agua',
      'crayfish': 'Cangrejo de río',
      'trout': 'Trucha',
      'salmon': 'Salmón saltarín',
      'pond_snail': 'Caracol de estanque',
      'damselfly': 'Caballito del diablo',
      'pond_skater': 'Zapatero',
      'bulrushes': 'Juncos',
      'water_lily': 'Nenúfar',
      'duck_family': 'Familia de patos',
      'stepping_stones': 'Piedras para cruzar',
      'wooden_bridge': 'Puente de madera',
      'pond_net': 'Red de pesca',
      'water_wheel': 'Rueda de agua',
      'river_rocks': 'Rocas del río',
      'paper_boat': 'Barco de papel',
      'rain_ripples': 'Lluvia en el estanque',
      'willow_tree': 'Sauce llorón',
      'beaver_dam': 'Presa de castor',
      'river_bear': 'Oso en el río',
      'suitcase': 'Maleta',
      'passport': 'Pasaporte',
      'postcard': 'Postal',
      'world_map': 'Mapa del mundo',
      'travel_pillow': 'Almohada de viaje',
      'luggage_tag': 'Etiqueta de equipaje',
      'control_tower': 'Torre de control',
      'cruise_ship': 'Crucero',
      'hotel': 'Hotel',
      'luggage_trolley': 'Carro de equipaje',
      'jumbo_jet': 'Avión jumbo',
      'seaplane': 'Hidroavión',
      'map_pin': 'Marcador del mapa',
      'roof_box_car': 'Coche de vacaciones',
      'caravan': 'Caravana',
      'double_decker_bus': 'Autobús de dos pisos',
      'tuk_tuk': 'Mototaxi',
      'gondola': 'Góndola',
      'eiffel_tower': 'Torre Eiffel',
      'taj_mahal': 'Taj Mahal',
      'leaning_tower': 'Torre inclinada',
      'pagoda': 'Pagoda',
      'great_wall': 'Gran Muralla',
      'opera_house': 'Ópera',
      'colosseum': 'Coliseo',
      'night_train': 'Tren nocturno',
      'travel_journal': 'Diario de viaje',
      'mountain_train': 'Tren de montaña',
      'ferry': 'Ferri',
      'balloon_festival': 'Festival de globos',
      'letter_a': 'A de Apple (manzana)',
      'letter_b': 'B de Butterfly (mariposa)',
      'letter_c': 'C de Cat (gato)',
      'letter_d': 'D de Dog (perro)',
      'letter_e': 'E de Elephant (elefante)',
      'letter_f': 'F de Frog (rana)',
      'letter_g': 'G de Giraffe (jirafa)',
      'letter_h': 'H de House (casa)',
      'letter_i': 'I de Ice Cream (helado)',
      'letter_j': 'J de Jellyfish (medusa)',
      'letter_k': 'K de Kite (cometa)',
      'letter_l': 'L de Lion (león)',
      'letter_m': 'M de Moon (luna)',
      'letter_n': 'N de Narwhal (narval)',
      'letter_o': 'O de Owl (búho)',
      'letter_p': 'P de Penguin (pingüino)',
      'letter_q': 'Q de Quilt (colcha)',
      'letter_r': 'R de Rabbit (conejo)',
      'letter_s': 'S de Sun (sol)',
      'letter_t': 'T de Tiger (tigre)',
      'letter_u': 'U de Unicorn (unicornio)',
      'letter_v': 'V de Violin (violín)',
      'letter_w': 'W de Whale (ballena)',
      'letter_x': 'X de Xylophone (xilófono)',
      'letter_y': 'Y de Yarn (ovillo)',
      'letter_z': 'Z de Zebra (cebra)',
      'alphabet_train': 'Tren del abecedario',
      'letter_magnets': 'Letras magnéticas',
      'abc_book': 'Libro del abecedario',
      'letter_blocks': 'Cubos de letras',
      'number_0': 'Cero (0)',
      'number_1': 'Uno (1)',
      'number_2': 'Dos (2)',
      'number_3': 'Tres (3)',
      'number_4': 'Cuatro (4)',
      'number_5': 'Cinco (5)',
      'number_6': 'Seis (6)',
      'number_7': 'Siete (7)',
      'number_8': 'Ocho (8)',
      'number_9': 'Nueve (9)',
      'number_10': 'Diez (10)',
      'number_11': 'Once (11)',
      'number_12': 'Doce (12)',
      'number_13': 'Trece (13)',
      'number_14': 'Catorce (14)',
      'number_15': 'Quince (15)',
      'number_16': 'Dieciséis (16)',
      'number_17': 'Diecisiete (17)',
      'number_18': 'Dieciocho (18)',
      'number_19': 'Diecinueve (19)',
      'number_20': 'Veinte (20)',
      'number_train': 'Tren de números',
      'ten_frame': 'Marco de diez',
      'number_cake': 'Pastel de números',
      'counting_bears': 'Ositos para contar',
      'number_rocket': 'Cohete de cuenta atrás',
      'number_line': 'Recta numérica',
      'tally_marks': 'Palitos para contar',
      'number_house': 'Casa de los números',
      'number_balloons': 'Globos de números',
      'test_tubes': 'Tubos de ensayo',
      'horseshoe_magnet': 'Imán',
      'lab_coat': 'Bata de laboratorio',
      'safety_goggles': 'Gafas de seguridad',
      'baking_soda_volcano': 'Volcán burbujeante',
      'prism_rainbow': 'Prisma arcoíris',
      'atom_model': 'Modelo de átomo',
      'bean_jar': 'Judía que crece',
      'light_bulb': 'Bombilla',
      'battery': 'Pila',
      'crystal_geode': 'Roca de cristal',
      'rock_collection': 'Colección de piedras',
      'bug_hotel': 'Hotel de insectos',
      'funnel': 'Embudo',
      'petri_dish': 'Placa de Petri',
      'weather_station': 'Estación meteorológica',
      'solar_panel': 'Panel solar',
      'wind_turbine': 'Aerogenerador',
      'balance_scales': 'Balanza',
      'bubbling_flask': 'Matraz burbujeante',
      'gears': 'Engranajes',
      'pulley': 'Polea',
      'bottle_rocket': 'Cohete de botella',
      'water_cycle': 'Ciclo del agua',
      'sundial': 'Reloj de sol',
      'young_scientist': 'Joven científico',
      'circuit': 'Circuito sencillo',
      'slime_jar': 'Bote de slime',
      'pipette': 'Cuentagotas',
      'chemistry_set': 'Kit de ciencias',
      'steam_engine': 'Locomotora de vapor',
      'bullet_train': 'Tren bala',
      'freight_train': 'Tren de mercancías',
      'train_carriage': 'Vagón de pasajeros',
      'station_platform': 'Andén',
      'railway_signal': 'Señal de tren',
      'level_crossing': 'Paso a nivel',
      'station_clock': 'Reloj de la estación',
      'conductor_cap': 'Gorra de maquinista',
      'railway_bridge': 'Puente de tren',
      'train_tunnel': 'Túnel',
      'monorail': 'Monorraíl',
      'funicular': 'Tren de montaña',
      'sleeper_train': 'Coche cama',
      'dining_car': 'Vagón restaurante',
      'guards_van': 'Furgón de cola',
      'water_tower': 'Torre de agua',
      'ticket_office': 'Taquilla',
      'model_railway': 'Tren de juguete',
      'diesel_train': 'Tren diésel',
      'train_whistle': 'Silbato de tren',
      'luggage_cart': 'Carrito de equipaje',
      'snow_train': 'Tren quitanieves',
      'handcar': 'Dresina',
      'departure_board': 'Panel de salidas',
      'roundhouse': 'Cochera de locomotoras',
      'mail_train': 'Tren correo',
      'train_ticket': 'Billete de tren',
      'train_driver': 'Maquinista',
      'toy_train_engine': 'Tren feliz',
      'phoenix': 'Fénix',
      'griffin': 'Grifo',
      'gnome_friend': 'Amigo gnomo',
      'friendly_yeti': 'Yeti simpático',
      'forest_elf': 'Elfo del bosque',
      'pixie': 'Duendecilla',
      'baby_dragon': 'Dragón bebé',
      'unicorn_foal': 'Unicornio bebé',
      'jackalope': 'Liebre con astas',
      'cloud_whale': 'Ballena del cielo',
      'rainbow_snail': 'Caracol arcoíris',
      'moon_cat': 'Gato de la luna',
      'winged_kitten': 'Gatito con alas',
      'tooth_fairy': 'Hada de los dientes',
      'merpup': 'Perrito sirena',
      'dragon_egg': 'Huevo de dragón',
      'sea_pony': 'Poni de mar',
      'flying_pig': 'Cerdito volador',
      'mushroom_sprite': 'Duende seta',
      'lake_monster': 'Monstruo del lago simpático',
      'friendly_giant': 'Gigante amable',
      'wizard_owl': 'Búho mago',
      'centaur': 'Centauro',
      'cloud_sheep': 'Oveja nube',
      'baby_kraken': 'Kraken bebé',
      'star_bunny': 'Conejito estrella',
      'fairy_ring': 'Círculo de hadas',
      'sleeping_dragon': 'Dragón dormilón',
      'gnome_home': 'Casa de gnomo',
      'dragon_rider': 'Paseo en dragón',
      'tugboat': 'Remolcador',
      'fishing_boat': 'Barco de pesca',
      'houseboat': 'Casa flotante',
      'paddle_steamer': 'Barco de vapor de ruedas',
      'catamaran': 'Catamarán',
      'hovercraft': 'Aerodeslizador',
      'speedboat': 'Lancha rápida',
      'junk_boat': 'Junco chino',
      'narrowboat': 'Barco de canal',
      'icebreaker': 'Rompehielos',
      'container_ship': 'Buque portacontenedores',
      'dinghy': 'Botecito',
      'yacht': 'Yate',
      'jet_ski': 'Moto acuática',
      'fireboat': 'Barco de bomberos',
      'tall_ship': 'Gran velero',
      'barge': 'Barcaza',
      'coracle': 'Barca redonda',
      'dragon_boat': 'Barco dragón',
      'dhow': 'Dhow',
      'outrigger_canoe': 'Canoa con balancín',
      'glass_bottom_boat': 'Barco con fondo de cristal',
      'swan_pedalo': 'Hidropedal cisne',
      'bumper_boat': 'Barca de choque',
      'lifeboat': 'Bote salvavidas',
      'research_ship': 'Barco científico',
      'marina': 'Puerto deportivo',
      'sailor_kid': 'Pequeño marinero',
      'canal_lock': 'Esclusa',
      'bath_toy_boat': 'Barquito de baño',
      'tablet': 'Tableta',
      'laptop': 'Portátil',
      'smartphone': 'Teléfono móvil',
      'game_controller': 'Mando de juegos',
      'smart_watch': 'Reloj inteligente',
      'drone': 'Dron',
      'printer': 'Impresora',
      'smart_speaker': 'Altavoz inteligente',
      'desktop_computer': 'Ordenador',
      'computer_mouse': 'Ratón',
      'usb_stick': 'Memoria USB',
      'phone_charger': 'Cargador',
      'earbuds': 'Auriculares',
      'vr_headset': 'Gafas de realidad virtual',
      'video_camera': 'Cámara de vídeo',
      'robot_vacuum': 'Robot aspirador',
      'e_reader': 'Lector de libros',
      'webcam': 'Cámara web',
      'game_console': 'Videoconsola',
      'handheld_game': 'Consola portátil',
      'tv_remote': 'Mando de la tele',
      'joystick': 'Palanca de juegos',
      'satellite_dish': 'Antena parabólica',
      'power_bank': 'Batería externa',
      'coding_bot': 'Robot programable',
      'printer_3d': 'Impresora 3D',
      'projector': 'Proyector',
      'arcade_machine': 'Máquina recreativa',
      'wifi_router': 'Router wifi',
      'stylus_pen': 'Tableta de dibujo',
      'farmer': 'Granjero',
      'farmhouse': 'Casa de campo',
      'milk_churn': 'Lechera',
      'apple_orchard': 'Huerto de manzanos',
      'pumpkin_patch': 'Campo de calabazas',
      'corn_field': 'Maizal',
      'vegetable_patch': 'Huerto',
      'green_watering_can': 'Regadera verde',
      'egg_basket': 'Cesta de huevos',
      'beehive_box': 'Colmenas',
      'farm_gate': 'Portón de granja',
      'sheepdog': 'Perro pastor',
      'combine_harvester': 'Cosechadora',
      'grain_silo': 'Silo de grano',
      'baby_calf': 'Ternerito',
      'horse_stable': 'Establo',
      'farm_stall': 'Puesto de la granja',
      'berry_picking': 'Recogiendo bayas',
      'wheat_sheaf': 'Gavilla de trigo',
      'seed_packets': 'Sobres de semillas',
      'cabbage': 'Repollo',
      'enormous_turnip': 'El nabo gigante',
      'sheep_shearing': 'Jersey de lana',
      'muddy_piglets': 'Cerditos en el barro',
      'hay_ride': 'Paseo en carro de heno',
      'rooster_vane': 'Veleta de gallo',
      'cornucopia': 'Cesta de la cosecha',
      'corn_maze': 'Laberinto de maíz',
      'rooster_crow': 'Gallo madrugador',
      'barn_owl': 'Lechuza',
      'hero_girl': 'Superheroína',
      'hero_boy': 'Superhéroe',
      'flying_hero': 'Héroe volador',
      'hero_dog': 'Superperrito',
      'hero_cat': 'Supergatito',
      'hero_mask': 'Antifaz de héroe',
      'hero_boots': 'Botas de héroe',
      'hero_belt': 'Cinturón de héroe',
      'hero_badge': 'Insignia de héroe',
      'hero_shield': 'Escudo de héroe',
      'hero_car': 'Coche de héroe',
      'hero_jet': 'Avión de héroe',
      'hero_hq': 'Cuartel de héroes',
      'kitten_rescue': 'Rescate del gatito',
      'hero_team': 'Equipo de héroes',
      'hero_signal': 'Señal de héroe',
      'hero_bike': 'Bici de héroe',
      'hero_hamster': 'Superhámster',
      'robot_sidekick': 'Robot ayudante',
      'power_gloves': 'Guantes de héroe',
      'hero_watch': 'Reloj de héroe',
      'hero_glider': 'Planeador de héroe',
      'speedy_hero': 'Héroe veloz',
      'strong_hero': 'Héroe fuerte',
      'hero_training': 'Entrenamiento de héroes',
      'hero_trophy': 'Trofeo de héroe',
      'hero_grandma': 'Superabuela',
      'hero_baby': 'Superbebé',
      'hero_teddy': 'Superosito',
      'hero_comic': 'Cómic de héroes',
      'washing_hands': 'Lavarse las manos',
      'brushing_teeth': 'Cepillarse los dientes',
      'healthy_plate': 'Plato saludable',
      'fruit_bowl': 'Frutero',
      'glass_of_water': 'Vaso de agua',
      'morning_stretch': 'Estiramientos por la mañana',
      'tree_pose': 'Postura del árbol',
      'jogging': 'Salir a correr',
      'bike_ride': 'Paseo en bici',
      'swimming': 'Nadar',
      'skipping': 'Saltar a la comba',
      'sleeping_well': 'Dormir bien',
      'sun_safety': 'Protección solar',
      'tissue_sneeze': 'Estornudo en el pañuelo',
      'veggie_basket': 'Cesta de verduras',
      'salad_bowl': 'Ensaladera',
      'smoothie': 'Batido de frutas',
      'lunch_box': 'Almuerzo sano',
      'doctor_checkup': 'Revisión médica',
      'happy_heart': 'Corazón feliz',
      'strong_muscles': 'Músculos fuertes',
      'drinking_milk': 'Vaso de leche',
      'nature_walk': 'Paseo por la naturaleza',
      'breakfast_table': 'Hora del desayuno',
      'jumping_jacks': 'Saltos de tijera',
      'calm_breathing': 'Respirar con calma',
      'clean_teeth_smile': 'Sonrisa brillante',
      'hair_brushing': 'Cepillarse el pelo',
      'water_bottle_kid': 'Bebe agua',
      'tidy_up': 'Hora de recoger',
      'meerkat': 'Suricata',
      'warthog': 'Facóquero',
      'gazelle': 'Gacela',
      'wildebeest': 'Ñu',
      'fennec_fox': 'Zorro del desierto',
      'desert_tortoise': 'Tortuga del desierto',
      'oasis': 'Oasis',
      'sand_dunes': 'Dunas de arena',
      'baobab_tree': 'Baobab',
      'acacia_tree': 'Acacia',
      'termite_mound': 'Termitero',
      'jackrabbit': 'Liebre del desierto',
      'roadrunner': 'Correcaminos',
      'aardvark': 'Cerdo hormiguero',
      'safari_jeep': 'Jeep de safari',
      'safari_hat': 'Sombrero de safari',
      'watering_hole': 'Abrevadero',
      'savanna_sunset': 'Atardecer en la sabana',
      'prickly_pear': 'Nopal',
      'tumbleweed': 'Planta rodadora',
      'desert_flower': 'Flor del desierto',
      'balloon_safari': 'Safari en globo',
      'camel_caravan': 'Caravana de camellos',
      'dung_beetle': 'Escarabajo pelotero',
      'weaver_nest': 'Nido de tejedor',
      'leopard': 'Leopardo',
      'secretary_bird': 'Pájaro secretario',
      'mongoose': 'Mangosta',
      'buffalo': 'Búfalo',
      'desert_camp': 'Campamento en el desierto',
      'happy_avocado': 'Aguacate feliz',
      'sushi_roll': 'Amigos sushi',
      'dumplings': 'Amigos dumplings',
      'rice_ball': 'Bola de arroz',
      'pineapple_pal': 'Piña amiga',
      'kiwi_slice': 'Rodaja de kiwi',
      'mango_smile': 'Mango sonriente',
      'coconut_friend': 'Coco amigo',
      'pea_pod_family': 'Guisantes en su vaina',
      'bento_box': 'Caja bento',
      'steamed_bun': 'Bollo al vapor',
      'pudding_cup': 'Flan tembloroso',
      'macaron_stack': 'Torre de macarons',
      'fruit_kebab': 'Brocheta de fruta',
      'berry_tart': 'Tarta de frutos rojos',
      'boba_tea': 'Té de burbujas',
      'cherry_twins': 'Cerezas gemelas',
      'fries_box': 'Patatas felices',
      'mochi_trio': 'Amigos mochi',
      'boiled_egg': 'Huevo amigo',
      'blueberry_bunch': 'Grupo de arándanos',
      'spring_roll': 'Rollitos de primavera',
      'tofu_cube': 'Cubo de tofu',
      'happy_burrito': 'Burrito feliz',
      'yogurt_pot': 'Tarrina de yogur',
      'pepper_pals': 'Pimientos amigos',
      'happy_radish': 'Rábano feliz',
      'fortune_cookie': 'Galleta de la fortuna',
      'jelly_beans': 'Bote de gominolas',
      'dragon_fruit': 'Pitaya',
      'ballerina': 'Bailarina',
      'tap_dancer': 'Bailarina de claqué',
      'hip_hop_dancer': 'Bailarín urbano',
      'theatre_masks': 'Máscaras de teatro',
      'stage_lights': 'Luces del escenario',
      'karaoke': 'Estrella del canto',
      'show_ticket': 'Entrada del espectáculo',
      'magician': 'Mago',
      'marionette': 'Marioneta',
      'costume_trunk': 'Baúl de disfraces',
      'tap_shoes': 'Zapatos de claqué',
      'disco_dancer': 'Bailarín de disco',
      'ribbon_dancer': 'Bailarina de cinta',
      'cheerleader': 'Animadora',
      'dance_studio': 'Estudio de baile',
      'theatre_seats': 'Butacas de teatro',
      'curtain_call': 'Saludo final',
      'folk_dancers': 'Baile en círculo',
      'ice_dancer': 'Bailarina sobre hielo',
      'breakdancer': 'Bailarín de breakdance',
      'dance_mat': 'Alfombra de baile',
      'music_speaker': 'Altavoz de fiesta',
      'dressing_room': 'Espejo del camerino',
      'talent_show': 'Concurso de talentos',
      'lion_dance': 'Danza del león',
      'conga_line': 'Baile de fiesta',
      'tambourine_dancer': 'Baile con pandereta',
      'microphone_star': 'Estrella brillante',
      'marching_drummer': 'Tambor de desfile',
      'shadow_puppets': 'Sombras chinescas',
      'sparrow': 'Gorrión',
      'blue_tit': 'Herrerillo',
      'cardinal': 'Cardenal',
      'goldfinch': 'Jilguero',
      'bluebird': 'Azulejo',
      'kookaburra': 'Cucaburra',
      'pelican': 'Pelícano',
      'magpie': 'Urraca',
      'wren': 'Chochín',
      'budgie': 'Periquito',
      'lovebirds': 'Inseparables',
      'cockatiel': 'Ninfa',
      'canary': 'Canario',
      'dove': 'Paloma',
      'swallow': 'Golondrina',
      'pheasant': 'Faisán',
      'quail': 'Codorniz',
      'emu': 'Emú',
      'scarlet_ibis': 'Ibis escarlata',
      'hoopoe': 'Abubilla',
      'bee_eater': 'Abejaruco',
      'oriole': 'Oropéndola',
      'albatross': 'Albatros',
      'blackbird': 'Mirlo',
      'starling': 'Estornino',
      'mandarin_duck': 'Pato mandarín',
      'lyrebird': 'Ave lira',
      'dancing_crane': 'Grulla bailarina',
      'bird_feeder': 'Comedero de pájaros',
      'birdwatching': 'Observar pájaros',
      'electric_car': 'Coche eléctrico',
      'charging_station': 'Estación de carga',
      'car_wash': 'Lavadero de coches',
      'garage_workshop': 'Taller de coches',
      'parking_lot': 'Aparcamiento',
      'roundabout': 'Rotonda',
      'zebra_crossing': 'Paso de cebra',
      'stop_sign': 'Señales de tráfico',
      'toll_booth': 'Peaje',
      'highway': 'Autopista',
      'mountain_road': 'Carretera de montaña',
      'convertible': 'Descapotable',
      'limousine': 'Limusina larga',
      'pickup_truck': 'Camioneta',
      'car_transporter': 'Camión portacoches',
      'concrete_truck': 'Hormigonera',
      'recycling_truck': 'Camión de reciclaje',
      'go_kart': 'Kart',
      'monster_truck': 'Camión monstruo',
      'vintage_car': 'Coche antiguo',
      'sports_car': 'Deportivo',
      'steering_wheel': 'Volante',
      'toy_car_track': 'Pista de coches de juguete',
      'road_trip': 'Viaje en coche',
      'drive_in_movie': 'Autocine',
      'bike_lane': 'Carril bici',
      'petrol_pump': 'Surtidor de gasolina',
      'tyre_change': 'Cambio de rueda',
      'car_dashboard': 'Salpicadero',
      'minibus': 'Microbús',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String categoryName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flowers_garden': 'Flores y jardín',
      'pets_farm': 'Mascotas y granja',
      'wild_animals': 'Animales salvajes',
      'birds_insects': 'Aves e insectos',
      'underwater_world': 'Mundo submarino',
      'vehicles': 'Vehículos',
      'buildings_places': 'Edificios y lugares',
      'fruits_vegetables': 'Frutas y verduras',
      'sky_weather': 'Cielo y clima',
      'toys_imagination': 'Juguetes e imaginación',
      'food_treats': 'Delicias ricas',
      'dino_world': 'Mundo dino',
      'music_time': 'Hora de música',
      'sports_games': 'Deportes y juegos',
      'clothes_dressup': 'Ropa y disfraces',
      'around_home': 'En casa',
      'bath_bedtime': 'Baño y a dormir',
      'school_time': 'Hora del cole',
      'beach_summer': 'Playa y verano',
      'party_time': 'Hora de fiesta',
      'fairy_tales': 'Cuentos de hadas',
      'winter_fun': 'Diversión de invierno',
      'camping_outdoors': 'Campamento y aire libre',
      'shapes_patterns': 'Formas y patrones',
      'monsters_robots': 'Monstruos y robots',
      'space_adventure': 'Aventura espacial',
      'baby_animals': 'Animales bebés',
      'helpers_jobs': 'Ayudantes y oficios',
      'construction_site': 'Obras',
      'woodland_forest': 'Amigos del bosque',
      'rainforest': 'Selva tropical',
      'park_playground': 'Parque y columpios',
      'kitchen_baking': 'Cocina y repostería',
      'circus_fair': 'Circo y feria',
      'feelings_faces': 'Emociones y caras',
      'pirate_adventure': 'Aventura pirata',
      'arts_crafts': 'Arte y manualidades',
      'shop_market': 'Tiendas y mercado',
      'pond_river': 'Estanque y río',
      'travel_time': 'De viaje',
      'alphabet_abc': 'Abecedario ABC',
      'numbers_123': 'Números 123',
      'science_lab': 'Pequeños científicos',
      'trains_railway': 'Trenes y ferrocarril',
      'magical_creatures': 'Criaturas mágicas',
      'boats_ships': 'Barcos y buques',
      'tech_gadgets': 'Tecnología y aparatos',
      'farm_harvest': 'Granja y cosecha',
      'little_heroes': 'Pequeños héroes',
      'healthy_me': 'Sano y feliz',
      'desert_savanna': 'Desierto y sabana',
      'cute_food': 'Comida adorable',
      'dance_show': 'Baile y espectáculo',
      'bird_friends': 'Amigos pájaros',
      'cars_roads': 'Coches y carreteras',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String colorName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'red': 'Rojo',
      'orange': 'Naranja',
      'yellow': 'Amarillo',
      'green': 'Verde',
      'light_green': 'Verde claro',
      'blue': 'Azul',
      'sky_blue': 'Celeste',
      'purple': 'Morado',
      'pink': 'Rosa',
      'brown': 'Marrón',
      'black': 'Negro',
      'white': 'Blanco',
      'grey': 'Gris',
      'peach': 'Melocotón',
      'teal': 'Verde azulado',
      'dark_blue': 'Azul oscuro',
      'lavender': 'Lavanda',
      'mint': 'Menta',
      'lemon': 'Limón',
      'coral': 'Coral',
      'magenta': 'Magenta',
      'gold': 'Dorado',
      'olive': 'Oliva',
      'maroon': 'Granate',
      'cream': 'Crema',
      'baby_blue': 'Azul bebé',
      'rose': 'Rosa palo',
      'sand': 'Arena',
      'forest': 'Verde bosque',
      'indigo': 'Índigo',
      'lilac': 'Lila',
      'charcoal': 'Carbón',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String toolName(String tool) {
    String _temp0 = intl.Intl.selectLogic(tool, {
      'pencil': 'Lápiz',
      'crayon': 'Cera',
      'marker': 'Rotulador',
      'watercolor': 'Acuarela',
      'eraser': 'Goma',
      'other': 'tool',
    });
    return '$_temp0';
  }

  @override
  String brushSizeName(String size) {
    String _temp0 = intl.Intl.selectLogic(size, {
      'small': 'Pequeño',
      'medium': 'Mediano',
      'large': 'Grande',
      'other': 'size',
    });
    return '$_temp0';
  }

  @override
  String stickerName(String kind) {
    String _temp0 = intl.Intl.selectLogic(kind, {
      'star': 'estrella',
      'heart': 'corazón',
      'flower': 'flor',
      'smiley': 'carita',
      'rainbow': 'arcoíris',
      'other': 'kind',
    });
    return '$_temp0';
  }
}
