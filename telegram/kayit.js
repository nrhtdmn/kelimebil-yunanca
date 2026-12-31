// ── KAYIT (sunucusuz sürüm: ilerleme Telegram CloudStorage'da, kullanıcının hesabında) ──
// Telegram sınırı: kullanıcı başına 1024 anahtar, değer başına 4096 karakter.
//   ana        ayarlar, istatistik, yarım kalan tekrar ve ders
//   gramer     gramer ilerlemesi
//   g_YYYY-MM  o ayın günlük kart sayıları
//   k_<deste>  destedeki kelimelerin ilerlemesi
//   n_<kelime> hafıza notu
// Uzun kayıtlar <ad>_0_<sıra> / <ad>_1_<sıra> parçalarına bölünür; başlık en son yazıldığı için yarım kalan yazma eskisini bozmaz.
const TG=window.Telegram&&window.Telegram.WebApp;
const INIT=(TG&&TG.initData)||'';
if(TG&&INIT){TG.ready();TG.expand();if(TG.isVersionAtLeast('7.7'))TG.disableVerticalSwipes();}

const HATIRLATMA_VAR=false;
const PARCA=3500,AZAMI_NOT=500,AZAMI_NOT_SAYISI=500;
const SEVIYE_KOD={new:0,review:1,permanent:2},SEVIYE_AD=['new','review','permanent'];
const K={hazir:false,surum:0,son:new Map(),durum:'',cevaplar:[],sifirla:false,gidiyor:false,zaman:null,yazili:new Map(),nesil:new Map()};

async function icerikGetir(ad){const r=await fetch('../'+ad+'.json');if(!r.ok)throw new Error('HTTP '+r.status);return r.json();}

function bulut(yontem,...arg){
  return new Promise((res,rej)=>{
    const z=setTimeout(()=>rej(new Error('Telegram yanıt vermedi')),15000);
    TG.CloudStorage[yontem](...arg,(err,v)=>{clearTimeout(z);err?rej(new Error(String(err))):res(v);});
  });
}
async function bulutOku(anahtarlar){
  const p=[];for(let i=0;i<anahtarlar.length;i+=100)p.push(anahtarlar.slice(i,i+100));
  return Object.assign({},...await Promise.all(p.map(a=>bulut('getItems',a))));
}
// Türkçe ve Yunan harfleri \uXXXX olarak yazılır; böylece karakter ve bayt sınırı aynı olur
const sade=v=>JSON.stringify(v).replace(/[\u007f-\uffff]/g,c=>'\\u'+c.charCodeAt(0).toString(16).padStart(4,'0'));

async function kayitYaz(ad,s){
  if(s.length<=PARCA){await bulut('setItem',ad,s);return;}
  const nesil=K.nesil.get(ad)===0?1:0,n=Math.ceil(s.length/PARCA);
  for(let i=0;i<n;i++)await bulut('setItem',`${ad}_${nesil}_${i}`,s.slice(i*PARCA,(i+1)*PARCA));
  await bulut('setItem',ad,`#${nesil}:${n}`);
  K.nesil.set(ad,nesil);
}
function kayitCoz(ad,ham){
  let s=ham[ad];if(!s)return null;
  const m=/^#([01]):(\d+)$/.exec(s);
  if(m){K.nesil.set(ad,+m[1]);s='';for(let i=0;i<+m[2];i++)s+=ham[`${ad}_${m[1]}_${i}`]||'';}
  K.yazili.set(ad,s);
  return JSON.parse(s);
}

async function kayitOku(){
  if(!TG.isVersionAtLeast('6.9')){dur('Telegram sürümün eski. Telegram\'ı güncelleyip yeniden aç.');return new Promise(()=>{});}
  const anahtarlar=await bulut('getKeys');
  if(!anahtarlar.length)return {surum:0,durum:null,kelimeler:{}};
  const ham=await bulutOku(anahtarlar);
  const ana=kayitCoz('ana',ham)||{},kelimeler={},done={},dailyLog={};
  const kel=id=>kelimeler[id]=kelimeler[id]||{adim:0,sonraki:null,seviye:'new',yanlis:0,notu:null};
  for(const a of anahtarlar){
    if(/^k_/.test(a)&&!/_[01]_\d+$/.test(a)){
      const d=kayitCoz(a,ham);if(!d)continue;
      if(d.b)done[a.slice(2)]=d.b;
      for(const [id,[adim,sonraki,sev,yanlis]] of Object.entries(d.k))Object.assign(kel(id),{adim,sonraki,seviye:SEVIYE_AD[sev],yanlis});
    }else if(/^g_\d{4}-\d\d$/.test(a))Object.assign(dailyLog,kayitCoz(a,ham));
    else if(/^n_/.test(a))kel(a.slice(2)).notu=kayitCoz(a,ham);
  }
  return {surum:ana.surum||0,kelimeler,durum:{settings:ana.settings,stats:{...ana.stats,dailyLog},monthly:ana.monthly,
    lesson:ana.lesson,rev:ana.rev,grammar:kayitCoz('gramer',ham),done}};
}

function kelimeKaydi(w){return {adim:w.reviewStep||0,sonraki:w.nextReview||null,seviye:w.level||'new',yanlis:w.lapses||0,notu:w.note||null};}
const BOS_KAYIT=JSON.stringify(kelimeKaydi({}));
function genelDurum(){return {};} // bu sürümde değişiklik anahtar anahtar izlenir (K.yazili)

/** Olması gereken bütün anahtarlar, yazılma sırasıyla. */
function kayitlar(){
  const m=new Map(),deste={};
  S.words.forEach(w=>{
    const p=kelimeKaydi(w);
    if(p.notu)m.set('n_'+w.id,sade(p.notu));
    if(p.adim||p.sonraki||p.yanlis||p.seviye!=='new')(deste[w.deckId]=deste[w.deckId]||{})[w.id]=[p.adim,p.sonraki,SEVIYE_KOD[p.seviye],p.yanlis];
  });
  S.decks.forEach(d=>{const b=d.status==='complete'?d.completedDate:null;if(b||deste[d.id])m.set('k_'+d.id,sade({b,k:deste[d.id]||{}}));});
  const {dailyLog,...stats}=S.stats,ay={};
  Object.entries(dailyLog).forEach(([g,v])=>{(ay[g.slice(0,7)]=ay[g.slice(0,7)]||{})[g]=v;});
  Object.entries(ay).forEach(([a,v])=>m.set('g_'+a,sade(v)));
  if(S.grammar)m.set('gramer',sade(S.grammar));
  // Kelimelerden sonra yazılır: araya kapanma girerse biten deste kaybolmaz
  m.set('ana',sade({surum:K.surum,settings:S.settings,stats,monthly:S.monthly,lesson:S.lesson||null,rev:S.rev||null}));
  return m;
}
function persist(){
  if(!K.hazir)return;
  if(TG.isVersionAtLeast('6.2'))TG.enableClosingConfirmation(); // kayıt bitmeden kapatılırsa Telegram sorar
  clearTimeout(K.zaman);K.zaman=setTimeout(kaydet,600);
}
async function kaydet(){
  if(!K.hazir||K.gidiyor)return; // giden kayıt bitince yeniden bakılır
  clearTimeout(K.zaman);K.gidiyor=true;
  const oncekiSurum=K.surum;let hata=0;
  for(;;){
    try{
      if(K.sifirla){
        const a=await bulut('getKeys');if(a.length)await bulut('removeItems',a);
        K.yazili.clear();K.nesil.clear();K.sifirla=false;
      }
      let m=kayitlar(),fark=[...m].filter(([a,s])=>K.yazili.get(a)!==s);
      const sil=[...K.yazili.keys()].filter(a=>a.startsWith('n_')&&!m.has(a));
      if(!fark.length&&!sil.length)break;
      if(K.surum===oncekiSurum){K.surum++;m=kayitlar();fark=[...m].filter(([a,s])=>K.yazili.get(a)!==s);}
      for(const [a,s] of fark){await kayitYaz(a,s);K.yazili.set(a,s);}
      if(sil.length){await bulut('removeItems',sil);sil.forEach(a=>K.yazili.delete(a));}
      if(hata){notify('Bağlantı geldi, ilerlemen kaydedildi ✓');hata=0;}
    }catch(e){
      console.error('Kayıt:',e);
      if(!hata++)notify('İlerleme şu an kaydedilemiyor; yeniden denenecek.');
      await new Promise(r=>setTimeout(r,Math.min(30000,2000*hata)));
    }
  }
  K.gidiyor=false;
  if(TG.isVersionAtLeast('6.2'))TG.disableClosingConfirmation();
}
// Uygulamaya dönünce: bu arada başka cihazda çalışıldıysa eski kayıt yenisinin üstüne yazılmasın
async function kayitTazele(){
  if(!K.hazir||K.gidiyor)return;
  const s=K.surum;
  try{
    const ana=await bulut('getItem','ana');if(!ana||K.gidiyor||K.surum!==s)return;
    if(ana[0]==='#'?ana!==`#${K.nesil.get('ana')}:${Math.ceil((K.yazili.get('ana')||'').length/PARCA)}`:JSON.parse(ana).surum!==s)
      dur('Başka bir cihazda çalışmaya devam etmişsin.','Güncel halini aç');
  }catch(e){}
}
