// Réglages Firebase du jeu. Ne remplace PAS ce fichier quand tu mets à jour le jeu : seul index.html change.
// firebaseUrl : adresse de la Realtime Database (classement partagé).
// apiKey : « Clé API Web » du projet (Console Firebase › Paramètres du projet › Général).
// contact : adresse email affichée aux joueurs (confidentialité, règles du jeu, signalements). OBLIGATOIRE pour l'App Store.
// editor : nom affiché comme responsable du jeu sur la page de confidentialité.
// site : adresse publique du jeu, utilisée dans les liens partagés depuis l'app iOS.
// rcIos / rcAndroid : clés publiques RevenueCat (achat de gemmes), « appl_… » et « goog_… ». Vides = gemmes pas encore en vente.
// appStore / playStore : liens vers l'app dans les stores, facultatifs.
// VIDÉOS PUBLICITAIRES VOLONTAIRES (app iPhone / Android seulement ; vides = aucun bouton vidéo) :
//   adIos / adAndroid : identifiant AdMob du bloc « Avec récompense » (ca-app-pub-…/…). adTest : true = publicités de test de Google, à passer à false avant la mise en vente.
// CONNEXION AVEC GOOGLE OU APPLE (vide ou false = bouton caché) :
//   googleClientId : ID client OAuth « Web » (…apps.googleusercontent.com). Bouton Google sur le site web et dans l'app Android.
//   appleServiceId : Services ID Apple (ex. com.mb.geoquizz.web). Bouton Apple sur le site web.
//   appleNative : true = bouton « Continuer avec Apple » dans l'app iPhone.
//   googleIosClientId : ID client OAuth « iOS » (CLIENT_ID de GoogleService-Info.plist). Bouton Google dans l'app iPhone, affiché seulement si appleNative est true.
window.GQ_CONFIG={
  firebaseUrl:"https://geoquizz-5c149-default-rtdb.europe-west1.firebasedatabase.app",
  apiKey:"AIzaSyCtM7CPpQ4vmH65czAn85CW4SxyWfcX8nc",
  contact:"simojelloun@gmail.com",
  editor:"OSH",
  site:"https://simojelloun.github.io/geoQuizz/",
  googleClientId:"179993013919-g1r8qbm9kkluh8uee2onskt2n0shcqed.apps.googleusercontent.com",
  appleServiceId:"",
  appleNative:false,
  googleIosClientId:"179993013919-1p8vhou3uj6o2i1eiporla3ribio6thj.apps.googleusercontent.com",
  adIos:"",
  adAndroid:"",
  pushUrl:"https://geoquizz-push.osh-app.workers.dev",
  adTest:true,
  rcIos:"",
  rcAndroid:"",
  appStore:"https://apps.apple.com/app/id6840760518",
  playStore:""
};
