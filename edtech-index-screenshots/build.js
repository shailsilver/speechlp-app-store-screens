const { chromium } = require('playwright'); const path=require('path');
const cards=[
 ['01_learning_path','A guided learning path','Children follow a map of levels. An age-based screener in the first levels finds the sounds that need practice.','path.jpg','phone'],
 ['02_slp_video_lessons','Lessons from certified SLPs','Short videos show how each sound is made, modeled by two certified speech-language pathologists.','video.jpg','phone'],
 ['03_speaking_practice','Speak, then get instant feedback','Children say each word aloud and get feedback from speech recognition on every word.','practice.jpg','phone'],
 ['04_speaking_games','Games kids want to play','1,500+ practice words across all 24 English consonants, in games like Beary Hungry and Pilot Penguin.','game.jpg','phone'],
 ['05_speechtherapist_app','SpeechTherapist.app for SLPs','Assign target sounds and see home sessions, words practiced, and accuracy for each sound.','st-data.jpg','wide'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [f,t,c,img,kind] of cards){
const logo = kind==='wide' ? 'speechtherapist-logo.png' : 'speechlp-logo.png';
const shot = kind==='wide'
 ? `<img src="src/${img}" style="width:960px;border-radius:24px;border:2px solid #dcdce6;box-shadow:0 18px 50px rgba(18,41,74,.28);background:#fff">`
 : `<img src="src/${img}" style="height:900px;border-radius:44px;box-shadow:0 18px 50px rgba(18,41,74,.28)">`;
const html=`<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;background:linear-gradient(135deg,#f3f1fb 0%,#e8f3fc 100%);font-family:'Inter',sans-serif;color:#12294A;display:flex;align-items:center;justify-content:space-between;padding:0 130px 0 150px;overflow:hidden}
.txt{width:${kind==='wide'?620:760}px}
.logo{height:70px;margin-bottom:56px}
h1{font-family:'Inter Display','Inter',sans-serif;font-size:${kind==='wide'?64:76}px;font-weight:800;line-height:1.08;letter-spacing:-1px}
.bar{width:110px;height:10px;border-radius:5px;background:#E06C66;margin:36px 0 34px}
p{font-size:38px;line-height:1.4;color:#3d4a63}
</style></head><body><div class="txt"><img class="logo" src="src/${logo}"><h1>${t}</h1><div class="bar"></div><p>${c}</p></div><div>${shot}</div></body></html>`;
await p.setContent(html,{waitUntil:'load'}); await p.goto('about:blank');
require('fs').writeFileSync('tmp.html',html); await p.goto('file://'+path.resolve('tmp.html')); await p.waitForLoadState('networkidle');
await p.screenshot({path:f+'.png'});}
require('fs').unlinkSync('tmp.html'); await b.close();})();
