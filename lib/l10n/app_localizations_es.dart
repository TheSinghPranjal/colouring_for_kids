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
