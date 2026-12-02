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
      'cupcake': 'कपकेक',
      'ice_cream_cone': 'आइसक्रीम कोन',
      'pizza': 'पिज़्ज़ा',
      'donut': 'डोनट',
      'cookie': 'कुकी',
      'lollipop': 'लॉलीपॉप',
      'sandwich': 'सैंडविच',
      'burger': 'बर्गर',
      'hot_dog': 'हॉट डॉग',
      'taco': 'टैको',
      'pancakes': 'पैनकेक',
      'waffle': 'वैफ़ल',
      'popcorn': 'पॉपकॉर्न',
      'candy': 'टॉफ़ी',
      'muffin': 'मफ़िन',
      'pretzel': 'प्रेट्ज़ेल',
      'croissant': 'क्रोसां',
      'cheese': 'चीज़',
      'fried_egg': 'तला हुआ अंडा',
      'juice_box': 'जूस का डिब्बा',
      'milkshake': 'मिल्कशेक',
      'cereal_bowl': 'सीरियल का कटोरा',
      'soup_bowl': 'सूप',
      'noodles': 'नूडल्स',
      'honey_pot': 'शहद का मटका',
      'toast': 'टोस्ट',
      'gingerbread_man': 'जिंजरब्रेड दोस्त',
      'jelly': 'जेली',
      'popsicle': 'आइस कैंडी',
      'pie': 'पाई',
      't_rex': 'टी. रेक्स',
      'triceratops': 'ट्राइसेराटॉप्स',
      'stegosaurus': 'स्टेगोसॉरस',
      'brachiosaurus': 'ब्रैकियोसॉरस',
      'pterodactyl': 'टेरोडैक्टिल',
      'ankylosaurus': 'एंकिलोसॉरस',
      'parasaurolophus': 'पैरासॉरोलोफ़स',
      'velociraptor': 'रैप्टर',
      'diplodocus': 'डिप्लोडोकस',
      'spinosaurus': 'स्पाइनोसॉरस',
      'plesiosaur': 'प्लीसियोसॉर',
      'pachycephalosaurus': 'पैकीसेफ़ालोसॉरस',
      'iguanodon': 'इगुआनोडॉन',
      'dimetrodon': 'डाइमेट्रोडॉन',
      'mosasaur': 'मोसासॉर',
      'archaeopteryx': 'आर्कियोप्टेरिक्स',
      'dino_egg': 'डायनासोर का अंडा',
      'hatching_dino': 'अंडे से निकलता डायनासोर',
      'baby_dino': 'बेबी डायनासोर',
      'dino_footprint': 'डायनासोर के पैरों के निशान',
      'fossil': 'जीवाश्म',
      'dino_bone': 'डायनासोर की हड्डी',
      'ammonite': 'अमोनाइट',
      'trilobite': 'ट्राइलोबाइट',
      'dino_nest': 'डायनासोर का घोंसला',
      'mammoth': 'मैमथ',
      'sabre_tooth_cat': 'कृपाण-दंत बिल्ली',
      'dodo': 'डोडो',
      'cave': 'गुफा',
      'cycad': 'साइकस पौधा',
      'guitar': 'गिटार',
      'violin': 'वायलिन',
      'trumpet': 'तुरही',
      'flute': 'बाँसुरी',
      'saxophone': 'सैक्सोफ़ोन',
      'tambourine': 'डफली',
      'maracas': 'मराकस',
      'harp': 'वीणा',
      'accordion': 'अकॉर्डियन',
      'banjo': 'बैंजो',
      'ukulele': 'यूकुलेले',
      'cello': 'चेलो',
      'trombone': 'ट्रॉम्बोन',
      'tuba': 'ट्यूबा',
      'harmonica': 'माउथ ऑर्गन',
      'triangle': 'ट्रायंगल बाजा',
      'cymbals': 'झांझ',
      'bongos': 'बोंगो ड्रम',
      'hand_bell': 'हाथ की घंटी',
      'music_notes': 'संगीत के सुर',
      'microphone': 'माइक्रोफ़ोन',
      'headphones': 'हेडफ़ोन',
      'radio': 'रेडियो',
      'record_player': 'रिकॉर्ड प्लेयर',
      'keyboard': 'कीबोर्ड',
      'recorder': 'रिकॉर्डर बाँसुरी',
      'french_horn': 'फ़्रेंच हॉर्न',
      'castanets': 'कैस्टनेट्स',
      'metronome': 'मेट्रोनोम',
      'music_stand': 'म्यूज़िक स्टैंड',
      'soccer_ball': 'फ़ुटबॉल',
      'basketball': 'बास्केटबॉल',
      'rugby_ball': 'रग्बी बॉल',
      'tennis_racket': 'टेनिस रैकेट',
      'baseball_glove': 'बेसबॉल दस्ताना',
      'baseball_bat': 'बेसबॉल बल्ला',
      'trophy': 'ट्रॉफ़ी',
      'medal': 'पदक',
      'roller_skates': 'रोलर स्केट',
      'bowling': 'बॉलिंग',
      'golf': 'गोल्फ़',
      'hockey_stick': 'हॉकी स्टिक',
      'shuttlecock': 'शटलकॉक',
      'ping_pong': 'टेबल टेनिस',
      'volleyball': 'वॉलीबॉल',
      'frisbee': 'फ़्लाइंग डिस्क',
      'jump_rope': 'रस्सी कूद',
      'hula_hoop': 'हुला हूप',
      'dice': 'पासे',
      'chess_piece': 'शतरंज के मोहरे',
      'domino': 'डोमिनो',
      'whistle': 'सीटी',
      'stopwatch': 'स्टॉपवॉच',
      'sneaker': 'जूता',
      'cricket_bat': 'क्रिकेट बल्ला',
      'bike_helmet': 'साइकिल हेलमेट',
      'water_bottle': 'पानी की बोतल',
      'soccer_goal': 'फ़ुटबॉल गोल',
      'podium': 'विजेता मंच',
      'basketball_hoop': 'बास्केटबॉल हूप',
      't_shirt': 'टी-शर्ट',
      'dress': 'फ़्रॉक',
      'skirt': 'स्कर्ट',
      'shorts': 'निकर',
      'trousers': 'पतलून',
      'jacket': 'जैकेट',
      'sweater': 'स्वेटर',
      'hoodie': 'हुडी',
      'socks': 'मोज़े',
      'boots': 'बूट',
      'sandals': 'सैंडल',
      'ballet_shoes': 'बैले जूते',
      'cap': 'टोपी',
      'sun_hat': 'धूप की टोपी',
      'scarf': 'मफ़लर',
      'bow_tie': 'बो टाई',
      'necktie': 'टाई',
      'gloves': 'दस्ताने',
      'handbag': 'हैंडबैग',
      'hair_bow': 'बालों का रिबन',
      'tiara': 'मुकुट',
      'superhero_cape': 'सुपरहीरो का लबादा',
      'swimsuit': 'स्विमसूट',
      'apron': 'एप्रन',
      'overalls': 'डंगरी',
      'cowboy_hat': 'काउबॉय टोपी',
      'bib': 'बिब',
      'flip_flops': 'चप्पल',
      'earmuffs': 'कान ढकने वाले',
      'tutu': 'टूटू',
      'chair': 'कुर्सी',
      'table': 'मेज़',
      'bed': 'पलंग',
      'lamp': 'लैंप',
      'sofa': 'सोफ़ा',
      'wall_clock': 'घड़ी',
      'teapot': 'चायदानी',
      'mug': 'मग',
      'armchair': 'आरामकुर्सी',
      'bookshelf': 'किताबों की अलमारी',
      'television': 'टीवी',
      'window': 'खिड़की',
      'door': 'दरवाज़ा',
      'fridge': 'फ़्रिज',
      'oven': 'चूल्हा',
      'toaster': 'टोस्टर',
      'kettle': 'केतली',
      'blender': 'मिक्सर',
      'cooking_pot': 'पतीला',
      'fork_spoon': 'काँटा और चम्मच',
      'rocking_chair': 'झूलने वाली कुर्सी',
      'wardrobe': 'अलमारी',
      'washing_machine': 'वॉशिंग मशीन',
      'vacuum_cleaner': 'वैक्यूम क्लीनर',
      'telephone': 'टेलीफ़ोन',
      'picture_frame': 'तस्वीर का फ़्रेम',
      'house_plant': 'घर का पौधा',
      'stool': 'स्टूल',
      'laundry_basket': 'कपड़ों की टोकरी',
      'mailbox': 'डाक पेटी',
      'bathtub': 'बाथटब',
      'shower': 'शावर',
      'toothbrush': 'टूथब्रश',
      'toothpaste': 'टूथपेस्ट',
      'soap': 'साबुन',
      'sponge': 'स्पंज',
      'towel': 'तौलिया',
      'comb': 'कंघी',
      'hairbrush': 'हेयरब्रश',
      'bubbles': 'बुलबुले',
      'shampoo': 'शैम्पू',
      'mirror': 'आईना',
      'sink': 'वॉश बेसिन',
      'happy_tooth': 'खुश दाँत',
      'bunk_bed': 'बंक बेड',
      'crib': 'पालना',
      'pillow': 'तकिया',
      'storybook': 'कहानी की किताब',
      'night_light': 'रात की बत्ती',
      'alarm_clock': 'अलार्म घड़ी',
      'pajamas': 'पजामा',
      'slippers': 'खरगोश वाली चप्पलें',
      'sleep_mask': 'सोने का मास्क',
      'nightcap': 'सोने की टोपी',
      'hot_water_bottle': 'गरम पानी की थैली',
      'baby_mobile': 'बच्चों का झूमर',
      'bath_mat': 'बाथ मैट',
      'milk_glass': 'दूध और बिस्कुट',
      'sleepy_moon': 'सोता हुआ चाँद',
      'dream_cloud': 'सपनों का बादल',
      'pencil': 'पेंसिल',
      'crayons': 'क्रेयॉन',
      'backpack': 'स्कूल बैग',
      'book': 'किताब',
      'scissors': 'कैंची',
      'ruler': 'रूलर',
      'globe': 'ग्लोब',
      'eraser': 'रबड़',
      'sharpener': 'शार्पनर',
      'paint_palette': 'रंगों की पट्टी',
      'paintbrush': 'ब्रश',
      'glue_stick': 'गोंद की छड़ी',
      'notebook': 'कॉपी',
      'calculator': 'कैलकुलेटर',
      'school_bus': 'स्कूल बस',
      'lunchbox': 'टिफ़िन',
      'chalkboard': 'ब्लैकबोर्ड',
      'desk': 'डेस्क',
      'abacus': 'गिनतारा',
      'magnifying_glass': 'आवर्धक लेंस',
      'microscope': 'माइक्रोस्कोप',
      'school_bell': 'स्कूल की घंटी',
      'pencil_case': 'पेंसिल बॉक्स',
      'easel': 'ईज़ल',
      'paper_clip': 'पेपर क्लिप',
      'clipboard': 'क्लिपबोर्ड',
      'graduation_cap': 'दीक्षांत टोपी',
      'beaker': 'विज्ञान की कुप्पी',
      'marker': 'मार्कर',
      'stapler': 'स्टेपलर',
      'beach_ball': 'बीच बॉल',
      'bucket_spade': 'बाल्टी और फावड़ा',
      'beach_umbrella': 'समुद्र तट की छतरी',
      'sunscreen': 'सनस्क्रीन',
      'seashell': 'सीप',
      'surfboard': 'सर्फ़बोर्ड',
      'lifebuoy': 'जीवन रक्षक रिंग',
      'beach_chair': 'बीच कुर्सी',
      'snorkel_mask': 'स्नॉर्कल मास्क',
      'swim_ring': 'बत्तख वाला तैराकी छल्ला',
      'flippers': 'तैराकी के पंख',
      'beach_hut': 'समुद्र तट की झोपड़ी',
      'beach_towel': 'बीच तौलिया',
      'cool_box': 'कूल बॉक्स',
      'message_bottle': 'बोतल में संदेश',
      'lemonade': 'नींबू पानी',
      'ice_cream_cart': 'आइसक्रीम गाड़ी',
      'beach_bag': 'बीच बैग',
      'picnic_basket': 'पिकनिक टोकरी',
      'camera': 'कैमरा',
      'seagull': 'समुद्री चिड़िया',
      'island': 'द्वीप',
      'wave': 'बड़ी लहर',
      'swimming_pool': 'छोटा पूल',
      'flamingo_float': 'फ़्लेमिंगो फ़्लोट',
      'sprinkler': 'फुहारा',
      'electric_fan': 'पंखा',
      'pinwheel': 'फिरकी',
      'hermit_crab': 'हर्मिट केकड़ा',
      'paddle_boat': 'हंस नाव',
      'birthday_cake': 'जन्मदिन का केक',
      'gift': 'उपहार',
      'party_hat': 'पार्टी टोपी',
      'party_horn': 'पार्टी बाजा',
      'pinata': 'पिनाटा',
      'bunting': 'झंडियाँ',
      'invitation': 'निमंत्रण',
      'gift_bag': 'उपहार थैला',
      'balloon_dog': 'गुब्बारे का कुत्ता',
      'magic_hat': 'जादुई टोपी',
      'paper_lantern': 'कागज़ की लालटेन',
      'fireworks': 'आतिशबाज़ी',
      'party_mask': 'पार्टी मास्क',
      'disco_ball': 'डिस्को बॉल',
      'confetti': 'कॉन्फ़ेटी पॉपर',
      'cake_slice': 'केक का टुकड़ा',
      'party_cup': 'पार्टी कप',
      'ribbon_bow': 'रिबन का फूल',
      'music_box': 'संगीत बक्सा',
      'candy_jar': 'टॉफ़ी का डिब्बा',
      'cookie_jar': 'कुकी का डिब्बा',
      'tea_set': 'चाय का सेट',
      'cotton_candy': 'बुढ़िया के बाल',
      'circus_tent': 'सर्कस का तंबू',
      'greeting_card': 'शुभकामना कार्ड',
      'ticket': 'टिकट',
      'cake_pop': 'केक पॉप',
      'puppet_show': 'कठपुतली शो',
      'bouncy_castle': 'उछलने वाला महल',
      'cupcake_tower': 'कपकेक स्टैंड',
      'fairy': 'परी',
      'mermaid': 'जलपरी',
      'fairy_castle': 'परियों का महल',
      'glass_slipper': 'काँच की जूती',
      'pumpkin_carriage': 'कद्दू की बग्घी',
      'magic_mirror': 'जादुई आईना',
      'frog_prince': 'मेंढक राजकुमार',
      'genie_lamp': 'जादुई चिराग',
      'treasure_map': 'ख़ज़ाने का नक्शा',
      'flying_carpet': 'उड़ने वाला कालीन',
      'beanstalk': 'जादुई बेल',
      'gingerbread_house': 'जिंजरब्रेड घर',
      'golden_egg': 'सोने का अंडा',
      'spinning_wheel': 'चरखा',
      'magic_potion': 'जादुई दवा',
      'crystal_ball': 'जादुई गोला',
      'fairy_door': 'परियों का दरवाज़ा',
      'toadstool_house': 'कुकुरमुत्ता घर',
      'pegasus': 'उड़ने वाला घोड़ा',
      'knight_helmet': 'योद्धा का टोप',
      'shield': 'ढाल',
      'spell_book': 'जादू की किताब',
      'wishing_star': 'इच्छा वाला तारा',
      'enchanted_tree': 'जादुई पेड़',
      'fairy_wings': 'परी के पंख',
      'throne': 'सिंहासन',
      'magic_key': 'जादुई चाबी',
      'princess': 'राजकुमारी',
      'rapunzel_tower': 'ऊँची मीनार',
      'porridge_bowls': 'तीन कटोरे',
      'sled': 'स्लेज',
      'ice_skates': 'आइस स्केट',
      'skis': 'स्की',
      'snowboard': 'स्नोबोर्ड',
      'hot_cocoa': 'गरम कोको',
      'snow_globe': 'बर्फ़ का गोला',
      'snow_fort': 'बर्फ़ का किला',
      'snowballs': 'बर्फ़ के गोले',
      'icicles': 'बर्फ़ की कलियाँ',
      'snowy_tree': 'बर्फ़ीला पेड़',
      'snow_shovel': 'बर्फ़ का फावड़ा',
      'fireplace': 'अंगीठी',
      'arctic_fox': 'आर्कटिक लोमड़ी',
      'snowy_owl': 'बर्फ़ीला उल्लू',
      'reindeer': 'बारहसिंगा',
      'husky': 'हस्की पिल्ला',
      'sleigh': 'बर्फ़ गाड़ी',
      'candy_cane': 'कैंडी केन',
      'snow_boots': 'बर्फ़ के जूते',
      'bobble_hat': 'फुंदने वाली टोपी',
      'ski_lift': 'स्की लिफ़्ट',
      'snowplow': 'बर्फ़ हटाने वाली गाड़ी',
      'snowmobile': 'स्नोमोबाइल',
      'frosty_window': 'पाले वाली खिड़की',
      'winter_cabin': 'बर्फ़ीली झोपड़ी',
      'arctic_hare': 'बर्फ़ीला खरगोश',
      'snow_leopard': 'हिम तेंदुआ',
      'ice_castle': 'बर्फ़ का महल',
      'thermos': 'थर्मस',
      'wreath': 'सर्दियों की माला',
      'camp_tent': 'तंबू',
      'campfire': 'अलाव',
      'lantern': 'लालटेन',
      'compass': 'कंपास',
      'hiking_backpack': 'पिट्ठू बैग',
      'binoculars': 'दूरबीन',
      'trail_map': 'रास्ते का नक्शा',
      'flashlight': 'टॉर्च',
      'sleeping_bag': 'स्लीपिंग बैग',
      'smores': 'स्मोर्स',
      'kayak': 'कयाक',
      'fishing_rod': 'मछली पकड़ने की छड़',
      'canteen': 'पानी की कुप्पी',
      'camp_chair': 'कैंपिंग कुर्सी',
      'hiking_boot': 'पहाड़ी जूता',
      'log_pile': 'लकड़ियों का ढेर',
      'trail_sign': 'रास्ते का निशान',
      'camper_van': 'कैंपर वैन',
      'picnic_table': 'पिकनिक मेज़',
      'bird_nest': 'चिड़िया का घोंसला',
      'firefly_jar': 'जुगनुओं का जार',
      'hammock': 'झूला',
      'camp_kettle': 'कैंप की केतली',
      'rope_bridge': 'रस्सी का पुल',
      'waterfall': 'झरना',
      'telescope': 'दूरबीन यंत्र',
      'walking_stick': 'छड़ी',
      'tree_stump': 'पेड़ का ठूँठ',
      'life_jacket': 'लाइफ़ जैकेट',
      'raft': 'बेड़ा',
      'shape_circle': 'गोला',
      'shape_square': 'वर्ग',
      'shape_triangle': 'त्रिभुज',
      'shape_rectangle': 'आयत',
      'shape_oval': 'अंडाकार',
      'shape_diamond': 'हीरा आकार',
      'shape_heart': 'दिल',
      'shape_star': 'तारा',
      'shape_hexagon': 'षट्भुज',
      'shape_pentagon': 'पंचभुज',
      'shape_octagon': 'अष्टभुज',
      'shape_crescent': 'अर्धचंद्र',
      'shape_plus': 'धन चिह्न',
      'shape_arrow': 'तीर',
      'shape_semicircle': 'अर्धवृत्त',
      'shape_trapezoid': 'समलंब',
      'checkerboard': 'चौखाने',
      'polka_dots': 'बिंदियाँ',
      'zigzag': 'टेढ़ी-मेढ़ी रेखाएँ',
      'mandala_flower': 'फूल का पैटर्न',
      'mandala_star': 'तारे का पैटर्न',
      'bullseye': 'निशाना',
      'quilt': 'रज़ाई',
      'stained_glass': 'रंगीन काँच',
      'honeycomb': 'मधुमक्खी का छत्ता',
      'wave_pattern': 'लहरदार रेखाएँ',
      'kaleidoscope': 'बहुरूपदर्शक',
      'tangram_cat': 'आकारों वाली बिल्ली',
      'shape_robot': 'आकारों वाला रोबोट',
      'shape_house': 'आकारों वाला घर',
      'one_eyed_monster': 'एक आँख वाला राक्षस',
      'furry_monster': 'रोएँदार राक्षस',
      'horned_monster': 'सींग वाला राक्षस',
      'blob_monster': 'गोलमटोल राक्षस',
      'tall_monster': 'लंबा राक्षस',
      'tentacle_monster': 'लहराता राक्षस',
      'spotty_monster': 'चित्तीदार राक्षस',
      'three_eyed_monster': 'तीन आँखों वाला राक्षस',
      'winged_monster': 'उड़ने वाला राक्षस',
      'fluffy_monster': 'मुलायम राक्षस',
      'square_monster': 'चौकोर राक्षस',
      'ghost_friend': 'दोस्त भूत',
      'slime_monster': 'चिपचिपा राक्षस',
      'toothy_monster': 'दाँतों वाला राक्षस',
      'sock_monster': 'मोज़े की कठपुतली',
      'robot_classic': 'रोबोट',
      'robot_round': 'गोल रोबोट',
      'robot_tall': 'लंबा रोबोट',
      'robot_wheels': 'पहियों वाला रोबोट',
      'robot_dog': 'रोबोट कुत्ता',
      'robot_cat': 'रोबोट बिल्ली',
      'robot_arm': 'रोबोट हाथ',
      'robot_tracks': 'खुदाई वाला रोबोट',
      'robot_propeller': 'उड़ने वाला रोबोट',
      'robot_bug': 'रोबोट लेडीबर्ड',
      'robot_baby': 'बेबी रोबोट',
      'robot_chef': 'रसोइया रोबोट',
      'robot_rocket': 'रॉकेट रोबोट',
      'robot_music': 'संगीत रोबोट',
      'robot_fish': 'रोबोट मछली',
      'rocket_ship': 'रॉकेट',
      'space_shuttle': 'अंतरिक्ष यान',
      'space_station': 'अंतरिक्ष स्टेशन',
      'moon_rover': 'चाँद गाड़ी',
      'lunar_lander': 'चाँद पर उतरने वाला यान',
      'saturn': 'शनि',
      'jupiter': 'बृहस्पति',
      'mars': 'मंगल',
      'neptune': 'वरुण',
      'shooting_star': 'टूटता तारा',
      'constellation': 'तारामंडल',
      'space_helmet': 'अंतरिक्ष हेलमेट',
      'rocket_launch': 'रॉकेट उड़ान',
      'space_dog': 'अंतरिक्ष पिल्ला',
      'asteroid': 'अंतरिक्ष चट्टान',
      'galaxy': 'आकाशगंगा',
      'solar_system': 'सौर मंडल',
      'moon_base': 'चाँद अड्डा',
      'space_probe': 'अंतरिक्ष यान खोजी',
      'jetpack': 'जेटपैक',
      'space_capsule': 'अंतरिक्ष कैप्सूल',
      'meteor_shower': 'उल्का वर्षा',
      'space_suit': 'अंतरिक्ष सूट',
      'radio_telescope': 'रेडियो दूरबीन',
      'crescent_moon': 'सोता चाँद',
      'space_cat': 'अंतरिक्ष बिल्ली',
      'mission_patch': 'अंतरिक्ष बैज',
      'porthole': 'अंतरिक्ष खिड़की',
      'alien_planet': 'अनोखा ग्रह',
      'moon_flag': 'चाँद पर झंडा',
      'lion_cub': 'शेर का बच्चा',
      'tiger_cub': 'बाघ का बच्चा',
      'bear_cub': 'भालू का बच्चा',
      'fox_cub': 'लोमड़ी का बच्चा',
      'baby_panda': 'पांडा का बच्चा',
      'baby_koala': 'कोआला का बच्चा',
      'baby_elephant': 'हाथी का बच्चा',
      'baby_giraffe': 'जिराफ़ का बच्चा',
      'baby_zebra': 'ज़ेबरा का बच्चा',
      'baby_hippo': 'दरियाई घोड़े का बच्चा',
      'baby_rhino': 'गैंडे का बच्चा',
      'baby_monkey': 'बंदर का बच्चा',
      'baby_sloth': 'स्लॉथ का बच्चा',
      'joey': 'कंगारू का बच्चा',
      'fawn': 'हिरन का बच्चा',
      'foal': 'बछेड़ा',
      'bunny': 'खरगोश का बच्चा',
      'duckling': 'बत्तख का बच्चा',
      'gosling': 'हंस का बच्चा',
      'owlet': 'उल्लू का बच्चा',
      'baby_penguin': 'पेंगुइन का बच्चा',
      'seal_pup': 'सील का बच्चा',
      'baby_whale': 'व्हेल का बच्चा',
      'baby_dolphin': 'डॉल्फ़िन का बच्चा',
      'baby_turtle': 'कछुए का बच्चा',
      'baby_otter': 'ऊदबिलाव का बच्चा',
      'baby_hedgehog': 'साही का बच्चा',
      'baby_llama': 'लामा का बच्चा',
      'baby_goat': 'बकरी का बच्चा',
      'wolf_pup': 'भेड़िये का बच्चा',
      'firefighter_helmet': 'अग्निशामक हेलमेट',
      'fire_hydrant': 'फ़ायर हाइड्रेंट',
      'fire_extinguisher': 'आग बुझाने का यंत्र',
      'police_hat': 'पुलिस टोपी',
      'police_badge': 'पुलिस बैज',
      'police_motorbike': 'पुलिस मोटरसाइकिल',
      'doctor_bag': 'डॉक्टर का बैग',
      'stethoscope': 'स्टेथोस्कोप',
      'first_aid_kit': 'प्राथमिक चिकित्सा बॉक्स',
      'bandage': 'पट्टी',
      'wheelchair': 'व्हीलचेयर',
      'chef_hat': 'शेफ़ की टोपी',
      'mail_bag': 'डाक थैला',
      'envelope': 'चिट्ठी',
      'post_box': 'डाक पेटी',
      'mail_van': 'डाक गाड़ी',
      'pilot_cap': 'पायलट की टोपी',
      'lifeguard_tower': 'लाइफ़गार्ड टावर',
      'rescue_boat': 'बचाव नाव',
      'rescue_helicopter': 'बचाव हेलीकॉप्टर',
      'traffic_light': 'ट्रैफ़िक लाइट',
      'lollipop_sign': 'सड़क पार करने का संकेत',
      'recycling_bin': 'रीसाइक्लिंग डिब्बा',
      'street_sweeper': 'सड़क साफ़ करने वाली गाड़ी',
      'barber_pole': 'नाई का खंभा',
      'pet_carrier': 'पालतू जानवर का डिब्बा',
      'dentist_chair': 'दाँतों के डॉक्टर की कुर्सी',
      'postal_stamp': 'डाक टिकट',
      'walkie_talkie': 'वॉकी-टॉकी',
      'book_cart': 'किताबों की ट्रॉली',
      'crane': 'क्रेन',
      'bulldozer': 'बुलडोज़र',
      'dump_truck': 'डंपर ट्रक',
      'road_roller': 'रोड रोलर',
      'forklift': 'फ़ोर्कलिफ़्ट',
      'cherry_picker': 'ऊँचाई वाली मशीन',
      'wrecking_ball': 'तोड़ने वाली गेंद',
      'hard_hat': 'सुरक्षा टोपी',
      'traffic_cone': 'ट्रैफ़िक कोन',
      'toolbox': 'औज़ारों का डिब्बा',
      'hammer': 'हथौड़ा',
      'saw': 'आरी',
      'screwdriver': 'पेचकस',
      'wrench': 'पाना',
      'pliers': 'प्लास',
      'drill': 'ड्रिल मशीन',
      'paint_roller': 'पेंट रोलर',
      'paint_tin': 'पेंट का डिब्बा',
      'ladder': 'सीढ़ी',
      'bricks': 'ईंटें',
      'brick_wall': 'ईंटों की दीवार',
      'tape_measure': 'नापने का फ़ीता',
      'spirit_level': 'स्पिरिट लेवल',
      'nuts_bolts': 'नट और बोल्ट',
      'safety_vest': 'सुरक्षा जैकेट',
      'work_boots': 'काम के जूते',
      'roadwork_sign': 'सड़क काम का बोर्ड',
      'barrier': 'बैरियर',
      'scaffold': 'मचान',
      'jackhammer': 'जैकहैमर',
      'badger': 'बिज्जू',
      'chipmunk': 'चिपमंक',
      'mole': 'छछूंदर',
      'porcupine': 'साही',
      'bat': 'चमगादड़',
      'dormouse': 'डॉरमाउस',
      'lynx': 'बनबिलाव',
      'brown_hare': 'खरहा',
      'robin': 'रॉबिन',
      'blue_jay': 'नीलकंठ',
      'pine_marten': 'मार्टन',
      'stag_beetle': 'सींग वाला भृंग',
      'wild_boar': 'जंगली सूअर',
      'opossum': 'ओपोसम',
      'tree_hole': 'पेड़ में उल्लू',
      'pinecone': 'चीड़ का शंकु',
      'maple_leaf': 'मेपल का पत्ता',
      'oak_tree': 'बलूत का पेड़',
      'birch_tree': 'भोजपत्र का पेड़',
      'fern': 'फ़र्न',
      'berry_bush': 'बेर की झाड़ी',
      'toadstools': 'छतरी वाले मशरूम',
      'hollow_log': 'खोखला लट्ठा',
      'spider_web': 'मकड़ी का जाला',
      'hazelnuts': 'हेज़लनट',
      'leaf_pile': 'पत्तों का ढेर',
      'forest_stream': 'जंगल की धारा',
      'woodland_cottage': 'जंगल की झोपड़ी',
      'rabbit_burrow': 'खरगोश का बिल',
      'autumn_tree': 'पतझड़ का पेड़',
      'chameleon': 'गिरगिट',
      'tree_frog': 'पेड़ का मेंढक',
      'orangutan': 'ओरंगुटान',
      'lemur': 'लीमर',
      'tapir': 'टैपिर',
      'macaw': 'मकाउ तोता',
      'okapi': 'ओकापी',
      'anteater': 'चींटीखोर',
      'armadillo': 'आर्माडिलो',
      'iguana': 'इगुआना',
      'capybara': 'कैपीबारा',
      'gecko': 'छिपकली',
      'jaguar': 'जगुआर',
      'red_panda': 'लाल पांडा',
      'hornbill': 'धनेश',
      'cockatoo': 'कॉकटू',
      'tamarin': 'टैमरिन बंदर',
      'kinkajou': 'किंकाजू',
      'pangolin': 'पैंगोलिन',
      'jungle_butterfly': 'नीली तितली',
      'leafcutter_ants': 'पत्ती काटने वाली चींटियाँ',
      'hibiscus': 'गुड़हल',
      'orchid': 'ऑर्किड',
      'monstera_leaf': 'बड़ा पत्ता',
      'jungle_vines': 'जंगल की बेलें',
      'bromeliad': 'ब्रोमेलियाड',
      'cacao_pod': 'कोको फल',
      'giant_waterlily': 'बड़ी कुमुदिनी',
      'explorer_hat': 'खोजी की टोपी',
      'jungle_river': 'जंगल की नदी',
      'seesaw': 'सी-सॉ',
      'sandbox': 'रेत का गड्ढा',
      'monkey_bars': 'मंकी बार',
      'merry_go_round': 'गोल झूला',
      'spring_rider': 'स्प्रिंग वाला झूला',
      'climbing_frame': 'चढ़ने का ढाँचा',
      'tire_swing': 'टायर झूला',
      'spiral_slide': 'घुमावदार फिसलपट्टी',
      'park_bench': 'पार्क की बेंच',
      'duck_pond': 'बत्तखों का तालाब',
      'park_gate': 'पार्क का गेट',
      'lamp_post': 'लैंप पोस्ट',
      'bubble_wand': 'बुलबुले',
      'tricycle': 'तिपहिया साइकिल',
      'wagon': 'खिलौना गाड़ी',
      'stroller': 'बच्चा गाड़ी',
      'dog_walk': 'कुत्ते की सैर',
      'trampoline': 'ट्रैम्पोलिन',
      'playhouse': 'खेल घर',
      'zip_line': 'ज़िप लाइन',
      'drinking_fountain': 'पानी का नल',
      'picnic_blanket': 'पिकनिक की चादर',
      'hopscotch': 'स्टापू',
      'toy_sailboat': 'खिलौना नाव',
      'birdbath': 'चिड़ियों का स्नानघर',
      'flower_bed': 'फूलों की क्यारी',
      'basket_swing': 'घोंसला झूला',
      'rope_net': 'चढ़ने का जाल',
      'balance_beam': 'संतुलन पट्टी',
      'play_tunnel': 'खेल सुरंग',
      'rolling_pin': 'बेलन',
      'whisk': 'फेंटनी',
      'mixing_bowl': 'मिलाने का कटोरा',
      'frying_pan': 'कड़ाही',
      'spatula': 'पलटा',
      'oven_mitt': 'ओवन दस्ताना',
      'cutting_board': 'काटने का तख़्ता',
      'measuring_cup': 'नापने का जग',
      'egg_timer': 'रेत घड़ी',
      'salt_pepper': 'नमक और काली मिर्च',
      'cheese_grater': 'कद्दूकस',
      'ladle': 'करछी',
      'colander': 'छलनी',
      'bread_loaf': 'ब्रेड',
      'baguette': 'लंबी ब्रेड',
      'bagel': 'बेगल',
      'cinnamon_roll': 'दालचीनी रोल',
      'cake_stand': 'केक स्टैंड',
      'layer_cake': 'परतदार केक',
      'cookie_cutters': 'कुकी साँचे',
      'piping_bag': 'आइसिंग थैली',
      'egg_carton': 'अंडों का डिब्बा',
      'milk_carton': 'दूध का डिब्बा',
      'flour_sack': 'आटे का थैला',
      'butter_dish': 'मक्खन दानी',
      'jam_jar': 'जैम की बरनी',
      'sugar_bowl': 'चीनी दानी',
      'stand_mixer': 'मिक्सर मशीन',
      'kitchen_scale': 'रसोई तराज़ू',
      'baking_tray': 'बेकिंग ट्रे',
      'clown': 'हँसमुख जोकर',
      'juggler': 'बाज़ीगर',
      'acrobat': 'कलाबाज़',
      'unicycle': 'एक पहिया साइकिल',
      'trapeze': 'झूला करतब',
      'tightrope': 'रस्सी पर चलना',
      'stilts': 'पैर-लकड़ी वाला',
      'clown_car': 'जोकर की गाड़ी',
      'clown_shoes': 'जोकर के जूते',
      'ringmaster_hat': 'ऊँची टोपी',
      'circus_cannon': 'सर्कस की तोप',
      'strongman_weights': 'भारी वज़न',
      'juggling_balls': 'करतब की गेंदें',
      'juggling_pins': 'करतब की गदाएँ',
      'spinning_plates': 'घूमती प्लेटें',
      'balance_ball': 'तारों वाली गेंद',
      'ring_toss': 'छल्ला फेंक',
      'hook_a_duck': 'बत्तख पकड़ो',
      'high_striker': 'ताक़त की मशीन',
      'helter_skelter': 'घुमावदार फिसलन मीनार',
      'bumper_car': 'टक्कर वाली गाड़ी',
      'teacup_ride': 'कप वाला झूला',
      'candy_apple': 'टॉफ़ी सेब',
      'ticket_booth': 'टिकट घर',
      'circus_train': 'सर्कस की रेलगाड़ी',
      'spotlight': 'स्पॉटलाइट',
      'bass_drum': 'बड़ा ढोल',
      'prize_teddy': 'इनाम का टेडी',
      'fun_house': 'मज़ेदार घर',
      'swing_boat': 'झूला नाव',
      'happy_face': 'खुश',
      'sad_face': 'उदास',
      'grumpy_face': 'चिड़चिड़ा',
      'surprised_face': 'हैरान',
      'sleepy_face': 'नींद में',
      'silly_face': 'शरारती',
      'laughing_face': 'हँसता हुआ',
      'loving_face': 'प्यार भरा',
      'shy_face': 'शर्मीला',
      'proud_face': 'गर्वित',
      'worried_face': 'चिंतित',
      'excited_face': 'उत्साहित',
      'cool_face': 'कूल',
      'winking_face': 'आँख मारता',
      'thinking_face': 'सोचता हुआ',
      'scared_face': 'डरा हुआ',
      'crying_face': 'रोता हुआ',
      'yawning_face': 'जम्हाई लेता',
      'confused_face': 'उलझन में',
      'poorly_face': 'बीमार',
      'hungry_face': 'भूखा',
      'bored_face': 'ऊबा हुआ',
      'giggly_face': 'खिलखिलाता',
      'calm_face': 'शांत',
      'brave_face': 'बहादुर',
      'kissy_face': 'चुम्मी',
      'dizzy_face': 'चक्कर में',
      'thankful_face': 'आभारी',
      'cheeky_face': 'नटखट',
      'party_face': 'पार्टी वाला चेहरा',
      'pirate_hat': 'डाकू की टोपी',
      'ship_wheel': 'जहाज़ का पहिया',
      'spyglass': 'दूरबीन',
      'gold_coins': 'सोने के सिक्के',
      'pirate_cannon': 'डाकू की तोप',
      'pirate_flag': 'डाकू का झंडा',
      'rowboat': 'चप्पू वाली नाव',
      'treasure_island': 'ख़ज़ाने का द्वीप',
      'pirate_captain': 'डाकू कप्तान',
      'pirate_girl': 'डाकू लड़की',
      'pirate_boots': 'डाकू के जूते',
      'water_barrel': 'पीपा',
      'cannonballs': 'तोप के गोले',
      'crows_nest': 'निगरानी चौकी',
      'pearl_necklace': 'मोतियों का हार',
      'jewels': 'रत्न',
      'sea_serpent': 'प्यारा समुद्री साँप',
      'x_marks_spot': 'ख़ज़ाने का निशान',
      'pirate_cat': 'डाकू बिल्ली',
      'ship_bell': 'जहाज़ की घंटी',
      'ship_in_bottle': 'बोतल में जहाज़',
      'bandana': 'बंदना',
      'treasure_bag': 'ख़ज़ाने का थैला',
      'shipwreck': 'डूबा जहाज़',
      'pier': 'बंदरगाह',
      'pirate_cove': 'डाकू की खाड़ी',
      'gold_cup': 'सोने का प्याला',
      'mop_bucket': 'पोंछा और बाल्टी',
      'treasure_key': 'ख़ज़ाने की चाबी',
      'ship_lantern': 'जहाज़ की लालटेन',
      'yarn_ball': 'ऊन का गोला',
      'knitting': 'बुनाई',
      'sewing_machine': 'सिलाई मशीन',
      'buttons': 'बटन',
      'thread_spool': 'धागे की रील',
      'paint_tube': 'रंग की ट्यूब',
      'paint_pots': 'रंग की डिब्बियाँ',
      'clay_pot': 'मिट्टी का घड़ा',
      'origami_crane': 'काग़ज़ की चिड़िया',
      'paper_chain': 'काग़ज़ की लड़ी',
      'bead_necklace': 'मनकों की माला',
      'glitter_jar': 'चमकी की शीशी',
      'stencil': 'स्टेंसिल',
      'sticker_sheet': 'स्टिकर शीट',
      'pom_poms': 'पॉम-पॉम',
      'felt_pens': 'स्केच पेन',
      'pottery_wheel': 'कुम्हार का चाक',
      'paper_bag_puppet': 'थैली की कठपुतली',
      'handprint': 'हाथ की छाप',
      'rainbow_painting': 'इंद्रधनुष चित्र',
      'sketchbook': 'स्केचबुक',
      'craft_box': 'शिल्प का डिब्बा',
      'paper_crown': 'काग़ज़ का मुकुट',
      'tissue_flower': 'काग़ज़ का फूल',
      'pencil_pot': 'पेंसिल दानी',
      'chalk_sticks': 'चॉक',
      'playdough': 'खेल का आटा',
      'weaving': 'बुनकरी',
      'paper_snowflake': 'काग़ज़ का हिमकण',
      'tape_roll': 'चिपकने वाला टेप',
      'shopping_cart': 'शॉपिंग ट्रॉली',
      'shopping_basket': 'ख़रीदारी की टोकरी',
      'cash_register': 'कैश मशीन',
      'market_stall': 'बाज़ार की दुकान',
      'fruit_crate': 'फलों की पेटी',
      'price_tag': 'दाम की पर्ची',
      'shopping_bag': 'ख़रीदारी का थैला',
      'piggy_bank': 'गुल्लक',
      'coin_purse': 'बटुआ',
      'toy_shop': 'खिलौनों की दुकान',
      'flower_shop': 'फूलों की दुकान',
      'vending_machine': 'स्नैक मशीन',
      'gumball_machine': 'गमबॉल मशीन',
      'cereal_box': 'सीरियल का डिब्बा',
      'juice_bottle': 'जूस की बोतल',
      'cheese_wheel': 'चीज़',
      'tin_cans': 'टिन के डिब्बे',
      'freezer_chest': 'आइसक्रीम फ़्रीज़र',
      'balloon_stall': 'गुब्बारे वाला',
      'sweet_shop': 'मिठाई की दुकान',
      'delivery_bike': 'डिलीवरी साइकिल',
      'parcel': 'पार्सल',
      'veg_box': 'सब्ज़ियों की पेटी',
      'clothes_rail': 'कपड़ों का स्टैंड',
      'hat_stand': 'टोपी स्टैंड',
      'shop_bell': 'दुकान की घंटी',
      'bread_basket': 'ब्रेड की टोकरी',
      'pizza_box': 'पिज़्ज़ा का डिब्बा',
      'popcorn_machine': 'पॉपकॉर्न मशीन',
      'shoe_box': 'जूतों का डिब्बा',
      'tadpole': 'मेंढक का बच्चा',
      'newt': 'न्यूट',
      'toad': 'टोड',
      'heron': 'बगुला',
      'kingfisher': 'किलकिला',
      'moorhen': 'जलमुर्गी',
      'koi': 'कोई मछली',
      'goldfish': 'सुनहरी मछली',
      'frogspawn': 'मेंढक के अंडे',
      'river_otter': 'ऊदबिलाव',
      'water_vole': 'पानी का चूहा',
      'crayfish': 'नदी का केकड़ा',
      'trout': 'ट्राउट मछली',
      'salmon': 'उछलती सैल्मन',
      'pond_snail': 'तालाब का घोंघा',
      'damselfly': 'छोटी व्याध पतंग',
      'pond_skater': 'पानी पर चलने वाला कीड़ा',
      'bulrushes': 'सरकंडे',
      'water_lily': 'कुमुदिनी',
      'duck_family': 'बत्तख परिवार',
      'stepping_stones': 'पार करने के पत्थर',
      'wooden_bridge': 'लकड़ी का पुल',
      'pond_net': 'मछली का जाल',
      'water_wheel': 'पनचक्की',
      'river_rocks': 'नदी के पत्थर',
      'paper_boat': 'काग़ज़ की नाव',
      'rain_ripples': 'तालाब पर बारिश',
      'willow_tree': 'विलो का पेड़',
      'beaver_dam': 'ऊदबिलाव का बाँध',
      'river_bear': 'नदी पर भालू',
      'suitcase': 'सूटकेस',
      'passport': 'पासपोर्ट',
      'postcard': 'पोस्टकार्ड',
      'world_map': 'दुनिया का नक्शा',
      'travel_pillow': 'यात्रा तकिया',
      'luggage_tag': 'सामान का टैग',
      'control_tower': 'नियंत्रण टावर',
      'cruise_ship': 'क्रूज़ जहाज़',
      'hotel': 'होटल',
      'luggage_trolley': 'सामान की ट्रॉली',
      'jumbo_jet': 'बड़ा हवाई जहाज़',
      'seaplane': 'समुद्री विमान',
      'map_pin': 'नक्शे की पिन',
      'roof_box_car': 'छुट्टियों की कार',
      'caravan': 'कारवाँ',
      'double_decker_bus': 'डबल-डेकर बस',
      'tuk_tuk': 'ऑटो रिक्शा',
      'gondola': 'गोंडोला नाव',
      'eiffel_tower': 'एफ़िल टावर',
      'taj_mahal': 'ताजमहल',
      'leaning_tower': 'झुकी हुई मीनार',
      'pagoda': 'पगोडा',
      'great_wall': 'चीन की दीवार',
      'opera_house': 'ओपेरा हाउस',
      'colosseum': 'कोलोसियम',
      'night_train': 'रात की रेलगाड़ी',
      'travel_journal': 'यात्रा डायरी',
      'mountain_train': 'पहाड़ी रेलगाड़ी',
      'ferry': 'फ़ेरी',
      'balloon_festival': 'गुब्बारा उत्सव',
      'letter_a': 'A से Apple (सेब)',
      'letter_b': 'B से Butterfly (तितली)',
      'letter_c': 'C से Cat (बिल्ली)',
      'letter_d': 'D से Dog (कुत्ता)',
      'letter_e': 'E से Elephant (हाथी)',
      'letter_f': 'F से Frog (मेंढक)',
      'letter_g': 'G से Giraffe (जिराफ़)',
      'letter_h': 'H से House (घर)',
      'letter_i': 'I से Ice Cream (आइसक्रीम)',
      'letter_j': 'J से Jellyfish (जेलीफ़िश)',
      'letter_k': 'K से Kite (पतंग)',
      'letter_l': 'L से Lion (शेर)',
      'letter_m': 'M से Moon (चाँद)',
      'letter_n': 'N से Narwhal (नरव्हेल)',
      'letter_o': 'O से Owl (उल्लू)',
      'letter_p': 'P से Penguin (पेंगुइन)',
      'letter_q': 'Q से Quilt (रज़ाई)',
      'letter_r': 'R से Rabbit (खरगोश)',
      'letter_s': 'S से Sun (सूरज)',
      'letter_t': 'T से Tiger (बाघ)',
      'letter_u': 'U से Unicorn (यूनिकॉर्न)',
      'letter_v': 'V से Violin (वायलिन)',
      'letter_w': 'W से Whale (व्हेल)',
      'letter_x': 'X से Xylophone (ज़ाइलोफ़ोन)',
      'letter_y': 'Y से Yarn (ऊन का गोला)',
      'letter_z': 'Z से Zebra (ज़ेबरा)',
      'alphabet_train': 'वर्णमाला की रेल',
      'letter_magnets': 'अक्षर वाले चुंबक',
      'abc_book': 'ABC की किताब',
      'letter_blocks': 'अक्षरों के ब्लॉक',
      'number_0': 'शून्य (0)',
      'number_1': 'एक (1)',
      'number_2': 'दो (2)',
      'number_3': 'तीन (3)',
      'number_4': 'चार (4)',
      'number_5': 'पाँच (5)',
      'number_6': 'छह (6)',
      'number_7': 'सात (7)',
      'number_8': 'आठ (8)',
      'number_9': 'नौ (9)',
      'number_10': 'दस (10)',
      'number_11': 'ग्यारह (11)',
      'number_12': 'बारह (12)',
      'number_13': 'तेरह (13)',
      'number_14': 'चौदह (14)',
      'number_15': 'पंद्रह (15)',
      'number_16': 'सोलह (16)',
      'number_17': 'सत्रह (17)',
      'number_18': 'अठारह (18)',
      'number_19': 'उन्नीस (19)',
      'number_20': 'बीस (20)',
      'number_train': 'अंकों की रेल',
      'ten_frame': 'दस का खाना',
      'number_cake': 'अंकों वाला केक',
      'counting_bears': 'गिनती वाले भालू',
      'number_rocket': 'उलटी गिनती का रॉकेट',
      'number_line': 'संख्या रेखा',
      'tally_marks': 'गिनती की लकीरें',
      'number_house': 'अंकों का घर',
      'number_balloons': 'अंकों वाले गुब्बारे',
      'test_tubes': 'परखनलियाँ',
      'horseshoe_magnet': 'चुंबक',
      'lab_coat': 'लैब कोट',
      'safety_goggles': 'सुरक्षा चश्मा',
      'baking_soda_volcano': 'झाग वाला ज्वालामुखी',
      'prism_rainbow': 'इंद्रधनुष प्रिज़्म',
      'atom_model': 'परमाणु मॉडल',
      'bean_jar': 'उगती हुई फली',
      'light_bulb': 'बल्ब',
      'battery': 'बैटरी',
      'crystal_geode': 'क्रिस्टल पत्थर',
      'rock_collection': 'पत्थरों का संग्रह',
      'bug_hotel': 'कीड़ों का होटल',
      'funnel': 'कीप',
      'petri_dish': 'पेट्री डिश',
      'weather_station': 'मौसम केंद्र',
      'solar_panel': 'सौर पैनल',
      'wind_turbine': 'पवन चक्की',
      'balance_scales': 'तराज़ू',
      'bubbling_flask': 'बुलबुले वाली फ़्लास्क',
      'gears': 'गियर',
      'pulley': 'घिरनी',
      'bottle_rocket': 'बोतल रॉकेट',
      'water_cycle': 'जल चक्र',
      'sundial': 'धूप घड़ी',
      'young_scientist': 'नन्हा वैज्ञानिक',
      'circuit': 'सरल परिपथ',
      'slime_jar': 'स्लाइम का डिब्बा',
      'pipette': 'ड्रॉपर',
      'chemistry_set': 'विज्ञान किट',
      'steam_engine': 'भाप इंजन',
      'bullet_train': 'बुलेट ट्रेन',
      'freight_train': 'मालगाड़ी',
      'train_carriage': 'रेल का डिब्बा',
      'station_platform': 'स्टेशन का प्लेटफ़ॉर्म',
      'railway_signal': 'रेलवे सिग्नल',
      'level_crossing': 'रेलवे फाटक',
      'station_clock': 'स्टेशन की घड़ी',
      'conductor_cap': 'ड्राइवर की टोपी',
      'railway_bridge': 'रेल का पुल',
      'train_tunnel': 'सुरंग',
      'monorail': 'मोनोरेल',
      'funicular': 'पहाड़ी रेल',
      'sleeper_train': 'स्लीपर डिब्बा',
      'dining_car': 'भोजन यान',
      'guards_van': 'गार्ड का डिब्बा',
      'water_tower': 'पानी की टंकी',
      'ticket_office': 'टिकट घर',
      'model_railway': 'खिलौना रेल सेट',
      'diesel_train': 'डीज़ल इंजन',
      'train_whistle': 'रेल की सीटी',
      'luggage_cart': 'सामान की ट्रॉली',
      'snow_train': 'बर्फ़ हटाने वाली रेल',
      'handcar': 'हाथ गाड़ी',
      'departure_board': 'प्रस्थान बोर्ड',
      'roundhouse': 'इंजन शेड',
      'mail_train': 'डाक गाड़ी',
      'train_ticket': 'रेल टिकट',
      'train_driver': 'रेल चालक',
      'toy_train_engine': 'खुशमिज़ाज रेल',
      'phoenix': 'फ़ीनिक्स',
      'griffin': 'ग्रिफ़िन',
      'gnome_friend': 'बौना दोस्त',
      'friendly_yeti': 'प्यारा यती',
      'forest_elf': 'जंगल की परी',
      'pixie': 'नन्ही परी',
      'baby_dragon': 'नन्हा ड्रैगन',
      'unicorn_foal': 'नन्हा यूनिकॉर्न',
      'jackalope': 'सींगों वाला खरगोश',
      'cloud_whale': 'आसमानी व्हेल',
      'rainbow_snail': 'इंद्रधनुषी घोंघा',
      'moon_cat': 'चाँद वाली बिल्ली',
      'winged_kitten': 'पंखों वाला बिल्ली का बच्चा',
      'tooth_fairy': 'दाँत वाली परी',
      'merpup': 'जलपरी पिल्ला',
      'dragon_egg': 'ड्रैगन का अंडा',
      'sea_pony': 'समुद्री टट्टू',
      'flying_pig': 'उड़ने वाला सूअर',
      'mushroom_sprite': 'कुकुरमुत्ता परी',
      'lake_monster': 'झील का प्यारा दानव',
      'friendly_giant': 'प्यारा दैत्य',
      'wizard_owl': 'जादूगर उल्लू',
      'centaur': 'सेंटॉर',
      'cloud_sheep': 'बादल वाली भेड़',
      'baby_kraken': 'नन्हा क्रैकन',
      'star_bunny': 'तारों वाला खरगोश',
      'fairy_ring': 'परियों का घेरा',
      'sleeping_dragon': 'सोता हुआ ड्रैगन',
      'gnome_home': 'बौने का घर',
      'dragon_rider': 'ड्रैगन की सवारी',
      'tugboat': 'टगबोट',
      'fishing_boat': 'मछली पकड़ने की नाव',
      'houseboat': 'हाउसबोट',
      'paddle_steamer': 'पैडल स्टीमर',
      'catamaran': 'कैटामरैन',
      'hovercraft': 'होवरक्राफ़्ट',
      'speedboat': 'स्पीडबोट',
      'junk_boat': 'जंक नाव',
      'narrowboat': 'नहर की नाव',
      'icebreaker': 'बर्फ़ तोड़ने वाला जहाज़',
      'container_ship': 'कंटेनर जहाज़',
      'dinghy': 'छोटी डोंगी',
      'yacht': 'यॉट',
      'jet_ski': 'जेट स्की',
      'fireboat': 'दमकल नाव',
      'tall_ship': 'बड़ा पाल जहाज़',
      'barge': 'नदी का बजरा',
      'coracle': 'गोल नाव',
      'dragon_boat': 'ड्रैगन नाव',
      'dhow': 'ढाउ नाव',
      'outrigger_canoe': 'आउटरिगर डोंगी',
      'glass_bottom_boat': 'काँच के तले वाली नाव',
      'swan_pedalo': 'हंस वाली पैडल नाव',
      'bumper_boat': 'टक्कर वाली नाव',
      'lifeboat': 'बचाव नौका',
      'research_ship': 'विज्ञान जहाज़',
      'marina': 'मरीना',
      'sailor_kid': 'नन्हा नाविक',
      'canal_lock': 'नहर का फाटक',
      'bath_toy_boat': 'नहाने वाली नाव',
      'tablet': 'टैबलेट',
      'laptop': 'लैपटॉप',
      'smartphone': 'फ़ोन',
      'game_controller': 'गेम कंट्रोलर',
      'smart_watch': 'स्मार्ट घड़ी',
      'drone': 'ड्रोन',
      'printer': 'प्रिंटर',
      'smart_speaker': 'स्मार्ट स्पीकर',
      'desktop_computer': 'कंप्यूटर',
      'computer_mouse': 'कंप्यूटर माउस',
      'usb_stick': 'मेमोरी स्टिक',
      'phone_charger': 'चार्जर',
      'earbuds': 'ईयरबड्स',
      'vr_headset': 'वीआर हेडसेट',
      'video_camera': 'वीडियो कैमरा',
      'robot_vacuum': 'रोबोट वैक्यूम',
      'e_reader': 'ई-रीडर',
      'webcam': 'वेबकैम',
      'game_console': 'गेम कंसोल',
      'handheld_game': 'हाथ वाला गेम',
      'tv_remote': 'टीवी रिमोट',
      'joystick': 'जॉयस्टिक',
      'satellite_dish': 'डिश एंटीना',
      'power_bank': 'पावर बैंक',
      'coding_bot': 'कोडिंग रोबोट',
      'printer_3d': '3D प्रिंटर',
      'projector': 'प्रोजेक्टर',
      'arcade_machine': 'आर्केड मशीन',
      'wifi_router': 'वाई-फ़ाई राउटर',
      'stylus_pen': 'ड्रॉइंग टैबलेट',
      'farmer': 'किसान',
      'farmhouse': 'फ़ार्म हाउस',
      'milk_churn': 'दूध का कनस्तर',
      'apple_orchard': 'सेब का बाग',
      'pumpkin_patch': 'कद्दू का खेत',
      'corn_field': 'मक्के का खेत',
      'vegetable_patch': 'सब्ज़ियों की क्यारी',
      'green_watering_can': 'हरा फुहारा',
      'egg_basket': 'अंडों की टोकरी',
      'beehive_box': 'मधुमक्खी के छत्ते',
      'farm_gate': 'खेत का फाटक',
      'sheepdog': 'गड़रिया कुत्ता',
      'combine_harvester': 'कंबाइन हार्वेस्टर',
      'grain_silo': 'अनाज का गोदाम',
      'baby_calf': 'नन्हा बछड़ा',
      'horse_stable': 'अस्तबल',
      'farm_stall': 'खेत की दुकान',
      'berry_picking': 'बेरी तोड़ना',
      'wheat_sheaf': 'गेहूँ का गट्ठर',
      'seed_packets': 'बीजों के पैकेट',
      'cabbage': 'पत्तागोभी',
      'enormous_turnip': 'विशाल शलजम',
      'sheep_shearing': 'ऊनी स्वेटर',
      'muddy_piglets': 'कीचड़ में सूअर के बच्चे',
      'hay_ride': 'भूसे की गाड़ी की सैर',
      'rooster_vane': 'मुर्गे वाला मौसम-सूचक',
      'cornucopia': 'फ़सल की टोकरी',
      'corn_maze': 'मक्के की भूलभुलैया',
      'rooster_crow': 'सुबह का मुर्गा',
      'barn_owl': 'खलिहान का उल्लू',
      'hero_girl': 'सुपर हीरो लड़की',
      'hero_boy': 'सुपर हीरो लड़का',
      'flying_hero': 'उड़ता हीरो',
      'hero_dog': 'सुपर पिल्ला',
      'hero_cat': 'सुपर बिल्ली',
      'hero_mask': 'हीरो का मुखौटा',
      'hero_boots': 'हीरो के जूते',
      'hero_belt': 'हीरो की बेल्ट',
      'hero_badge': 'हीरो का बैज',
      'hero_shield': 'हीरो का निशान',
      'hero_car': 'हीरो की कार',
      'hero_jet': 'हीरो का जेट',
      'hero_hq': 'हीरो का मुख्यालय',
      'kitten_rescue': 'बिल्ली के बच्चे का बचाव',
      'hero_team': 'हीरो की टीम',
      'hero_signal': 'हीरो का सिग्नल',
      'hero_bike': 'हीरो की साइकिल',
      'hero_hamster': 'सुपर हैम्स्टर',
      'robot_sidekick': 'रोबोट साथी',
      'power_gloves': 'हीरो के दस्ताने',
      'hero_watch': 'हीरो की घड़ी',
      'hero_glider': 'हीरो का ग्लाइडर',
      'speedy_hero': 'तेज़ हीरो',
      'strong_hero': 'ताकतवर हीरो',
      'hero_training': 'हीरो की ट्रेनिंग',
      'hero_trophy': 'हीरो की ट्रॉफ़ी',
      'hero_grandma': 'सुपर दादी',
      'hero_baby': 'सुपर बेबी',
      'hero_teddy': 'सुपर टेडी',
      'hero_comic': 'हीरो की कॉमिक',
      'washing_hands': 'हाथ धोना',
      'brushing_teeth': 'दाँत साफ़ करना',
      'healthy_plate': 'सेहतमंद थाली',
      'fruit_bowl': 'फलों का कटोरा',
      'glass_of_water': 'पानी का गिलास',
      'morning_stretch': 'सुबह की अंगड़ाई',
      'tree_pose': 'वृक्षासन',
      'jogging': 'दौड़ लगाना',
      'bike_ride': 'साइकिल की सैर',
      'swimming': 'तैराकी',
      'skipping': 'रस्सी कूदना',
      'sleeping_well': 'अच्छी नींद',
      'sun_safety': 'धूप से बचाव',
      'tissue_sneeze': 'रुमाल में छींक',
      'veggie_basket': 'सब्ज़ियों की टोकरी',
      'salad_bowl': 'सलाद का कटोरा',
      'smoothie': 'फलों की स्मूदी',
      'lunch_box': 'सेहतमंद टिफ़िन',
      'doctor_checkup': 'डॉक्टर से जाँच',
      'happy_heart': 'खुश दिल',
      'strong_muscles': 'मज़बूत मांसपेशियाँ',
      'drinking_milk': 'दूध का गिलास',
      'nature_walk': 'प्रकृति की सैर',
      'breakfast_table': 'नाश्ते का समय',
      'jumping_jacks': 'उछल-कूद व्यायाम',
      'calm_breathing': 'शांत साँसें',
      'clean_teeth_smile': 'चमकती मुस्कान',
      'hair_brushing': 'बाल सँवारना',
      'water_bottle_kid': 'पानी पियो',
      'tidy_up': 'सफ़ाई का समय',
      'meerkat': 'मीरकैट',
      'warthog': 'जंगली सूअर',
      'gazelle': 'हिरन',
      'wildebeest': 'वाइल्डबीस्ट',
      'fennec_fox': 'फ़ेनेक लोमड़ी',
      'desert_tortoise': 'रेगिस्तानी कछुआ',
      'oasis': 'नख़लिस्तान',
      'sand_dunes': 'रेत के टीले',
      'baobab_tree': 'बाओबाब का पेड़',
      'acacia_tree': 'बबूल का पेड़',
      'termite_mound': 'दीमक की बाँबी',
      'jackrabbit': 'रेगिस्तानी खरगोश',
      'roadrunner': 'रोडरनर पक्षी',
      'aardvark': 'एर्डवार्क',
      'safari_jeep': 'सफ़ारी जीप',
      'safari_hat': 'सफ़ारी टोपी',
      'watering_hole': 'पानी का गड्ढा',
      'savanna_sunset': 'घास के मैदान में सूर्यास्त',
      'prickly_pear': 'नागफनी',
      'tumbleweed': 'लुढ़कती झाड़ी',
      'desert_flower': 'रेगिस्तान का फूल',
      'balloon_safari': 'गुब्बारे से सफ़ारी',
      'camel_caravan': 'ऊँटों का काफ़िला',
      'dung_beetle': 'गोबर का भृंग',
      'weaver_nest': 'बया का घोंसला',
      'leopard': 'तेंदुआ',
      'secretary_bird': 'सेक्रेटरी पक्षी',
      'mongoose': 'नेवला',
      'buffalo': 'भैंसा',
      'desert_camp': 'रेगिस्तान में डेरा',
      'happy_avocado': 'खुश एवोकाडो',
      'sushi_roll': 'सुशी दोस्त',
      'dumplings': 'मोमो दोस्त',
      'rice_ball': 'चावल का गोला',
      'pineapple_pal': 'अनानास दोस्त',
      'kiwi_slice': 'कीवी का टुकड़ा',
      'mango_smile': 'मुस्कुराता आम',
      'coconut_friend': 'नारियल दोस्त',
      'pea_pod_family': 'फली में मटर',
      'bento_box': 'बेंटो डिब्बा',
      'steamed_bun': 'भाप वाला बन',
      'pudding_cup': 'हिलता पुडिंग',
      'macaron_stack': 'मैकरॉन की मीनार',
      'fruit_kebab': 'फलों की सींक',
      'berry_tart': 'बेरी टार्ट',
      'boba_tea': 'बबल टी',
      'cherry_twins': 'जुड़वाँ चेरी',
      'fries_box': 'खुश फ़्राइज़',
      'mochi_trio': 'मोची दोस्त',
      'boiled_egg': 'अंडा दोस्त',
      'blueberry_bunch': 'ब्लूबेरी का गुच्छा',
      'spring_roll': 'स्प्रिंग रोल',
      'tofu_cube': 'टोफ़ू का टुकड़ा',
      'happy_burrito': 'खुश बरीटो',
      'yogurt_pot': 'दही का डिब्बा',
      'pepper_pals': 'शिमला मिर्च दोस्त',
      'happy_radish': 'खुश मूली',
      'fortune_cookie': 'भाग्य वाला बिस्कुट',
      'jelly_beans': 'जेली बीन्स का डिब्बा',
      'dragon_fruit': 'ड्रैगन फ़्रूट',
      'ballerina': 'बैलेरीना',
      'tap_dancer': 'टैप डांसर',
      'hip_hop_dancer': 'स्ट्रीट डांसर',
      'theatre_masks': 'नाटक के मुखौटे',
      'stage_lights': 'मंच की बत्तियाँ',
      'karaoke': 'गायन सितारा',
      'show_ticket': 'शो का टिकट',
      'magician': 'जादूगर',
      'marionette': 'कठपुतली',
      'costume_trunk': 'पोशाकों का संदूक',
      'tap_shoes': 'टैप डांस के जूते',
      'disco_dancer': 'डिस्को डांसर',
      'ribbon_dancer': 'रिबन डांसर',
      'cheerleader': 'चीयरलीडर',
      'dance_studio': 'नृत्य स्टूडियो',
      'theatre_seats': 'नाटकघर की कुर्सियाँ',
      'curtain_call': 'झुककर अभिवादन',
      'folk_dancers': 'घेरे में नाच',
      'ice_dancer': 'बर्फ़ पर नर्तकी',
      'breakdancer': 'ब्रेक डांसर',
      'dance_mat': 'डांस मैट',
      'music_speaker': 'पार्टी स्पीकर',
      'dressing_room': 'ड्रेसिंग रूम का शीशा',
      'talent_show': 'प्रतिभा शो',
      'lion_dance': 'शेर नृत्य',
      'conga_line': 'पार्टी नाच',
      'tambourine_dancer': 'डफली नृत्य',
      'microphone_star': 'चमकता सितारा',
      'marching_drummer': 'मार्चिंग ढोलवादक',
      'shadow_puppets': 'छाया कठपुतलियाँ',
      'sparrow': 'गौरैया',
      'blue_tit': 'नीली टिटमाउस',
      'cardinal': 'कार्डिनल',
      'goldfinch': 'गोल्डफ़िंच',
      'bluebird': 'ब्लूबर्ड',
      'kookaburra': 'कूकाबुरा',
      'pelican': 'हवासील',
      'magpie': 'मैगपाई',
      'wren': 'रेन चिड़िया',
      'budgie': 'बजरीगर',
      'lovebirds': 'लवबर्ड्स',
      'cockatiel': 'कॉकटील',
      'canary': 'कैनरी',
      'dove': 'फ़ाख़्ता',
      'swallow': 'अबाबील',
      'pheasant': 'तीतर',
      'quail': 'बटेर',
      'emu': 'एमू',
      'scarlet_ibis': 'लाल आइबिस',
      'hoopoe': 'हुदहुद',
      'bee_eater': 'पतरिंगा',
      'oriole': 'पीलक',
      'albatross': 'अल्बाट्रॉस',
      'blackbird': 'ब्लैकबर्ड',
      'starling': 'मैना',
      'mandarin_duck': 'मैंडरिन बत्तख',
      'lyrebird': 'लायरबर्ड',
      'dancing_crane': 'नाचता सारस',
      'bird_feeder': 'पक्षियों का दाना घर',
      'birdwatching': 'पक्षी देखना',
      'electric_car': 'इलेक्ट्रिक कार',
      'charging_station': 'चार्जिंग स्टेशन',
      'car_wash': 'कार धुलाई',
      'garage_workshop': 'कार गैराज',
      'parking_lot': 'कार पार्किंग',
      'roundabout': 'गोल चक्कर',
      'zebra_crossing': 'ज़ेबरा क्रॉसिंग',
      'stop_sign': 'सड़क के संकेत',
      'toll_booth': 'टोल बूथ',
      'highway': 'राजमार्ग',
      'mountain_road': 'पहाड़ी सड़क',
      'convertible': 'खुली छत वाली कार',
      'limousine': 'लंबी लिमोज़ीन',
      'pickup_truck': 'पिक-अप ट्रक',
      'car_transporter': 'कार ढोने वाला ट्रक',
      'concrete_truck': 'कंक्रीट मिक्सर',
      'recycling_truck': 'रीसाइक्लिंग ट्रक',
      'go_kart': 'गो-कार्ट',
      'monster_truck': 'मॉन्स्टर ट्रक',
      'vintage_car': 'पुरानी कार',
      'sports_car': 'स्पोर्ट्स कार',
      'steering_wheel': 'स्टीयरिंग व्हील',
      'toy_car_track': 'खिलौना कार ट्रैक',
      'road_trip': 'सड़क यात्रा',
      'drive_in_movie': 'ड्राइव-इन सिनेमा',
      'bike_lane': 'साइकिल लेन',
      'petrol_pump': 'पेट्रोल पंप',
      'tyre_change': 'टायर बदलना',
      'car_dashboard': 'कार का डैशबोर्ड',
      'minibus': 'मिनी बस',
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
      'food_treats': 'स्वादिष्ट खाना',
      'dino_world': 'डायनासोर की दुनिया',
      'music_time': 'संगीत का समय',
      'sports_games': 'खेल और खेलकूद',
      'clothes_dressup': 'कपड़े और सजना',
      'around_home': 'घर की चीज़ें',
      'bath_bedtime': 'नहाना और सोना',
      'school_time': 'स्कूल का समय',
      'beach_summer': 'समुद्र तट और गर्मी',
      'party_time': 'पार्टी का समय',
      'fairy_tales': 'परियों की कहानियाँ',
      'winter_fun': 'सर्दियों की मस्ती',
      'camping_outdoors': 'कैंपिंग और बाहर',
      'shapes_patterns': 'आकार और पैटर्न',
      'monsters_robots': 'राक्षस और रोबोट',
      'space_adventure': 'अंतरिक्ष की सैर',
      'baby_animals': 'जानवरों के बच्चे',
      'helpers_jobs': 'मददगार और काम',
      'construction_site': 'निर्माण स्थल',
      'woodland_forest': 'जंगल के दोस्त',
      'rainforest': 'वर्षावन',
      'park_playground': 'पार्क और खेल का मैदान',
      'kitchen_baking': 'रसोई और बेकिंग',
      'circus_fair': 'सर्कस और मेला',
      'feelings_faces': 'भावनाएँ और चेहरे',
      'pirate_adventure': 'समुद्री डाकू की सैर',
      'arts_crafts': 'कला और शिल्प',
      'shop_market': 'दुकान और बाज़ार',
      'pond_river': 'तालाब और नदी',
      'travel_time': 'यात्रा का समय',
      'alphabet_abc': 'वर्णमाला ABC',
      'numbers_123': 'अंक 123',
      'science_lab': 'नन्हे वैज्ञानिक',
      'trains_railway': 'रेलगाड़ी और रेलवे',
      'magical_creatures': 'जादुई जीव',
      'boats_ships': 'नाव और जहाज़',
      'tech_gadgets': 'तकनीक और गैजेट',
      'farm_harvest': 'खेत और फ़सल',
      'little_heroes': 'नन्हे हीरो',
      'healthy_me': 'सेहतमंद मैं',
      'desert_savanna': 'रेगिस्तान और घास का मैदान',
      'cute_food': 'प्यारे खाने वाले दोस्त',
      'dance_show': 'नाच और शो',
      'bird_friends': 'पक्षी दोस्त',
      'cars_roads': 'गाड़ियाँ और सड़कें',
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
