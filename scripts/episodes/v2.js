/* Video 2 : un groupe de messages entre pays */
const PAYS={FR:['France','#3f7fd0'],UK:['Royaume-Uni','#a8508f'],RU:['Russie','#3c9a5f'],AL:['Allemagne','#707a88'],AH:['Autriche-Hongrie','#d2872c'],IT:['Italie','#2a9d95'],SE:['Serbie','#c0483c'],BE:['Belgique','#b8931b']};
const INI={FR:'F',UK:'RU',RU:'R',AL:'A',AH:'AH',IT:'I',SE:'S',BE:'B'};
const X0=70,X1=1010,YT=330,YB=1262;
function rond(k,x,y,r){g.fillStyle=PAYS[k][1];g.beginPath();g.arc(x,y,r,0,7);g.fill();txt(INI[k],x,y+2,r*(INI[k].length>1?.85:1.1),'#fff',{w:800})}
/* chaque element : [debut, hauteur, dessin(t) avec origine en haut a gauche, fin facultative] */
const msg=(t0,k,s,o={})=>{const n=o.n||1;return[t0,150+(n-1)*58,t=>{const d=o.droite,w=o.w||620,x=d?940-w-100:100;rond(k,d?895:45,72,42);box(x,8,w,126+(n-1)*58,26,d?'#d6efc9':'#fff',false);txt(PAYS[k][0],x+26,42,32,PAYS[k][1],{w:800,a:'left'});txtLignes(s,x+26,68,46,w-46,'#1b1f27',{w:600,a:'left',haut:1})}]};
const ecrit=(t0,t1,k)=>[t0,118,t=>{rond(k,45,56,38);box(100,8,800,94,26,'#fff',false);txtFit(PAYS[k][0]+' est en train d’écrire',126,56,40,630,'#5b6573',{w:600,a:'left'});for(let i=0;i<3;i++){g.fillStyle=PAYS[k][1];g.beginPath();g.arc(815+i*26,58-8*Math.max(0,Math.sin(t*9-i*.8)),8,0,7);g.fill()}},t1];
const notif=(t0,date,s,c,n=1)=>[t0,178+(n-1)*54,t=>{const k=clamp((t-t0)/.5),sh=Math.sin(t*70)*9*(1-k);box(10+sh,8,920,158+(n-1)*54,24,c,false);g.fillStyle='rgba(255,255,255,.18)';rr(34+sh,28,Math.max(230,date.length*24+44),56,28);g.fill();txt(date,56+sh,57,38,'#fff',{w:800,a:'left'});txtLignes(s,36+sh,90,51,880,'#fff',{w:800,a:'left',haut:1})}];
const sys=(t0,s,s2)=>[t0,s2?124:80,t=>{g.fillStyle='rgba(20,30,40,.78)';rr(60,8,820,s2?108:62,30);g.fill();txtFit(s,470,40,36,780,'#fff',{w:700});if(s2)txtFit(s2,470,86,32,780,GOLD,{w:600})}];
let CHAT;function chat(){const p=(i,f)=>part('s'+i,f);return[
 [-9,86,t=>{g.fillStyle='rgba(20,30,40,.78)';rr(220,10,500,60,30);g.fill();txt('ÉTÉ 1914',470,42,38,'#fff',{w:800})}],
 sys(p(1,.45),'Le groupe « EUROPE 1914 » est créé'),
 ecrit(p(2,.05),S0('s3')+.1,'FR'),ecrit(p(2,.32),S0('s4'),'AL'),ecrit(p(2,.58),S0('s5')-.2,'AH'),
 msg(S0('s3')+.1,'FR','Je veux récupérer l’Alsace-Lorraine !',{w:830}),
 [p(3,.25),500,t=>{g.save();rr(100,8,830,480,26);g.clip();g.fillStyle='#2b5570';g.fillRect(100,8,830,480);const v={lon:5.2,lat:48.3,k:46,x:515,y:250};terres(v,'#a59f80');const a=ease((t-p(3,.35))/.5);g.globalAlpha=a*(.75+.25*Math.sin(t*6));zone(v,ALSLOR,'#e0492f');g.globalAlpha=1;
   txt('FRANCE',360,250,44,'#fff',{w:800,stroke:'#39443f',sw:10});txt('ALLEMAGNE',760,170,40,'#fff',{w:800,stroke:'#39443f',sw:10});if(a>0){g.globalAlpha=a;const[x,y]=pt(v,7.2,48.3);txt('ALSACE-LORRAINE',x+20,y+80,42,GOLD,{w:800,stroke:'#241a10',sw:12});g.globalAlpha=1}
   pop(t,p(3,.7),245,430,()=>{box(-120,-40,240,80,14,GOLD,false);txt('1871',0,2,60,'#1d160c',{w:800})});txt('carte simplifiée',800,462,28,'#fff',{w:500});g.restore()}],
 [S0('s4'),330,t=>{[['COLONIES',10,'#2f6b57',.05],['ARMEMENTS',480,'#6b3a2f',.52]].forEach(([n,x,c,f],i)=>pop(t,p(4,f),x+225,160,()=>{box(-220,-145,440,290,26,c,false);
   if(i){for(let j=0;j<3;j++)miniShell(-90+j*90,-10,.95+j*.18)}else{g.fillStyle='#7fc2d9';g.beginPath();g.arc(0,-40,82,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=5;for(const r of[1,.45]){g.beginPath();g.ellipse(0,-40,82*r,82,0,0,7);g.stroke()}g.beginPath();g.moveTo(-82,-40);g.lineTo(82,-40);g.stroke();for(const[a,b]of[[-30,-70],[35,-15],[15,-85]]){g.fillStyle=RED;g.beginPath();g.arc(a,b,13,0,7);g.fill()}}
   txtFit(i?'COURSE AUX ARMEMENTS':n,0,108,46,410,'#fff',{w:800})}))}],
 [S0('s5'),590,t=>{const lien=ease((t-S0('s6'))/.8);[['TRIPLE ENTENTE',10,['FR','UK','RU'],'#24507a',[.22,.32,.44],.18],['TRIPLE ALLIANCE',480,['AL','AH','IT'],'#7a4424',[.66,.76,.9],.58]].forEach(([n,x,L,c,f,f0])=>pop(t,p(5,f0),x+225,290,()=>{box(-220,-280,440,560,26,c,false);txtFit(n,0,-235,48,400,GOLD,{w:800});
   if(lien>0){g.strokeStyle='#ffe08a';g.lineWidth=12;g.globalAlpha=lien;g.beginPath();g.moveTo(-150,-130);g.lineTo(-150,-130+300*lien);g.stroke();g.globalAlpha=1}
   L.forEach((k,i)=>{if(t<p(5,f[i]))return;const y=-130+i*150;rond(k,-150,y,48);txtFit(PAYS[k][0],-84,y+2,46,286,'#fff',{w:700,a:'left'})})}))}],
 msg(p(6,.05),'RU','Si on touche à l’un de nous…',{w:700}),msg(p(6,.42),'AH','… tout le monde s’en mêle.',{w:700}),
 notif(S0('s7'),'28 JUIN · SARAJEVO','L’héritier d’Autriche-Hongrie est assassiné',RED,2),
 msg(p(8,.1),'AL','Autriche-Hongrie, je te soutiens.',{w:790}),
 [S0('s9'),330,t=>{box(10,8,920,312,24,'#3a2f52',false);txt('23 JUILLET',36,52,42,GOLD,{w:800,a:'left'});txt('ULTIMATUM À LA SERBIE',36,116,62,'#fff',{w:800,a:'left'});const q=clamp((t-p(9,.55))/1.9),h=Math.round(48*(1-q));g.fillStyle='rgba(255,255,255,.16)';rr(36,180,600,46,23);g.fill();g.fillStyle=q>.7?'#ff7a4d':GOLD;rr(36,180,Math.max(46,600*(1-q)),46,23);g.fill();txt('temps pour répondre',36,268,38,'#fff',{w:600,a:'left'});txt(h+' h',790,215,130,q>.7?'#ff8a62':'#fff',{w:800})}],
 [S0('s10'),410,t=>{box(10,8,920,392,24,'#fff',false);txt('25 JUILLET',36,50,40,RED,{w:800,a:'left'});txt('Réponse de la Serbie',300,50,42,INK,{w:800,a:'left'});for(let i=0;i<5;i++){const y=120+i*58;g.fillStyle='#d9d5c8';rr(120,y-13,[600,520,650,560,480][i],26,13);g.fill();if(t>p(10,.12+i*.09)){txt(i==4?'✗':'✓',70,y,54,i==4?'#d0342c':'#2f9a4c',{w:800,f:'Segoe UI Symbol'})}}if(t>p(10,.55))pop(t,p(10,.6),760,335,()=>{g.strokeStyle=RED;g.lineWidth=8;g.fillStyle='#fff';rr(-150,-42,300,84,10);g.fill();g.stroke();txt('PAS ASSEZ',0,2,50,RED,{w:800})},-.08)}],
 notif(S0('s11'),'28 JUILLET','L’Autriche-Hongrie déclare la guerre à la Serbie',RED,2),
 notif(S0('s12'),'30 JUILLET','La Russie mobilise son armée','#2f7a4b'),
 notif(p(13,.02),'1er AOÛT','L’Allemagne déclare la guerre à la Russie',RED,2),
 notif(p(13,.62),'3 AOÛT','L’Allemagne déclare la guerre à la France',RED,2),
 msg(p(14,.3),'BE','Mais… je suis neutre !',{w:600}),
 notif(p(14,.72),'4 AOÛT','Le Royaume-Uni entre en guerre',RED),
 sys(p(15,.05),'Italie a mis le groupe en silencieux','Elle rejoint l’Entente en 1915'),
 [S0('s16')-.1,330,t=>{box(10,8,920,312,24,'#14161c',false);txt('28 juillet → 4 août',470,75,60,'#fff',{w:800});const n=Math.max(1,Math.ceil(7*clamp((t-S0('s16'))/1.2)));txt(n+(n>1?' jours':' jour'),470,205,170,GOLD,{w:800})}]
]}
function scChat(t){if(!CHAT)CHAT=chat();ciel('#1c2430','#2c3947');
 box(X0-28,130,X1-X0+56,YB-130+26,46,'#0b0d11');g.fillStyle='#dfe3dc';rr(X0-8,150,X1-X0+16,YB-150+8,32);g.fill();
 g.save();rr(X0-8,150,X1-X0+16,YB-150+8,32);g.clip();
 let tot=0;const Y=CHAT.map(([t0,h,,t1])=>{const a=ease((t-t0)/.35)*(t1?1-ease((t-t1)/.25):1),y=tot;tot+=(h+12)*a;return[y,a]});
 const off=Math.min(YT+14,YB-14-tot);
 CHAT.forEach(([t0,h,f],i)=>{const[y,a]=Y[i];if(a<=0||off+y>YB||off+y+h<YT-10)return;g.save();g.globalAlpha=clamp(a*1.3);g.translate(X0,off+y);f(t);g.restore()});
 g.fillStyle='#24303d';g.fillRect(X0-8,150,X1-X0+16,YT-150);['FR','UK','RU','AL','AH','IT'].forEach((k,i)=>rond(k,X0+50+(i%3)*50,208+Math.floor(i/3)*56,27));
 txt('EUROPE 1914',X0+220,205,66,'#fff',{w:800,a:'left'});txt('Conversation imaginaire',X0+222,272,40,GOLD,{w:600,a:'left'});g.restore();const o=1-ease((t-S0('s2')+.1)/.25);if(o>0){g.save();g.globalAlpha=o;pop(t,.05,W/2,800,()=>{txt('ÉTÉ 1914',0,-90,190,GOLD,{f:'Impact',stroke:'#14181f',sw:26});txtFit('UN GROUPE DE MESSAGES ?',0,85,110,880,'#fff',{f:'Impact',stroke:'#14181f',sw:22})},-.03);g.restore()}}
function scMonde(t){ciel('#12233a','#1c3a55');const s=S0('s17'),z=ease((t-s)/2.2),k=lerp(8.5,2.75,z),lo=lerp(8,12,z),la=lerp(48,12,z);
 for(const[a,b]of mondePts()){const x=W/2+(a-lo)*k,y=780-(b-la)*k*1.5;if(x<-9||x>W+9||y<330||y>1230)continue;const d=Math.hypot(a-5,b-48),on=d<z*190-20;g.fillStyle=on?`rgba(255,${190-60*Math.sin(t*3+d/14)},90,.95)`:'rgba(160,190,205,.55)';g.beginPath();g.arc(x,y,k*1.3,0,7);g.fill()}
 titre(t,part('s17',.72),'GUERRE MONDIALE',400,150);etiquette(t,part('s17',.3),'+ d’un million d’hommes recrutés dans les colonies',W/2,1180,900,50)}
function scAllumette(t){g.fillStyle='#0c0a0a';g.fillRect(0,0,W,H);const s=S0('s18'),f=S0('s18'),e=part('s18',.55);const l=clamp((t-f)/.25),feu=ease((t-e)/1.2);
 const r=g.createRadialGradient(W/2,650,20,W/2,700,300+700*l+300*feu);r.addColorStop(0,`rgba(255,170,60,${.55*l})`);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,W,H);
 if(feu>0)for(let i=0;i<34;i++){const x=(i*37%34)*33-10,h=(260+((i*97)%210))*feu*(1+.16*Math.sin(t*7+i*1.9)),w=62+(i%4)*14,y=1290;for(const[u,c]of[[1,'rgba(214,66,18,.55)'],[.68,'rgba(255,140,30,.6)'],[.38,'rgba(255,226,120,.75)']]){g.fillStyle=c;g.beginPath();g.moveTo(x+Math.sin(t*5+i)*26*u,y-h*u);g.bezierCurveTo(x+w*u*.4,y-h*u*.55,x+w*u,y-h*u*.3,x+w*u*.7,y+30);g.lineTo(x+w*u*.7,H);g.lineTo(x-w*u*.7,H);g.lineTo(x-w*u*.7,y+30);g.bezierCurveTo(x-w*u,y-h*u*.3,x-w*u*.4,y-h*u*.55,x+Math.sin(t*5+i)*26*u,y-h*u);g.fill()}}
 {const l=g.createLinearGradient(0,1230,0,1560);l.addColorStop(0,'rgba(40,10,4,0)');l.addColorStop(1,'rgba(28,8,4,1)');g.globalAlpha=feu;g.fillStyle=l;g.fillRect(0,1230,W,H);g.globalAlpha=1}
 g.save();g.translate(W/2,700);g.rotate(.12);g.fillStyle='#d9b27a';rr(-14,0,28,380,6);g.fill();g.fillStyle=l?'#3a2a22':'#b3281c';g.beginPath();g.ellipse(0,-6,25,38,0,0,7);g.fill();g.restore();
 if(l){const u=1+.08*Math.sin(t*23);for(const[a,b,c]of[[62,150,'rgba(255,130,30,.85)'],[42,105,'rgba(255,196,60,.95)'],[20,55,'#fff3c4']]){g.fillStyle=c;g.beginPath();g.moveTo(W/2,650-b*u*l);g.quadraticCurveTo(W/2+a*1.5,660,W/2,712);g.quadraticCurveTo(W/2-a*1.5,660,W/2,650-b*u*l);g.fill()}}
 titre(t,part('s18',.2),'L’ÉTINCELLE : L’ATTENTAT',380,110);titre(t,e,'RIVALITÉS + ALLIANCES',1080,110,GOLD)}
function drawEP(t){suite(t,[['s1',scChat],['s17',scMonde],['s18',scAllumette,'noir'],['s19',t=>tableau(t,S0('s19')-.3,[['28 juin 1914','Attentat de Sarajevo'],['28 juillet','L’Autriche-Hongrie déclare la guerre à la Serbie'],['1er au 4 août','Allemagne, Russie, France et Royaume-Uni entrent en guerre'],['Causes','Rivalités, course aux armements, alliances']],{q:'Verdun, 1916 : combien de temps ?',tq:part('s19',.1)})]])}
