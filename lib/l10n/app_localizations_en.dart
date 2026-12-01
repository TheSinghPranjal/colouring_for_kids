// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for English (`en`).
class AppLocalizationsEn extends AppLocalizations {
  AppLocalizationsEn([String locale = 'en']) : super(locale);

  @override
  String get appTitle => 'Color Sprout';

  @override
  String get back => 'Back';

  @override
  String get cancel => 'Cancel';

  @override
  String get yes => 'Yes';

  @override
  String get no => 'No';

  @override
  String get play => 'Play';

  @override
  String get keepColoring => 'Keep Coloring';

  @override
  String keepColoringPicture(String title) {
    return 'Keep Coloring $title';
  }

  @override
  String get myArtwork => 'My Artwork';

  @override
  String get grownUps => 'Grown-ups';

  @override
  String get grownUpsSettings => 'Grown-ups settings';

  @override
  String get splashSemantics => 'Color Sprout is starting. Tap to skip.';

  @override
  String get pickAPicture => 'Pick a Picture';

  @override
  String get continueColoring => 'Continue Coloring';

  @override
  String continuePicture(String title) {
    return 'Continue $title';
  }

  @override
  String pictureCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count pictures',
      one: '1 picture',
    );
    return '$_temp0';
  }

  @override
  String categoryCardSemantics(String title, String pictures) {
    return '$title, $pictures';
  }

  @override
  String pictureStarted(String title) {
    return '$title, started';
  }

  @override
  String get sayPickColor => 'Pick a color, then put it on the picture!';

  @override
  String get startAgainQuestion => 'Start this picture again?';

  @override
  String get startAgain => 'Start again';

  @override
  String get keepIt => 'Keep it';

  @override
  String get savedSay => 'Your picture is saved!';

  @override
  String get tryAgain => 'Try again';

  @override
  String get pictureCouldNotOpen => 'Sorry, this picture couldn\'t open.';

  @override
  String get undo => 'Undo';

  @override
  String get redo => 'Redo';

  @override
  String get startPictureAgain => 'Start picture again';

  @override
  String get soundOn => 'Sound on';

  @override
  String get soundOff => 'Sound off';

  @override
  String get save => 'Save';

  @override
  String get dragColorHint => 'Drag a color onto a part or the background!';

  @override
  String get savingPicture => 'Saving your picture…';

  @override
  String coloringPictureSemantics(String title) {
    return 'Coloring picture: $title';
  }

  @override
  String get modeFill => 'Fill';

  @override
  String get modeDraw => 'Draw';

  @override
  String get modeStickers => 'Stickers';

  @override
  String modeSemantics(String mode) {
    return '$mode mode';
  }

  @override
  String get clear => 'Clear';

  @override
  String get clearDrawing => 'Clear drawing';

  @override
  String brushSemantics(String size) {
    return '$size brush';
  }

  @override
  String stickerSemantics(String name) {
    return '$name sticker';
  }

  @override
  String get moreColors => 'More colors';

  @override
  String get sharingNotAvailable => 'Sharing is not available on this device.';

  @override
  String get picture => 'Picture';

  @override
  String yourPictureSemantics(String title) {
    return 'Your $title picture';
  }

  @override
  String get colorAnotherPicture => 'Color Another Picture';

  @override
  String get backToGallery => 'Back to Gallery';

  @override
  String get savePicture => 'Save Picture';

  @override
  String get share => 'Share';

  @override
  String get savedToPhotos => 'Saved to your photos!';

  @override
  String get savedInMyArtwork => 'Saved in My Artwork!';

  @override
  String get keptSafeInMyArtwork => 'Kept safe in My Artwork';

  @override
  String get saveFailed => 'Oops! That didn\'t save.';

  @override
  String get savedInAppDetail => 'You can share it from here any time.';

  @override
  String get permissionDeniedDetail =>
      'Photo access is off, so the picture was not added to the gallery. A grown-up can allow it in Settings, or use Share.';

  @override
  String get saveFailedDetail => 'Your picture is still here. Please try again.';

  @override
  String get yourPicturesLiveHere => 'Your pictures will live here!';

  @override
  String get startColoring => 'Start Coloring';

  @override
  String get throwAwayQuestion => 'Throw away this picture?';

  @override
  String get throwAway => 'Throw away';

  @override
  String lookAtPicture(String title) {
    return 'Look at $title';
  }

  @override
  String get continueColoringTooltip => 'Continue coloring';

  @override
  String get preview => 'Preview';

  @override
  String get delete => 'Delete';

  @override
  String get forGrownUps => 'For grown-ups';

  @override
  String parentGateQuestion(int a, int b) {
    return 'To continue, tap the answer to $a + $b.';
  }

  @override
  String get dragColorOntoPicture => 'Drag a color onto the picture';

  @override
  String get settingsTitle => 'For Grown-ups';

  @override
  String get sectionLanguage => 'Language';

  @override
  String get languageNote => 'Changes every word in the app and the spoken prompts.';

  @override
  String get sectionAppearance => 'Appearance';

  @override
  String get themeSystem => 'Auto';

  @override
  String get themeLight => 'Light';

  @override
  String get themeDark => 'Dark';

  @override
  String get themeSystemNote => 'Follows the light or dark setting on this device.';

  @override
  String get themeLightNote => 'Bright and sunny, best for daytime.';

  @override
  String get themeDarkNote => 'Softer colours that are easier on the eyes at night.';

  @override
  String get sectionSoundAndFeel => 'Sound & feel';

  @override
  String get music => 'Music';

  @override
  String get musicNote => 'A calm background tune';

  @override
  String get soundEffects => 'Sound effects';

  @override
  String get soundEffectsNote => 'Soft clicks and chimes';

  @override
  String get spokenPrompts => 'Spoken prompts';

  @override
  String get spokenPromptsNote => 'Says colour names and short tips';

  @override
  String get vibration => 'Vibration';

  @override
  String get vibrationNote => 'A gentle buzz on taps';

  @override
  String get reduceMotion => 'Reduce motion';

  @override
  String get reduceMotionNote => 'Fewer animations and sparkles';

  @override
  String get sectionHelp => 'Help for your child';

  @override
  String get howToPlay => 'How to play';

  @override
  String get howToPlayNote => 'A quick picture guide to share with your child';

  @override
  String get demonstration => 'Demonstration';

  @override
  String get demonstrationNote => 'Shows how to drag a colour on first use';

  @override
  String get showDemoAgain => 'Show the demonstration again';

  @override
  String get demoWillPlay => 'It will play next time a picture opens.';

  @override
  String get automaticHints => 'Automatic hints';

  @override
  String get automaticHintsNote => 'Gently highlights a part to color after a pause';

  @override
  String get sectionAgeMode => 'Age mode';

  @override
  String get ageLittleArtist => 'Little Artist';

  @override
  String get ageLittleArtistAges => 'Ages 2–3';

  @override
  String get ageCreativeExplorer => 'Creative Explorer';

  @override
  String get ageCreativeExplorerAges => 'Ages 4–5';

  @override
  String get ageLittleNote => 'Bigger colour buttons, three simple drawing tools, no stickers.';

  @override
  String get ageExplorerNote => 'All four drawing tools, brush sizes, extra colours and stickers.';

  @override
  String get sectionCreativeTools => 'Creative tools';

  @override
  String get drawingTools => 'Drawing tools';

  @override
  String get drawingToolsNote => 'Pencil, crayon, marker, watercolor and eraser';

  @override
  String get stickers => 'Stickers';

  @override
  String get stickersNote => 'Optional sticker tray (Creative Explorer)';

  @override
  String get defaultBrushSize => 'Default brush size';

  @override
  String get sectionStorage => 'Artwork storage';

  @override
  String picturesSavedOnDevice(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count pictures saved on this device',
      one: '1 picture saved on this device',
      zero: 'No pictures saved on this device',
    );
    return '$_temp0';
  }

  @override
  String get storageNote =>
      'Editable pictures are stored privately inside the app. Saved PNGs go to the photo gallery when allowed, and a copy is kept in the app for sharing.';

  @override
  String get deleteAllArtwork => 'Delete all artwork';

  @override
  String get deleteAllNote => 'Pictures already saved to the photo gallery are not affected.';

  @override
  String get deleteAllQuestion => 'Delete all artwork?';

  @override
  String get deleteAllWarning => 'This removes every editable picture from this device. It cannot be undone.';

  @override
  String get deleteAll => 'Delete all';

  @override
  String get sectionPrivacy => 'Privacy';

  @override
  String get privacyNote =>
      'Color Sprout works fully offline. It has no accounts, no ads, no in-app purchases, no analytics and no tracking, and it never asks for a name, photos, contacts or the microphone. Photo access is requested only to add a picture to the gallery when Save Picture is tapped, and declining it keeps everything working.';

  @override
  String get howToPlayTitle => 'How to Play';

  @override
  String get howStep1Title => 'Pick a picture';

  @override
  String get howStep1Body => 'Tap Play, choose a group you like, then tap a picture to open it.';

  @override
  String get howStep2Title => 'Choose a colour';

  @override
  String get howStep2Body => 'Tap any colour at the bottom of the screen. A tick shows which one you picked.';

  @override
  String get howStep3Title => 'Fill it in';

  @override
  String get howStep3Body => 'Tap a part of the picture, or drag the colour onto it, to fill it with colour.';

  @override
  String get howStep4Title => 'Draw and add stickers';

  @override
  String get howStep4Body =>
      'Switch to Draw to use crayons, pencils and more. Stickers add stars, hearts and rainbows.';

  @override
  String get howStep5Title => 'Oops? No problem!';

  @override
  String get howStep5Body => 'Tap Undo to take back the last change, or Start again for a fresh page.';

  @override
  String get howStep6Title => 'Save and share';

  @override
  String get howStep6Body =>
      'Tap Save to keep your picture in My Artwork. A grown-up can share it with family.';

  @override
  String get next => 'Next';

  @override
  String get previous => 'Back';

  @override
  String get letsPlay => 'Let\'s play!';

  @override
  String stepOf(int current, int total) {
    return 'Step $current of $total';
  }

  @override
  String pictureName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flower': 'Flower',
      'flower_pot': 'Flower Pot',
      'tree': 'Tree',
      'mushroom': 'Mushroom',
      'leaf': 'Leaf',
      'tulip': 'Tulip',
      'sunflower': 'Sunflower',
      'cactus': 'Cactus',
      'rose': 'Rose',
      'daisy': 'Daisy',
      'cat': 'Cat',
      'dog': 'Dog',
      'cow': 'Cow',
      'pig': 'Pig',
      'chicken': 'Chicken',
      'horse': 'Horse',
      'sheep': 'Sheep',
      'rabbit': 'Rabbit',
      'goat': 'Goat',
      'mouse': 'Mouse',
      'elephant': 'Elephant',
      'turtle': 'Turtle',
      'lion': 'Lion',
      'monkey': 'Monkey',
      'giraffe': 'Giraffe',
      'zebra': 'Zebra',
      'panda': 'Panda',
      'fox': 'Fox',
      'hippo': 'Hippo',
      'koala': 'Koala',
      'bird': 'Bird',
      'duck': 'Duck',
      'owl': 'Owl',
      'butterfly': 'Butterfly',
      'bee': 'Bee',
      'ladybug': 'Ladybug',
      'snail': 'Snail',
      'parrot': 'Parrot',
      'penguin': 'Penguin',
      'dragonfly': 'Dragonfly',
      'fish': 'Fish',
      'octopus': 'Octopus',
      'whale': 'Whale',
      'crab': 'Crab',
      'seahorse': 'Seahorse',
      'starfish': 'Starfish',
      'dolphin': 'Dolphin',
      'jellyfish': 'Jellyfish',
      'shark': 'Shark',
      'clam': 'Clam',
      'car': 'Car',
      'bus': 'Bus',
      'train': 'Train',
      'airplane': 'Airplane',
      'boat': 'Boat',
      'bicycle': 'Bicycle',
      'truck': 'Truck',
      'helicopter': 'Helicopter',
      'motorcycle': 'Motorcycle',
      'submarine': 'Submarine',
      'house': 'House',
      'school': 'School',
      'castle': 'Castle',
      'shop': 'Shop',
      'windmill': 'Windmill',
      'barn': 'Barn',
      'lighthouse': 'Lighthouse',
      'igloo': 'Igloo',
      'tent': 'Tent',
      'bridge': 'Bridge',
      'apple': 'Apple',
      'banana': 'Banana',
      'strawberry': 'Strawberry',
      'carrot': 'Carrot',
      'corn': 'Corn',
      'grapes': 'Grapes',
      'watermelon': 'Watermelon',
      'pear': 'Pear',
      'tomato': 'Tomato',
      'broccoli': 'Broccoli',
      'sun': 'Sun',
      'cloud': 'Cloud',
      'rainbow': 'Rainbow',
      'moon': 'Moon',
      'snowman': 'Snowman',
      'star_sky': 'Star',
      'lightning': 'Lightning',
      'umbrella': 'Umbrella',
      'hot_air_balloon': 'Balloon',
      'raincloud': 'Rain Cloud',
      'teddy_bear': 'Teddy Bear',
      'ball': 'Ball',
      'kite': 'Kite',
      'toy_robot': 'Toy Robot',
      'toy_rocket': 'Toy Rocket',
      'drum': 'Drum',
      'blocks': 'Blocks',
      'doll': 'Doll',
      'yo_yo': 'Yo-yo',
      'puzzle': 'Puzzle',
      'dandelion': 'Dandelion',
      'lotus': 'Lotus',
      'poppy': 'Poppy',
      'bluebell': 'Bluebell',
      'cherry_blossom': 'Cherry Blossom',
      'bouquet': 'Bouquet',
      'watering_can': 'Watering Can',
      'wheelbarrow': 'Wheelbarrow',
      'birdhouse': 'Birdhouse',
      'garden_gnome': 'Garden Gnome',
      'pine_tree': 'Pine Tree',
      'palm_tree': 'Palm Tree',
      'acorn': 'Acorn',
      'clover': 'Clover',
      'seedling': 'Seedling',
      'shovel': 'Shovel',
      'garden_bench': 'Garden Bench',
      'beehive': 'Beehive',
      'lily_pad': 'Lily Pad',
      'lavender': 'Lavender',
      'hamster': 'Hamster',
      'guinea_pig': 'Guinea Pig',
      'fish_bowl': 'Fish Bowl',
      'donkey': 'Donkey',
      'llama': 'Llama',
      'rooster': 'Rooster',
      'chick': 'Chick',
      'turkey': 'Turkey',
      'goose': 'Goose',
      'lamb': 'Lamb',
      'piglet': 'Piglet',
      'puppy': 'Puppy',
      'kitten': 'Kitten',
      'pony': 'Pony',
      'calf': 'Calf',
      'tractor': 'Tractor',
      'scarecrow': 'Scarecrow',
      'dog_house': 'Dog House',
      'hay_bale': 'Hay Bale',
      'hen_house': 'Hen House',
      'tiger': 'Tiger',
      'bear': 'Bear',
      'rhino': 'Rhino',
      'kangaroo': 'Kangaroo',
      'crocodile': 'Crocodile',
      'camel': 'Camel',
      'deer': 'Deer',
      'wolf': 'Wolf',
      'raccoon': 'Raccoon',
      'squirrel': 'Squirrel',
      'hedgehog': 'Hedgehog',
      'sloth': 'Sloth',
      'gorilla': 'Gorilla',
      'cheetah': 'Cheetah',
      'polar_bear': 'Polar Bear',
      'frog': 'Frog',
      'snake': 'Snake',
      'moose': 'Moose',
      'beaver': 'Beaver',
      'skunk': 'Skunk',
      'flamingo': 'Flamingo',
      'peacock': 'Peacock',
      'swan': 'Swan',
      'eagle': 'Eagle',
      'toucan': 'Toucan',
      'hummingbird': 'Hummingbird',
      'woodpecker': 'Woodpecker',
      'pigeon': 'Pigeon',
      'ostrich': 'Ostrich',
      'stork': 'Stork',
      'puffin': 'Puffin',
      'crow': 'Crow',
      'ant': 'Ant',
      'caterpillar': 'Caterpillar',
      'grasshopper': 'Grasshopper',
      'spider': 'Spider',
      'firefly': 'Firefly',
      'beetle': 'Beetle',
      'moth': 'Moth',
      'worm': 'Worm',
      'sea_turtle': 'Sea Turtle',
      'squid': 'Squid',
      'lobster': 'Lobster',
      'shrimp': 'Shrimp',
      'stingray': 'Stingray',
      'pufferfish': 'Pufferfish',
      'clownfish': 'Clownfish',
      'angelfish': 'Angelfish',
      'swordfish': 'Swordfish',
      'seal': 'Seal',
      'walrus': 'Walrus',
      'narwhal': 'Narwhal',
      'eel': 'Eel',
      'coral': 'Coral',
      'sea_urchin': 'Sea Urchin',
      'conch': 'Seashell',
      'anchor': 'Anchor',
      'treasure_chest': 'Treasure Chest',
      'sea_otter': 'Sea Otter',
      'seaweed': 'Seaweed',
      'fire_truck': 'Fire Truck',
      'police_car': 'Police Car',
      'ambulance': 'Ambulance',
      'taxi': 'Taxi',
      'digger': 'Digger',
      'cement_mixer': 'Cement Mixer',
      'race_car': 'Race Car',
      'van': 'Van',
      'jeep': 'Jeep',
      'garbage_truck': 'Garbage Truck',
      'ice_cream_truck': 'Ice Cream Truck',
      'tow_truck': 'Tow Truck',
      'sailboat': 'Sailboat',
      'ship': 'Ship',
      'canoe': 'Canoe',
      'scooter': 'Scooter',
      'skateboard': 'Skateboard',
      'tram': 'Tram',
      'cable_car': 'Cable Car',
      'blimp': 'Blimp',
      'hospital': 'Hospital',
      'fire_station': 'Fire Station',
      'skyscraper': 'Skyscraper',
      'apartment': 'Apartment',
      'cottage': 'Cottage',
      'treehouse': 'Treehouse',
      'pyramid': 'Pyramid',
      'library': 'Library',
      'bakery': 'Bakery',
      'cafe': 'Cafe',
      'wishing_well': 'Wishing Well',
      'fountain': 'Fountain',
      'gazebo': 'Gazebo',
      'log_cabin': 'Log Cabin',
      'clock_tower': 'Clock Tower',
      'hut': 'Hut',
      'playground_slide': 'Slide',
      'swing_set': 'Swing Set',
      'carousel': 'Carousel',
      'ferris_wheel': 'Ferris Wheel',
      'orange': 'Orange',
      'lemon': 'Lemon',
      'cherry': 'Cherries',
      'pineapple': 'Pineapple',
      'peach': 'Peach',
      'plum': 'Plum',
      'kiwi': 'Kiwi',
      'mango': 'Mango',
      'coconut': 'Coconut',
      'avocado': 'Avocado',
      'blueberries': 'Blueberries',
      'pumpkin': 'Pumpkin',
      'eggplant': 'Eggplant',
      'potato': 'Potato',
      'onion': 'Onion',
      'peas': 'Peas',
      'bell_pepper': 'Bell Pepper',
      'cucumber': 'Cucumber',
      'radish': 'Radish',
      'lettuce': 'Lettuce',
      'snowflake': 'Snowflake',
      'tornado': 'Tornado',
      'windsock': 'Windsock',
      'planet': 'Planet',
      'comet': 'Comet',
      'earth': 'Earth',
      'raindrop': 'Raindrop',
      'rain_boots': 'Rain Boots',
      'raincoat': 'Raincoat',
      'thermometer': 'Thermometer',
      'mountain': 'Mountain',
      'volcano': 'Volcano',
      'sunset': 'Sunset',
      'parachute': 'Parachute',
      'weather_vane': 'Weather Vane',
      'sun_cloud': 'Sun and Cloud',
      'snow_cloud': 'Snow Cloud',
      'sunglasses': 'Sunglasses',
      'mittens': 'Mittens',
      'satellite': 'Satellite',
      'spinning_top': 'Spinning Top',
      'rubber_duck': 'Rubber Duck',
      'toy_train': 'Toy Train',
      'rocking_horse': 'Rocking Horse',
      'xylophone': 'Xylophone',
      'balloons': 'Balloons',
      'jack_in_the_box': 'Jack in the Box',
      'sandcastle': 'Sandcastle',
      'magic_wand': 'Magic Wand',
      'unicorn': 'Unicorn',
      'dragon': 'Dragon',
      'dinosaur': 'Dinosaur',
      'wizard_hat': 'Wizard Hat',
      'crown': 'Crown',
      'pirate_ship': 'Pirate Ship',
      'ufo': 'UFO',
      'alien': 'Alien',
      'astronaut': 'Astronaut',
      'toy_piano': 'Toy Piano',
      'paper_plane': 'Paper Plane',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String categoryName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flowers_garden': 'Flowers & Garden',
      'pets_farm': 'Pets & Farm',
      'wild_animals': 'Wild Animals',
      'birds_insects': 'Birds & Insects',
      'underwater_world': 'Underwater World',
      'vehicles': 'Vehicles',
      'buildings_places': 'Buildings & Places',
      'fruits_vegetables': 'Fruits & Vegetables',
      'sky_weather': 'Sky & Weather',
      'toys_imagination': 'Toys & Imagination',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String colorName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'red': 'Red',
      'orange': 'Orange',
      'yellow': 'Yellow',
      'green': 'Green',
      'light_green': 'Light green',
      'blue': 'Blue',
      'sky_blue': 'Sky blue',
      'purple': 'Purple',
      'pink': 'Pink',
      'brown': 'Brown',
      'black': 'Black',
      'white': 'White',
      'grey': 'Grey',
      'peach': 'Peach',
      'teal': 'Teal',
      'dark_blue': 'Dark blue',
      'lavender': 'Lavender',
      'mint': 'Mint',
      'lemon': 'Lemon',
      'coral': 'Coral',
      'magenta': 'Magenta',
      'gold': 'Gold',
      'olive': 'Olive',
      'maroon': 'Maroon',
      'cream': 'Cream',
      'baby_blue': 'Baby blue',
      'rose': 'Rose',
      'sand': 'Sand',
      'forest': 'Forest',
      'indigo': 'Indigo',
      'lilac': 'Lilac',
      'charcoal': 'Charcoal',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String toolName(String tool) {
    String _temp0 = intl.Intl.selectLogic(tool, {
      'pencil': 'Pencil',
      'crayon': 'Crayon',
      'marker': 'Marker',
      'watercolor': 'Watercolor',
      'eraser': 'Eraser',
      'other': 'tool',
    });
    return '$_temp0';
  }

  @override
  String brushSizeName(String size) {
    String _temp0 = intl.Intl.selectLogic(size, {
      'small': 'Small',
      'medium': 'Medium',
      'large': 'Large',
      'other': 'size',
    });
    return '$_temp0';
  }

  @override
  String stickerName(String kind) {
    String _temp0 = intl.Intl.selectLogic(kind, {
      'star': 'Star',
      'heart': 'Heart',
      'flower': 'Flower',
      'smiley': 'Smiley',
      'rainbow': 'Rainbow',
      'other': 'kind',
    });
    return '$_temp0';
  }
}
