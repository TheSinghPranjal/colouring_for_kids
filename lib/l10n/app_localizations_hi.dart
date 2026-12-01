// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Hindi (`hi`).
class AppLocalizationsHi extends AppLocalizations {
  AppLocalizationsHi([String locale = 'hi']) : super(locale);

  @override
  String get appTitle => 'कलर स्प्राउट';

  @override
  String get back => 'वापस';

  @override
  String get cancel => 'रद्द करें';

  @override
  String get yes => 'हाँ';

  @override
  String get no => 'नहीं';

  @override
  String get play => 'खेलें';

  @override
  String get keepColoring => 'रंग भरते रहें';

  @override
  String keepColoringPicture(String title) {
    return '$title में रंग भरते रहें';
  }

  @override
  String get myArtwork => 'मेरी चित्रकारी';

  @override
  String get grownUps => 'बड़ों के लिए';

  @override
  String get grownUpsSettings => 'बड़ों के लिए सेटिंग्स';

  @override
  String get splashSemantics => 'कलर स्प्राउट शुरू हो रहा है। छोड़ने के लिए टैप करें।';

  @override
  String get pickAPicture => 'चित्र चुनें';

  @override
  String get continueColoring => 'रंग भरना जारी रखें';

  @override
  String continuePicture(String title) {
    return '$title जारी रखें';
  }

  @override
  String pictureCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(count, locale: localeName, other: '$count चित्र', one: '1 चित्र');
    return '$_temp0';
  }

  @override
  String categoryCardSemantics(String title, String pictures) {
    return '$title, $pictures';
  }

  @override
  String pictureStarted(String title) {
    return '$title, शुरू किया हुआ';
  }

  @override
  String get sayPickColor => 'एक रंग चुनो, फिर उसे चित्र पर लगाओ!';

  @override
  String get startAgainQuestion => 'यह चित्र फिर से शुरू करें?';

  @override
  String get startAgain => 'फिर से शुरू';

  @override
  String get keepIt => 'रहने दो';

  @override
  String get savedSay => 'तुम्हारा चित्र सेव हो गया!';

  @override
  String get tryAgain => 'फिर कोशिश करें';

  @override
  String get pictureCouldNotOpen => 'माफ़ करना, यह चित्र नहीं खुल सका।';

  @override
  String get undo => 'पहले जैसा';

  @override
  String get redo => 'फिर से करें';

  @override
  String get startPictureAgain => 'चित्र फिर से शुरू करें';

  @override
  String get soundOn => 'आवाज़ चालू';

  @override
  String get soundOff => 'आवाज़ बंद';

  @override
  String get save => 'सेव करें';

  @override
  String get dragColorHint => 'किसी हिस्से या पीछे वाले भाग पर रंग खींचो!';

  @override
  String get savingPicture => 'तुम्हारा चित्र सेव हो रहा है…';

  @override
  String coloringPictureSemantics(String title) {
    return 'रंग भरने वाला चित्र: $title';
  }

  @override
  String get modeFill => 'भरें';

  @override
  String get modeDraw => 'बनाएँ';

  @override
  String get modeStickers => 'स्टिकर';

  @override
  String modeSemantics(String mode) {
    return '$mode मोड';
  }

  @override
  String get clear => 'साफ़';

  @override
  String get clearDrawing => 'ड्रॉइंग साफ़ करें';

  @override
  String brushSemantics(String size) {
    return '$size ब्रश';
  }

  @override
  String stickerSemantics(String name) {
    return '$name स्टिकर';
  }

  @override
  String get moreColors => 'और रंग';

  @override
  String get sharingNotAvailable => 'इस डिवाइस पर शेयर करना उपलब्ध नहीं है।';

  @override
  String get picture => 'चित्र';

  @override
  String yourPictureSemantics(String title) {
    return 'तुम्हारा $title चित्र';
  }

  @override
  String get colorAnotherPicture => 'दूसरा चित्र रंगें';

  @override
  String get backToGallery => 'गैलरी पर वापस';

  @override
  String get savePicture => 'चित्र सेव करें';

  @override
  String get share => 'शेयर करें';

  @override
  String get savedToPhotos => 'तुम्हारी फ़ोटो में सेव हो गया!';

  @override
  String get savedInMyArtwork => 'मेरी चित्रकारी में सेव हो गया!';

  @override
  String get keptSafeInMyArtwork => 'मेरी चित्रकारी में सुरक्षित है';

  @override
  String get saveFailed => 'ओह! यह सेव नहीं हुआ।';

  @override
  String get savedInAppDetail => 'तुम इसे यहाँ से कभी भी शेयर कर सकते हो।';

  @override
  String get permissionDeniedDetail =>
      'फ़ोटो की अनुमति बंद है, इसलिए चित्र गैलरी में नहीं जुड़ा। कोई बड़ा सेटिंग्स में अनुमति दे सकता है, या शेयर का उपयोग करें।';

  @override
  String get saveFailedDetail => 'तुम्हारा चित्र अभी भी यहीं है। कृपया फिर कोशिश करें।';

  @override
  String get yourPicturesLiveHere => 'तुम्हारे चित्र यहाँ रहेंगे!';

  @override
  String get startColoring => 'रंग भरना शुरू करें';

  @override
  String get throwAwayQuestion => 'यह चित्र हटा दें?';

  @override
  String get throwAway => 'हटा दें';

  @override
  String lookAtPicture(String title) {
    return '$title देखें';
  }

  @override
  String get continueColoringTooltip => 'रंग भरना जारी रखें';

  @override
  String get preview => 'देखें';

  @override
  String get delete => 'हटाएँ';

  @override
  String get forGrownUps => 'बड़ों के लिए';

  @override
  String parentGateQuestion(int a, int b) {
    return 'आगे बढ़ने के लिए, $a + $b का उत्तर टैप करें।';
  }

  @override
  String get dragColorOntoPicture => 'चित्र पर कोई रंग खींचो';

  @override
  String get settingsTitle => 'बड़ों के लिए';

  @override
  String get sectionLanguage => 'भाषा';

  @override
  String get languageNote => 'ऐप के सभी शब्द और बोले जाने वाले संकेत बदल देता है।';

  @override
  String get sectionAppearance => 'रूप';

  @override
  String get themeSystem => 'अपने-आप';

  @override
  String get themeLight => 'लाइट';

  @override
  String get themeDark => 'डार्क';

  @override
  String get themeSystemNote => 'इस डिवाइस की लाइट या डार्क सेटिंग के अनुसार चलता है।';

  @override
  String get themeLightNote => 'चमकीला और धूप जैसा, दिन के लिए सबसे अच्छा।';

  @override
  String get themeDarkNote => 'हल्के रंग जो रात में आँखों के लिए आरामदायक हैं।';

  @override
  String get sectionSoundAndFeel => 'आवाज़ और अनुभव';

  @override
  String get music => 'संगीत';

  @override
  String get musicNote => 'एक शांत पृष्ठभूमि धुन';

  @override
  String get soundEffects => 'ध्वनि प्रभाव';

  @override
  String get soundEffectsNote => 'हल्की क्लिक और घंटियाँ';

  @override
  String get spokenPrompts => 'बोले जाने वाले संकेत';

  @override
  String get spokenPromptsNote => 'रंगों के नाम और छोटे सुझाव बोलता है';

  @override
  String get vibration => 'कंपन';

  @override
  String get vibrationNote => 'टैप पर हल्का कंपन';

  @override
  String get reduceMotion => 'कम एनिमेशन';

  @override
  String get reduceMotionNote => 'कम एनिमेशन और चमक';

  @override
  String get sectionHelp => 'आपके बच्चे के लिए मदद';

  @override
  String get howToPlay => 'कैसे खेलें';

  @override
  String get howToPlayNote => 'अपने बच्चे के साथ देखने के लिए एक छोटी चित्र गाइड';

  @override
  String get demonstration => 'प्रदर्शन';

  @override
  String get demonstrationNote => 'पहली बार में रंग खींचना दिखाता है';

  @override
  String get showDemoAgain => 'प्रदर्शन फिर से दिखाएँ';

  @override
  String get demoWillPlay => 'अगली बार चित्र खुलने पर यह चलेगा।';

  @override
  String get automaticHints => 'अपने-आप संकेत';

  @override
  String get automaticHintsNote => 'रुकने पर रंगने के लिए एक हिस्सा हल्के से दिखाता है';

  @override
  String get sectionAgeMode => 'आयु मोड';

  @override
  String get ageLittleArtist => 'नन्हा कलाकार';

  @override
  String get ageLittleArtistAges => 'आयु 2–3';

  @override
  String get ageCreativeExplorer => 'रचनात्मक खोजी';

  @override
  String get ageCreativeExplorerAges => 'आयु 4–5';

  @override
  String get ageLittleNote => 'बड़े रंग बटन, तीन आसान ड्रॉइंग टूल, कोई स्टिकर नहीं।';

  @override
  String get ageExplorerNote => 'सभी चार ड्रॉइंग टूल, ब्रश के आकार, अतिरिक्त रंग और स्टिकर।';

  @override
  String get sectionCreativeTools => 'रचनात्मक टूल';

  @override
  String get drawingTools => 'ड्रॉइंग टूल';

  @override
  String get drawingToolsNote => 'पेंसिल, क्रेयॉन, मार्कर, वॉटरकलर और रबड़';

  @override
  String get stickers => 'स्टिकर';

  @override
  String get stickersNote => 'वैकल्पिक स्टिकर ट्रे (रचनात्मक खोजी)';

  @override
  String get defaultBrushSize => 'शुरुआती ब्रश आकार';

  @override
  String get sectionStorage => 'चित्रों का संग्रह';

  @override
  String picturesSavedOnDevice(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: 'इस डिवाइस पर $count चित्र सेव हैं',
      one: 'इस डिवाइस पर 1 चित्र सेव है',
      zero: 'इस डिवाइस पर कोई चित्र सेव नहीं है',
    );
    return '$_temp0';
  }

  @override
  String get storageNote =>
      'बदले जा सकने वाले चित्र ऐप के अंदर निजी रूप से रखे जाते हैं। अनुमति होने पर सेव किए गए PNG फ़ोटो गैलरी में जाते हैं, और शेयर करने के लिए एक कॉपी ऐप में रहती है।';

  @override
  String get deleteAllArtwork => 'सारे चित्र हटाएँ';

  @override
  String get deleteAllNote => 'फ़ोटो गैलरी में पहले से सेव चित्रों पर कोई असर नहीं होगा।';

  @override
  String get deleteAllQuestion => 'सारे चित्र हटाएँ?';

  @override
  String get deleteAllWarning =>
      'इससे इस डिवाइस से सभी बदले जा सकने वाले चित्र हट जाएँगे। इसे वापस नहीं किया जा सकता।';

  @override
  String get deleteAll => 'सब हटाएँ';

  @override
  String get sectionPrivacy => 'गोपनीयता';

  @override
  String get privacyNote =>
      'कलर स्प्राउट पूरी तरह ऑफ़लाइन काम करता है। इसमें कोई खाता, विज्ञापन, इन-ऐप खरीदारी, एनालिटिक्स या ट्रैकिंग नहीं है, और यह कभी नाम, फ़ोटो, संपर्क या माइक्रोफ़ोन नहीं माँगता। फ़ोटो की अनुमति केवल \"चित्र सेव करें\" टैप करने पर गैलरी में चित्र जोड़ने के लिए माँगी जाती है, और मना करने पर भी सब कुछ चलता रहता है।';

  @override
  String get howToPlayTitle => 'कैसे खेलें';

  @override
  String get howStep1Title => 'एक चित्र चुनो';

  @override
  String get howStep1Body => '\"खेलें\" दबाओ, अपनी पसंद का समूह चुनो, फिर खोलने के लिए एक चित्र पर टैप करो।';

  @override
  String get howStep2Title => 'एक रंग चुनो';

  @override
  String get howStep2Body =>
      'स्क्रीन के नीचे किसी भी रंग पर टैप करो। सही का निशान दिखाता है कि तुमने कौन-सा चुना।';

  @override
  String get howStep3Title => 'रंग भरो';

  @override
  String get howStep3Body => 'चित्र के किसी हिस्से पर टैप करो, या रंग को उस पर खींचो, उसमें रंग भरने के लिए।';

  @override
  String get howStep4Title => 'बनाओ और स्टिकर लगाओ';

  @override
  String get howStep4Body =>
      'क्रेयॉन, पेंसिल और बाकी चीज़ों के लिए \"बनाएँ\" पर जाओ। स्टिकर से तारे, दिल और इंद्रधनुष लगाओ।';

  @override
  String get howStep5Title => 'गलती हुई? कोई बात नहीं!';

  @override
  String get howStep5Body =>
      'पिछला बदलाव हटाने के लिए \"पहले जैसा\" दबाओ, या नए पन्ने के लिए \"फिर से शुरू\" दबाओ।';

  @override
  String get howStep6Title => 'सेव करो और शेयर करो';

  @override
  String get howStep6Body =>
      'अपना चित्र \"मेरी चित्रकारी\" में रखने के लिए \"सेव करें\" दबाओ। कोई बड़ा इसे परिवार के साथ शेयर कर सकता है।';

  @override
  String get next => 'आगे';

  @override
  String get previous => 'पीछे';

  @override
  String get letsPlay => 'चलो खेलें!';

  @override
  String stepOf(int current, int total) {
    return 'चरण $current / $total';
  }

  @override
  String pictureName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flower': 'फूल',
      'flower_pot': 'गमला',
      'tree': 'पेड़',
      'mushroom': 'मशरूम',
      'leaf': 'पत्ता',
      'tulip': 'ट्यूलिप',
      'sunflower': 'सूरजमुखी',
      'cactus': 'कैक्टस',
      'rose': 'गुलाब',
      'daisy': 'डेज़ी',
      'cat': 'बिल्ली',
      'dog': 'कुत्ता',
      'cow': 'गाय',
      'pig': 'सूअर',
      'chicken': 'मुर्गी',
      'horse': 'घोड़ा',
      'sheep': 'भेड़',
      'rabbit': 'खरगोश',
      'goat': 'बकरी',
      'mouse': 'चूहा',
      'elephant': 'हाथी',
      'turtle': 'कछुआ',
      'lion': 'शेर',
      'monkey': 'बंदर',
      'giraffe': 'जिराफ़',
      'zebra': 'ज़ेबरा',
      'panda': 'पांडा',
      'fox': 'लोमड़ी',
      'hippo': 'दरियाई घोड़ा',
      'koala': 'कोआला',
      'bird': 'चिड़िया',
      'duck': 'बत्तख',
      'owl': 'उल्लू',
      'butterfly': 'तितली',
      'bee': 'मधुमक्खी',
      'ladybug': 'लेडीबग',
      'snail': 'घोंघा',
      'parrot': 'तोता',
      'penguin': 'पेंगुइन',
      'dragonfly': 'ड्रैगनफ़्लाई',
      'fish': 'मछली',
      'octopus': 'ऑक्टोपस',
      'whale': 'व्हेल',
      'crab': 'केकड़ा',
      'seahorse': 'समुद्री घोड़ा',
      'starfish': 'तारा मछली',
      'dolphin': 'डॉल्फ़िन',
      'jellyfish': 'जेलीफ़िश',
      'shark': 'शार्क',
      'clam': 'सीप',
      'car': 'कार',
      'bus': 'बस',
      'train': 'रेलगाड़ी',
      'airplane': 'हवाई जहाज़',
      'boat': 'नाव',
      'bicycle': 'साइकिल',
      'truck': 'ट्रक',
      'helicopter': 'हेलीकॉप्टर',
      'motorcycle': 'मोटरसाइकिल',
      'submarine': 'पनडुब्बी',
      'house': 'घर',
      'school': 'स्कूल',
      'castle': 'महल',
      'shop': 'दुकान',
      'windmill': 'पवनचक्की',
      'barn': 'खलिहान',
      'lighthouse': 'प्रकाशस्तंभ',
      'igloo': 'इग्लू',
      'tent': 'तंबू',
      'bridge': 'पुल',
      'apple': 'सेब',
      'banana': 'केला',
      'strawberry': 'स्ट्रॉबेरी',
      'carrot': 'गाजर',
      'corn': 'मक्का',
      'grapes': 'अंगूर',
      'watermelon': 'तरबूज़',
      'pear': 'नाशपाती',
      'tomato': 'टमाटर',
      'broccoli': 'ब्रोकली',
      'sun': 'सूरज',
      'cloud': 'बादल',
      'rainbow': 'इंद्रधनुष',
      'moon': 'चाँद',
      'snowman': 'हिममानव',
      'star_sky': 'तारा',
      'lightning': 'बिजली',
      'umbrella': 'छाता',
      'hot_air_balloon': 'गुब्बारा',
      'raincloud': 'बारिश का बादल',
      'teddy_bear': 'टेडी बियर',
      'ball': 'गेंद',
      'kite': 'पतंग',
      'toy_robot': 'खिलौना रोबोट',
      'toy_rocket': 'खिलौना रॉकेट',
      'drum': 'ढोल',
      'blocks': 'ब्लॉक',
      'doll': 'गुड़िया',
      'yo_yo': 'यो-यो',
      'puzzle': 'पहेली',
      'dandelion': 'सिंहपर्णी',
      'lotus': 'कमल',
      'poppy': 'पोस्ता फूल',
      'bluebell': 'नीली घंटी फूल',
      'cherry_blossom': 'चेरी ब्लॉसम',
      'bouquet': 'गुलदस्ता',
      'watering_can': 'पानी का झारा',
      'wheelbarrow': 'ठेला',
      'birdhouse': 'चिड़िया का घर',
      'garden_gnome': 'बगीचे का बौना',
      'pine_tree': 'चीड़ का पेड़',
      'palm_tree': 'ताड़ का पेड़',
      'acorn': 'बलूत',
      'clover': 'तिपतिया',
      'seedling': 'पौधा',
      'shovel': 'फावड़ा',
      'garden_bench': 'बगीचे की बेंच',
      'beehive': 'मधुमक्खी का छत्ता',
      'lily_pad': 'कमल का पत्ता',
      'lavender': 'लैवेंडर',
      'hamster': 'हैम्स्टर',
      'guinea_pig': 'गिनी पिग',
      'fish_bowl': 'मछली घर',
      'donkey': 'गधा',
      'llama': 'लामा',
      'rooster': 'मुर्गा',
      'chick': 'चूज़ा',
      'turkey': 'टर्की',
      'goose': 'हंस',
      'lamb': 'मेमना',
      'piglet': 'सूअर का बच्चा',
      'puppy': 'पिल्ला',
      'kitten': 'बिल्ली का बच्चा',
      'pony': 'टट्टू',
      'calf': 'बछड़ा',
      'tractor': 'ट्रैक्टर',
      'scarecrow': 'बिजूका',
      'dog_house': 'कुत्ते का घर',
      'hay_bale': 'भूसे का गट्ठर',
      'hen_house': 'मुर्गी घर',
      'tiger': 'बाघ',
      'bear': 'भालू',
      'rhino': 'गैंडा',
      'kangaroo': 'कंगारू',
      'crocodile': 'मगरमच्छ',
      'camel': 'ऊँट',
      'deer': 'हिरण',
      'wolf': 'भेड़िया',
      'raccoon': 'रैकून',
      'squirrel': 'गिलहरी',
      'hedgehog': 'साही',
      'sloth': 'स्लॉथ',
      'gorilla': 'गोरिल्ला',
      'cheetah': 'चीता',
      'polar_bear': 'ध्रुवीय भालू',
      'frog': 'मेंढक',
      'snake': 'साँप',
      'moose': 'मूस',
      'beaver': 'ऊदबिलाव',
      'skunk': 'स्कंक',
      'flamingo': 'राजहंस',
      'peacock': 'मोर',
      'swan': 'हंस',
      'eagle': 'चील',
      'toucan': 'टूकन',
      'hummingbird': 'गुंजन पक्षी',
      'woodpecker': 'कठफोड़वा',
      'pigeon': 'कबूतर',
      'ostrich': 'शुतुरमुर्ग',
      'stork': 'सारस',
      'puffin': 'पफ़िन',
      'crow': 'कौआ',
      'ant': 'चींटी',
      'caterpillar': 'इल्ली',
      'grasshopper': 'टिड्डा',
      'spider': 'मकड़ी',
      'firefly': 'जुगनू',
      'beetle': 'भृंग',
      'moth': 'पतंगा',
      'worm': 'केंचुआ',
      'sea_turtle': 'समुद्री कछुआ',
      'squid': 'स्क्विड',
      'lobster': 'लॉबस्टर',
      'shrimp': 'झींगा',
      'stingray': 'स्टिंगरे',
      'pufferfish': 'पफ़र मछली',
      'clownfish': 'क्लाउन मछली',
      'angelfish': 'एंजेल मछली',
      'swordfish': 'तलवार मछली',
      'seal': 'सील',
      'walrus': 'वालरस',
      'narwhal': 'नरव्हेल',
      'eel': 'ईल',
      'coral': 'मूँगा',
      'sea_urchin': 'समुद्री अर्चिन',
      'conch': 'सीपी',
      'anchor': 'लंगर',
      'treasure_chest': 'खज़ाने का संदूक',
      'sea_otter': 'समुद्री ऊदबिलाव',
      'seaweed': 'समुद्री घास',
      'fire_truck': 'दमकल गाड़ी',
      'police_car': 'पुलिस कार',
      'ambulance': 'एम्बुलेंस',
      'taxi': 'टैक्सी',
      'digger': 'खुदाई मशीन',
      'cement_mixer': 'सीमेंट मिक्सर',
      'race_car': 'रेस कार',
      'van': 'वैन',
      'jeep': 'जीप',
      'garbage_truck': 'कचरा गाड़ी',
      'ice_cream_truck': 'आइसक्रीम गाड़ी',
      'tow_truck': 'टो ट्रक',
      'sailboat': 'पाल वाली नाव',
      'ship': 'जहाज़',
      'canoe': 'डोंगी',
      'scooter': 'स्कूटर',
      'skateboard': 'स्केटबोर्ड',
      'tram': 'ट्राम',
      'cable_car': 'केबल कार',
      'blimp': 'हवाई पोत',
      'hospital': 'अस्पताल',
      'fire_station': 'दमकल केंद्र',
      'skyscraper': 'गगनचुंबी इमारत',
      'apartment': 'अपार्टमेंट',
      'cottage': 'झोपड़ी वाला घर',
      'treehouse': 'पेड़ पर घर',
      'pyramid': 'पिरामिड',
      'library': 'पुस्तकालय',
      'bakery': 'बेकरी',
      'cafe': 'कैफ़े',
      'wishing_well': 'इच्छा कुआँ',
      'fountain': 'फव्वारा',
      'gazebo': 'मंडप',
      'log_cabin': 'लकड़ी का घर',
      'clock_tower': 'घंटाघर',
      'hut': 'झोपड़ी',
      'playground_slide': 'फिसलपट्टी',
      'swing_set': 'झूला',
      'carousel': 'हिंडोला',
      'ferris_wheel': 'बड़ा झूला',
      'orange': 'संतरा',
      'lemon': 'नींबू',
      'cherry': 'चेरी',
      'pineapple': 'अनानास',
      'peach': 'आड़ू',
      'plum': 'आलूबुखारा',
      'kiwi': 'कीवी',
      'mango': 'आम',
      'coconut': 'नारियल',
      'avocado': 'एवोकाडो',
      'blueberries': 'ब्लूबेरी',
      'pumpkin': 'कद्दू',
      'eggplant': 'बैंगन',
      'potato': 'आलू',
      'onion': 'प्याज़',
      'peas': 'मटर',
      'bell_pepper': 'शिमला मिर्च',
      'cucumber': 'खीरा',
      'radish': 'मूली',
      'lettuce': 'सलाद पत्ता',
      'snowflake': 'हिमकण',
      'tornado': 'बवंडर',
      'windsock': 'हवा की थैली',
      'planet': 'ग्रह',
      'comet': 'धूमकेतु',
      'earth': 'पृथ्वी',
      'raindrop': 'बारिश की बूँद',
      'rain_boots': 'बारिश के जूते',
      'raincoat': 'रेनकोट',
      'thermometer': 'थर्मामीटर',
      'mountain': 'पहाड़',
      'volcano': 'ज्वालामुखी',
      'sunset': 'सूर्यास्त',
      'parachute': 'पैराशूट',
      'weather_vane': 'हवा सूचक',
      'sun_cloud': 'सूरज और बादल',
      'snow_cloud': 'बर्फ़ का बादल',
      'sunglasses': 'धूप का चश्मा',
      'mittens': 'दस्ताने',
      'satellite': 'उपग्रह',
      'spinning_top': 'लट्टू',
      'rubber_duck': 'रबर की बत्तख',
      'toy_train': 'खिलौना रेलगाड़ी',
      'rocking_horse': 'झूलने वाला घोड़ा',
      'xylophone': 'ज़ाइलोफ़ोन',
      'balloons': 'गुब्बारे',
      'jack_in_the_box': 'उछलता डिब्बा',
      'sandcastle': 'रेत का महल',
      'magic_wand': 'जादू की छड़ी',
      'unicorn': 'यूनिकॉर्न',
      'dragon': 'ड्रैगन',
      'dinosaur': 'डायनासोर',
      'wizard_hat': 'जादूगर की टोपी',
      'crown': 'मुकुट',
      'pirate_ship': 'समुद्री डाकू जहाज़',
      'ufo': 'उड़न तश्तरी',
      'alien': 'एलियन',
      'astronaut': 'अंतरिक्ष यात्री',
      'toy_piano': 'खिलौना पियानो',
      'paper_plane': 'कागज़ का हवाई जहाज़',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String categoryName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'flowers_garden': 'फूल और बगीचा',
      'pets_farm': 'पालतू और खेत',
      'wild_animals': 'जंगली जानवर',
      'birds_insects': 'पक्षी और कीड़े',
      'underwater_world': 'पानी के नीचे की दुनिया',
      'vehicles': 'गाड़ियाँ',
      'buildings_places': 'इमारतें और जगहें',
      'fruits_vegetables': 'फल और सब्ज़ियाँ',
      'sky_weather': 'आसमान और मौसम',
      'toys_imagination': 'खिलौने और कल्पना',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String colorName(String id) {
    String _temp0 = intl.Intl.selectLogic(id, {
      'red': 'लाल',
      'orange': 'नारंगी',
      'yellow': 'पीला',
      'green': 'हरा',
      'light_green': 'हल्का हरा',
      'blue': 'नीला',
      'sky_blue': 'आसमानी',
      'purple': 'बैंगनी',
      'pink': 'गुलाबी',
      'brown': 'भूरा',
      'black': 'काला',
      'white': 'सफ़ेद',
      'grey': 'स्लेटी',
      'peach': 'आड़ू रंग',
      'teal': 'हरा-नीला',
      'dark_blue': 'गहरा नीला',
      'lavender': 'लैवेंडर',
      'mint': 'पुदीना हरा',
      'lemon': 'नींबू पीला',
      'coral': 'मूँगिया',
      'magenta': 'मैजेंटा',
      'gold': 'सुनहरा',
      'olive': 'जैतूनी',
      'maroon': 'मैरून',
      'cream': 'क्रीम',
      'baby_blue': 'हल्का नीला',
      'rose': 'गुलाबी लाल',
      'sand': 'रेतीला',
      'forest': 'गहरा हरा',
      'indigo': 'नील',
      'lilac': 'हल्का बैंगनी',
      'charcoal': 'कोयला रंग',
      'other': 'id',
    });
    return '$_temp0';
  }

  @override
  String toolName(String tool) {
    String _temp0 = intl.Intl.selectLogic(tool, {
      'pencil': 'पेंसिल',
      'crayon': 'क्रेयॉन',
      'marker': 'मार्कर',
      'watercolor': 'वॉटरकलर',
      'eraser': 'रबड़',
      'other': 'tool',
    });
    return '$_temp0';
  }

  @override
  String brushSizeName(String size) {
    String _temp0 = intl.Intl.selectLogic(size, {
      'small': 'छोटा',
      'medium': 'मध्यम',
      'large': 'बड़ा',
      'other': 'size',
    });
    return '$_temp0';
  }

  @override
  String stickerName(String kind) {
    String _temp0 = intl.Intl.selectLogic(kind, {
      'star': 'तारा',
      'heart': 'दिल',
      'flower': 'फूल',
      'smiley': 'स्माइली',
      'rainbow': 'इंद्रधनुष',
      'other': 'kind',
    });
    return '$_temp0';
  }
}
