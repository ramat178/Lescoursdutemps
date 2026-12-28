/* Video 1 : une pelle, un obus, une cle -> la guerre totale. Utilise les outils de scene.html */
const RED='#a5281d',INK='#3b3226',PAPER='#efe6cf',GOLD='#FFD34D';
const S0=id=>seg(id).start,E0=id=>seg(id).end;
function part(id,f){const s=seg(id);return s.start+(s.end-s.start)*f}
function box(x,y,w,h,r,fill,sh=true){g.save();if(sh){g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=34;g.shadowOffsetY=14}g.fillStyle=fill;rr(x,y,w,h,r);g.fill();g.restore()}
function pop(t,t0,x,y,fn,rot=0,d=.4){if(t<t0)return;const a=back((t-t0)/d);g.save();g.translate(x,y);g.rotate(rot);const s=lerp(.55,1,a);g.scale(s,s);g.globalAlpha*=clamp((t-t0)/.12);fn();g.restore()}
function deskBg(t){if(!desk)makeDesk();g.drawImage(desk,0,0,W,H);const lx=W/2+Math.sin(t*.7)*60,v=g.createRadialGradient(lx,800,180,lx,820,1080);v.addColorStop(0,'rgba(255,214,140,.30)');v.addColorStop(.45,'rgba(60,35,15,.12)');v.addColorStop(1,'rgba(5,4,8,.8)');g.fillStyle=v;g.fillRect(0,0,W,H)}
function vign(a=.6){const v=g.createRadialGradient(W/2,820,420,W/2,860,1230);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,`rgba(0,0,0,${a})`);g.fillStyle=v;g.fillRect(0,0,W,H)}

/* objets */
function pelle(){g.rotate(.5);g.fillStyle='rgba(0,0,0,.35)';rr(6,-222,30,280,10);g.fill();
 let b=g.createLinearGradient(-15,0,15,0);b.addColorStop(0,'#6b4322');b.addColorStop(.4,'#c08a4e');b.addColorStop(1,'#5a3719');g.fillStyle=b;rr(-14,-225,28,290,10);g.fill();
 g.lineWidth=20;g.strokeStyle='#7d5129';g.beginPath();g.moveTo(-14,-205);g.lineTo(-48,-245);g.lineTo(48,-245);g.lineTo(14,-205);g.stroke();
 b=g.createLinearGradient(-75,0,75,0);b.addColorStop(0,'#4b5257');b.addColorStop(.4,'#b5bdc2');b.addColorStop(1,'#4a5156');g.fillStyle=b;g.beginPath();g.moveTo(-72,50);g.lineTo(72,50);g.lineTo(68,150);g.quadraticCurveTo(45,215,0,235);g.quadraticCurveTo(-45,215,-68,150);g.closePath();g.fill();
 g.fillStyle='#6e767b';rr(-19,30,38,85,10);g.fill();g.fillStyle='rgba(92,62,34,.75)';g.beginPath();g.moveTo(-66,160);g.quadraticCurveTo(-20,140,10,172);g.quadraticCurveTo(40,150,66,160);g.quadraticCurveTo(45,215,0,235);g.quadraticCurveTo(-45,215,-66,160);g.fill()}
function cle(){g.rotate(-.55);for(const[dx,dy,c1,c2]of[[10,14,'rgba(0,0,0,.35)','rgba(0,0,0,.35)'],[0,0,'#7a6a4c','#b9a57c']]){g.save();g.translate(dx,dy);g.strokeStyle=c1;g.lineWidth=34;g.beginPath();g.arc(-150,0,62,0,7);g.stroke();g.strokeStyle=c2;g.lineWidth=16;g.beginPath();g.arc(-150,0,62,0,7);g.stroke();
 g.fillStyle=c1;rr(-86,-15,290,30,8);g.fill();g.fillStyle=c2;rr(-86,-9,290,13,6);g.fill();g.fillStyle=c1;g.fillRect(118,10,26,66);g.fillRect(162,10,32,84);g.fillRect(144,46,12,22);rr(-92,-24,26,48,6);g.fill();g.restore()}}

function objCard(t,t0,num,draw,label){pop(t,t0,W/2,800,()=>{box(-330,-410,660,820,12,PAPER);g.fillStyle='#d3c5a1';g.fillRect(-290,-280,580,520);
  g.fillStyle=RED;rr(-140,-384,280,80,8);g.fill();txt(`OBJET ${num}`,0,-342,48,'#fff',{w:800});g.save();g.translate(0,-20);g.scale(.98,.98);draw(t);g.restore();txt(label,0,322,96,INK,{w:800,f:'Impact'})},[-.04,.03,-.02][num-1])}

/* frise */
const yr=y=>130+(y-1914)/5*820;
function frise(t){
 const K=[[S0('i3'),1914.62],[S0('p2'),1914.92],[S0('p3'),1916.15],[E0('p3'),1916.96],[S0('o2'),1917],[S0('k1')+1.2,1915.3],[S0('r1')+1.4,1917.17],[E0('r1')-.8,1917.85],[S0('a1')+.5,1918.86]];
 const a=ease((t-S0('i3'))/.4)*(1-ease((t-S0('f1'))/.3));if(a<=0)return;
 let v=K[0][1];for(let i=0;i<K.length;i++){if(t>=K[i][0]){const p=i?K[i-1][1]:K[0][1];v=lerp(p,K[i][1],ease((t-K[i][0])/.8))}}
 if(t>=S0('p3')&&t<E0('p3'))v=lerp(1916.14,1916.96,clamp((t-S0('p3')-.5)/3.6));
 g.save();g.globalAlpha=a;g.fillStyle='rgba(12,14,20,.82)';rr(70,150,940,150,24);g.fill();
 const Z=[[1914.6,1914.88,'#5fa8d3'],[1914.88,1918.22,'#c9783a'],[1918.22,1918.87,'#5fa8d3']];for(const z of Z){g.fillStyle=z[2];g.fillRect(yr(z[0]),204,yr(z[1])-yr(z[0]),20)}
 for(let y=1914;y<=1919;y++){g.fillStyle='rgba(255,255,255,.6)';g.fillRect(yr(y)-1.5,198,3,32);if(y<1919)txt(String(y),(yr(y)+yr(y+1))/2,258,34,'#fff',{w:700})}
 txt('MOUVEMENT',yr(1914.62)+4,180,20,'#9fd0ee',{w:700});txt('GUERRE DE TRANCHÉES',yr(1916.6),180,24,'#f0b27f',{w:700});txt('MOUVEMENT',yr(1918.6)-2,180,20,'#9fd0ee',{w:700});
 const x=yr(v);g.fillStyle=GOLD;g.beginPath();g.arc(x,214,17,0,7);g.fill();g.strokeStyle='#14161c';g.lineWidth=5;g.stroke();g.restore()
}

/* scenes */
function scIntro(t){deskBg(t);const O=[[pelle,240,-.06],[shell,540,.03],[cle,840,.05]],f=[0,.36,.68];
 O.forEach(([d,x,r],i)=>pop(t,part('i1',f[i])-.05,x,640,()=>{box(-150,-215,300,430,10,PAPER);g.fillStyle='#d3c5a1';g.fillRect(-128,-190,256,300);g.save();g.translate(0,-40);g.scale(.5,.5);d(t);g.restore();txt(['PELLE','OBUS','CLÉ'][i],0,162,58,INK,{f:'Impact'})},r));
 pop(t,S0('i2'),W/2,1020,()=>{txt('LE POINT COMMUN ?',0,0,118,GOLD,{f:'Impact',stroke:'#1a100a',sw:22})},-.02)}
function scEurope(t){const b=g.createLinearGradient(0,0,0,H);b.addColorStop(0,'#1d2b3d');b.addColorStop(1,'#0d131c');g.fillStyle=b;g.fillRect(0,0,W,H);
 g.strokeStyle='rgba(255,255,255,.05)';g.lineWidth=2;for(let i=0;i<24;i++){g.beginPath();g.moveTo(0,i*90+(t*12)%90);g.lineTo(W,i*90-120+(t*12)%90);g.stroke()}
 const s=S0('i4');if(t<s-.15){const m=part('i3',.60);
  pop(t,S0('i3'),W/2,430,()=>{txt('SARAJEVO',0,0,170,'#fff',{f:'Impact',stroke:'#0a0d13',sw:24});txt('28 juin 1914 : un assassinat',0,125,50,GOLD,{w:700})},-.015);
  ['Autriche-Hongrie','Serbie','Russie','Allemagne','France','Royaume-Uni'].forEach((n,i)=>{const k=clamp((t-m-i*.22)/.4),a=(i<5?1.08:1.36)*k*k,x=150+i*132;g.save();g.translate(x+58,1160);g.rotate(a);g.fillStyle='rgba(0,0,0,.35)';rr(-50,-430,76,430,10);g.fill();g.fillStyle=i==0||i==3?'#8d3a2c':'#2f6ea8';rr(-58,-436,76,436,10);g.fill();g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=3;g.stroke();g.translate(-20,-218);g.rotate(-Math.PI/2);txt(n,0,2,42,'#fff',{w:800});g.restore()});
  g.fillStyle='#2c3a4d';g.fillRect(0,1160,W,14);return}
 const A=[['France',.13],['Royaume-Uni',.24],['Russie',.41]],B=[['Allemagne',.64],['Autriche-Hongrie',.80]];
 const col=(x,ti,tt,c,L)=>{pop(t,tt,x,480,()=>{box(-230,-62,460,124,16,c);txt(ti,0,2,52,'#fff',{w:800})});L.forEach(([n,f],i)=>pop(t,part('i4',f),x,660+i*150,()=>{box(-220,-58,440,116,14,PAPER);txt(n,0,2,n.length>13?48:56,INK,{w:800})},(i%2?1:-1)*.015))};
 col(280,'ALLIÉS',s,'#2f6ea8',A);col(800,'EMPIRES',part('i4',.52),'#8d3a2c',B);
 pop(t,part('i4',.52),W/2,480,()=>txt('VS',0,0,70,GOLD,{f:'Impact',stroke:'#0a0d13',sw:12}));
 const o=ease((t-part('i4',.93))/.3);if(o>0){g.save();g.globalAlpha=o;txt('D’autres pays les rejoindront ensuite.',W/2,1150,36,'rgba(255,255,255,.8)',{w:500});g.restore()}}
let tr;function trenchBg(){const o=document.createElement('canvas');o.width=W+200;o.height=H;const c=o.getContext('2d'),r=rng(21);
 let b=c.createLinearGradient(0,0,0,900);b.addColorStop(0,'#5a5f63');b.addColorStop(1,'#c2a679');c.fillStyle=b;c.fillRect(0,0,W+200,H);
 for(let i=0;i<26;i++){c.fillStyle=`rgba(60,58,56,${.05+r()*.1})`;c.beginPath();c.ellipse(r()*1280,300+r()*330,120+r()*200,30+r()*50,0,0,7);c.fill()}
 c.fillStyle='#6d5d45';c.beginPath();c.moveTo(0,800);for(let x=0;x<=1280;x+=20)c.lineTo(x,770+18*Math.sin(x/90)+r()*10);c.lineTo(1280,H);c.lineTo(0,H);c.fill();
 for(const x of[90,330,1010,1200]){c.fillStyle='#2d2720';c.beginPath();c.moveTo(x-9,785);c.lineTo(x-4,560+r()*70);c.lineTo(x+6,590);c.lineTo(x+11,785);c.fill();c.strokeStyle='#2d2720';c.lineWidth=5;c.beginPath();c.moveTo(x,650);c.lineTo(x+36,610);c.stroke()}
 c.strokeStyle='#2a251e';c.lineWidth=4;for(let k=0;k<2;k++){c.beginPath();for(let x=0;x<1280;x+=4)c.lineTo(x,738-k*26+13*Math.sin(x/11+k));c.stroke()}
 c.fillStyle='#4b3b28';c.beginPath();c.moveTo(0,840);for(let x=0;x<=1280;x+=20)c.lineTo(x,832+r()*12);c.lineTo(1280,H);c.lineTo(0,H);c.fill();
 c.fillStyle='#2b2118';c.fillRect(0,900,1280,330);for(let i=0;i<19;i++){c.fillStyle=i%2?'#6b4d2e':'#5d4327';c.fillRect(i*70,905,64,325)}c.fillStyle='#453019';c.fillRect(0,980,1280,14);c.fillRect(0,1130,1280,14);
 c.fillStyle='#8a6a40';c.fillRect(0,1230,1280,30);for(let x=0;x<1280;x+=54){c.fillStyle='#5b4326';c.fillRect(x,1230,7,30)}c.fillStyle='#33271a';c.fillRect(0,1260,1280,H);
 for(let row=0;row<2;row++)for(let x=-40;x<1290;x+=92){c.fillStyle=['#a08f69','#94835e','#ab9a74'][Math.floor(r()*3)];c.beginPath();c.roundRect(x+row*46,832+row*36,88,40,18);c.fill();c.strokeStyle='rgba(50,40,22,.45)';c.lineWidth=3;c.stroke()}
 tr=o}
function helmet(x,y,s,c='#4d6a80'){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#20262c';rr(-64,56,128,190,40);g.fill();g.fillStyle='#8d6e55';g.beginPath();g.arc(0,20,40,0,7);g.fill();g.fillStyle=c;g.beginPath();g.ellipse(0,4,70,17,0,0,7);g.fill();g.beginPath();g.arc(0,0,52,Math.PI,0);g.fill();g.fillRect(-7,-62,14,46);g.restore()}
function scTrench(t,verdun){if(!tr)trenchBg();const t0=S0(verdun?'p3':'p2'),k=t-t0;const shk=verdun?Math.sin(t*50)*5*Math.max(0,1-((t*1.1)%1)*3):0;g.drawImage(tr,-20-k*10+shk,shk);
 if(verdun){g.fillStyle='rgba(40,18,8,.38)';g.fillRect(0,0,W,H);for(let i=0;i<9;i++){const p=(t*1.1-i*.29);const n=Math.floor(p),q=p-n;if(q<0||n<0)continue;const r=rng(n*13+i),x=60+r()*960,y=640+r()*110;if(i%3)continue;g.fillStyle=`rgba(255,${190-q*120},90,${(1-q)*.85})`;g.beginPath();g.arc(x,y,30+q*110,0,7);g.fill();g.fillStyle=`rgba(50,42,36,${(1-q)*.6})`;g.beginPath();g.arc(x+20,y-60*q,40+q*130,0,7);g.fill()}
  for(let i=0;i<4;i++)helmet(150+i*260,985+8*Math.sin(t*2+i*1.7),1.05)}
 else for(let j=0;j<3;j++)for(let i=0;i<12;i++){const p=(t*.9+j*.33)%1,r=rng(j*40+i),x=210+j*330+(r()-.5)*70+p*(60+r()*140),y=930-Math.sin(p*3.14)*(240+r()*120);g.fillStyle=`rgba(86,62,36,${1-p*.7})`;g.beginPath();g.arc(x,y,7+r()*13,0,7);g.fill()}
 vign(.55);
 if(!verdun){pop(t,part('p2',.02),W/2,430,()=>{txt('LES TRANCHÉES',0,0,136,'#fff',{f:'Impact',stroke:'#17110a',sw:24})},-.02);
  pop(t,part('p2',.52),W/2,600,()=>{box(-300,-55,600,110,16,GOLD);txt('plus de 3 ans',0,2,70,'#1d160c',{w:800})},.015)}
 else{pop(t,t0,W/2,410,()=>txt('VERDUN 1916',0,0,160,'#fff',{f:'Impact',stroke:'#17110a',sw:24}),-.02);
  pop(t,part('p3',.28),W/2,565,()=>{box(-200,-52,400,104,16,GOLD);txt('10 mois',0,2,70,'#1d160c',{w:800})});
  pop(t,part('p3',.46),W/2,745,()=>{box(-420,-102,840,204,16,PAPER);txt('environ 700 000',0,-32,96,RED,{w:800});txt('tués, blessés ou disparus',0,52,50,INK,{w:700})})}}
function woman(x,y,i,t){g.save();g.translate(x,y);const a=Math.sin(t*3+i*2)*.18;g.fillStyle='#2b2f38';g.beginPath();g.moveTo(-58,250);g.lineTo(-46,95);g.quadraticCurveTo(0,62,46,95);g.lineTo(58,250);g.fill();g.fillStyle='#d9cdb2';g.beginPath();g.moveTo(-30,250);g.lineTo(-24,112);g.lineTo(24,112);g.lineTo(30,250);g.fill();
 g.fillStyle='#c99b7a';rr(-11,52,22,34,8);g.fill();g.beginPath();g.arc(0,28,35,0,7);g.fill();g.fillStyle=['#4a2f1d','#2c2018','#6d4526'][i%3];g.beginPath();g.arc(0,17,38,Math.PI*.98,.06);g.fill();g.beginPath();g.arc(0,-24,19,0,7);g.fill();
 g.strokeStyle='#2b2f38';g.lineWidth=24;g.lineCap='round';g.beginPath();g.moveTo(40,108);g.lineTo(72,170+a*60);g.lineTo(34,218+a*70);g.stroke();g.beginPath();g.moveTo(-40,108);g.lineTo(-70,172-a*60);g.lineTo(-28,220-a*50);g.stroke();g.restore()}
function miniShell(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#c8963a';g.fillRect(-26,-20,52,92);g.fillStyle='#f0cf78';g.fillRect(-14,-20,10,92);g.fillStyle='#59636a';g.beginPath();g.moveTo(-26,-20);g.quadraticCurveTo(-24,-82,0,-108);g.quadraticCurveTo(24,-82,26,-20);g.fill();g.restore()}
function scUsine(t){const b=g.createLinearGradient(0,0,0,H);b.addColorStop(0,'#4c5a63');b.addColorStop(.6,'#2f373d');b.addColorStop(1,'#15191c');g.fillStyle=b;g.fillRect(0,0,W,H);
 for(let i=0;i<4;i++){g.fillStyle='#f2dfa8';g.globalAlpha=.75;g.fillRect(60+i*250,400,210,250);g.globalAlpha=1;g.fillStyle='#2a3238';for(let k=1;k<3;k++)g.fillRect(60+i*250+k*70-4,400,8,250);g.fillRect(60+i*250,520,210,8)}
 g.save();g.globalAlpha=.10;g.fillStyle='#ffe9b0';for(let i=0;i<4;i++){g.beginPath();g.moveTo(60+i*250,650);g.lineTo(270+i*250,650);g.lineTo(400+i*250,1300);g.lineTo(90+i*250,1300);g.fill()}g.restore();
 for(let i=0;i<4;i++)woman(150+i*262,790,i,t);
 g.fillStyle='#5b4630';g.fillRect(0,1010,W,50);g.fillStyle='#3e2f20';g.fillRect(0,1060,W,26);
 g.fillStyle='#22262a';g.fillRect(0,1180,W,34);for(let i=0;i<14;i++){g.save();g.translate(((i*90+t*150)%1260)-60,1197);g.rotate(t*3);g.fillStyle='#737c82';g.beginPath();g.arc(0,0,13,0,7);g.fill();g.fillStyle='#22262a';g.fillRect(-2,-13,4,26);g.restore()}
 for(let i=0;i<9;i++)miniShell(((i*140+t*150)%1260)-60,1108,1);
 vign(.6);pop(t,part('o2',.0),W/2,410,()=>txt("L'ARRIÈRE",0,0,150,'#fff',{f:'Impact',stroke:'#0e1113',sw:24}),-.02);
 pop(t,part('o2',.34),W/2,570,()=>{box(-430,-58,860,116,16,GOLD);txt('des centaines de milliers de femmes',0,2,50,'#1d160c',{w:800})},.012)}
function scJournal(t){deskBg(t);const c=part('o3',.42);
 pop(t,S0('o3'),300,720,()=>{box(-220,-330,440,660,6,'#e9d9ae');g.fillStyle='#24507a';g.fillRect(-196,-306,392,170);txt('EMPRUNT',0,-240,82,'#fff',{f:'Impact'});txt('NATIONAL',0,-170,48,GOLD,{f:'Impact'});
  for(let i=0;i<5;i++){const p=clamp((t-S0('o3')-.3-i*.16)/.35);if(p<=0)continue;g.fillStyle='#8d6a22';g.beginPath();g.ellipse(0,212-i*36-(1-p)*260,92,30,0,0,7);g.fill();g.fillStyle='#e6bf58';g.beginPath();g.ellipse(0,202-i*36-(1-p)*260,92,30,0,0,7);g.fill()}
  txt('Versez votre or',0,284,42,INK,{w:700})},-.05);
 pop(t,c,775,740,()=>{box(-240,-340,480,680,4,'#e8e3d3');txt('LE JOURNAL',0,-285,56,'#1d1a15',{f:'Georgia'});g.fillStyle='#1d1a15';g.fillRect(-210,-240,420,5);
  for(let i=0;i<17;i++)for(let k=0;k<2;k++){g.fillStyle='rgba(40,35,28,.42)';g.fillRect(-210+k*216,-210+i*30,i%5==4?130:200,12)}
  [[-210,-215,200,150],[6,-60,200,190],[-210,120,200,120]].forEach(([x,y,w,h],i)=>{const p=ease((t-c-.4-i*.28)/.25);g.fillStyle='#14120f';g.fillRect(x-4,y,(w+8)*p,h)});
  pop(t,c+1.3,0,20,()=>{g.strokeStyle=RED;g.lineWidth=12;g.fillStyle='rgba(239,230,207,.94)';rr(-205,-62,410,124,8);g.fill();g.stroke();txt('CENSURÉ',0,4,98,RED,{f:'Impact'})},-.2,.2)},.04)}
function scArm(t){const s=S0('k2'),b=g.createLinearGradient(0,0,0,H);b.addColorStop(0,'#14161d');b.addColorStop(.6,'#2a2524');b.addColorStop(1,'#0c0b0c');g.fillStyle=b;g.fillRect(0,0,W,H);
 /* une maison vide, la porte ouverte, la cle restee au sol */
 const z=1+.012*(t-s);g.save();g.translate(W/2,900);g.scale(z,z);g.translate(-W/2,-900);
 g.fillStyle='#1c1a1b';g.fillRect(250,640,580,520);g.beginPath();g.moveTo(215,650);g.lineTo(540,520);g.lineTo(865,650);g.fill();g.fillStyle='#0d0c0e';g.fillRect(320,770,110,130);g.fillRect(650,770,110,130);
 const l=g.createLinearGradient(0,840,0,1160);l.addColorStop(0,'#e0b36a');l.addColorStop(1,'#a8743a');g.fillStyle=l;g.fillRect(478,840,124,320);g.fillStyle='rgba(224,170,95,.16)';g.beginPath();g.moveTo(478,1160);g.lineTo(602,1160);g.lineTo(760,1290);g.lineTo(320,1290);g.fill();g.fillStyle='#332a24';g.beginPath();g.moveTo(602,840);g.lineTo(676,866);g.lineTo(676,1190);g.lineTo(602,1160);g.fill();
 g.save();g.translate(540,1220);g.scale(.3,.18);cle();g.restore();g.restore();vign(.7);
 const f=(t0,fn)=>{const a=ease((t-t0)/.7);if(a>0){g.save();g.globalAlpha=a;fn();g.restore()}};
 f(s,()=>{txt('1915',W/2,385,130,'#fff',{f:'Impact'});txt('Empire ottoman',W/2,480,46,'rgba(255,255,255,.75)',{w:600})});
 f(part('k2',.36),()=>txt('Génocide des Arméniens',W/2,570,72,'#f1d9a6',{w:800}));
 f(part('k2',.70),()=>{g.fillStyle='rgba(10,10,13,.8)';rr(150,672,780,140,14);g.fill();txt('des centaines de milliers de morts',W/2,720,44,'#fff',{w:700});txt('au moins 664 000, peut-être 1,2 million',W/2,775,32,'rgba(255,255,255,.75)',{w:500})})}
function scRussie(t){const b=g.createLinearGradient(0,0,0,H);b.addColorStop(0,'#5c1512');b.addColorStop(1,'#1c0706');g.fillStyle=b;g.fillRect(0,0,W,H);g.save();g.translate(W/2,820);for(let i=0;i<16;i++){g.rotate(Math.PI/8);g.fillStyle='rgba(255,170,90,.06)';g.beginPath();g.moveTo(0,0);g.lineTo(-130,-1500);g.lineTo(130,-1500);g.fill()}g.restore();
 pop(t,part('r1',.30)-.2,W/2,430,()=>{txt('RUSSIE 1917',0,0,165,'#fff',{f:'Impact',stroke:'#1c0706',sw:24})},-.02);
 if(t<part('r1',.30)-.2)pop(t,S0('r1'),W/2,430,()=>txt('DES RÉGIMES TOMBENT',0,0,112,'#fff',{f:'Impact',stroke:'#1c0706',sw:22}));
 const c=part('r1',.52),k=clamp((t-c)/.8);g.save();g.translate(W/2+k*150,740+k*k*330);g.rotate(k*1.7);g.scale(1.25,1.25);g.globalAlpha=1-clamp((k-.45)/.5);
 g.fillStyle='#e3b341';g.beginPath();g.moveTo(-130,60);g.lineTo(-150,-70);g.lineTo(-75,-5);g.lineTo(0,-115);g.lineTo(75,-5);g.lineTo(150,-70);g.lineTo(130,60);g.fill();g.fillStyle='#b98422';rr(-134,56,268,36,8);g.fill();for(const[x,y]of[[-150,-78],[0,-125],[150,-78]]){g.fillStyle='#fff2c4';g.beginPath();g.arc(x,y,15,0,7);g.fill()}g.restore();
 pop(t,c+.25,300,1000,()=>{box(-215,-85,430,170,14,PAPER);txt('FÉVRIER',0,-38,44,RED,{w:800});txt('le tsar est renversé',0,28,40,INK,{w:700})},-.02);
 pop(t,part('r1',.68),780,1000,()=>{box(-215,-85,430,170,14,PAPER);txt('OCTOBRE',0,-38,44,RED,{w:800});txt('Lénine au pouvoir',0,28,42,INK,{w:700})},.02);
 vign(.45);const o=ease((t-part('r1',.75))/.4);g.save();g.globalAlpha=o;txt('calendrier russe de l’époque',W/2,1130,30,'rgba(255,255,255,.75)',{w:500});g.restore()}
function scArmistice(t){const s=S0('a1'),b=g.createLinearGradient(0,0,0,H);b.addColorStop(0,'#8fb3c9');b.addColorStop(.7,'#e9dcc0');b.addColorStop(1,'#8b7a58');g.fillStyle=b;g.fillRect(0,0,W,H);
 for(let i=0;i<9;i++){g.fillStyle='rgba(255,255,255,.28)';g.beginPath();g.ellipse((i*170+t*14)%1300-100,360+((i*97)%260),150,34,0,0,7);g.fill()}
 g.save();g.translate(W/2,830);g.fillStyle='rgba(0,0,0,.2)';g.beginPath();g.arc(10,18,235,0,7);g.fill();g.fillStyle='#2b2620';g.beginPath();g.arc(0,0,232,0,7);g.fill();g.fillStyle='#f8f2e0';g.beginPath();g.arc(0,0,206,0,7);g.fill();
 for(let i=0;i<12;i++){g.save();g.rotate(i*Math.PI/6);g.fillStyle='#2b2620';g.fillRect(-5,-194,10,i%3?22:40);g.restore()}
 const m=lerp(10+48/60,11,ease((t-s)/1.4));g.lineCap='round';g.strokeStyle='#2b2620';for(const[an,l,w]of[[m/12,112,18],[m%1,164,11]]){g.lineWidth=w;g.beginPath();g.moveTo(0,0);const a=an*6.2832-1.5708;g.lineTo(Math.cos(a)*l,Math.sin(a)*l);g.stroke()}g.fillStyle=RED;g.beginPath();g.arc(0,0,16,0,7);g.fill();g.restore();
 pop(t,s,W/2,430,()=>txt('11 NOVEMBRE 1918',0,0,116,'#fff',{f:'Impact',stroke:'#2b2620',sw:24}),-.015);pop(t,part('a1',.52),W/2,1150,()=>{box(-250,-56,500,112,16,GOLD);txt('ARMISTICE',0,4,80,'#1d160c',{f:'Impact'})})}
function scPoints(t){g.fillStyle='#0d0f14';g.fillRect(0,0,W,H);const s=S0('a2'),n=Math.floor(850*ease((t-s)/2));g.fillStyle='#d8523f';for(let i=0;i<n;i++){const x=150+(i%30)*27,y=560+Math.floor(i/30)*19;g.beginPath();g.arc(x,y,6.4,0,7);g.fill()}
 pop(t,s,W/2,420,()=>{txt('+ de 8,5 millions',0,-30,112,'#fff',{w:800});txt('de soldats morts, tous pays réunis',0,62,46,'rgba(255,255,255,.85)',{w:600})});txt('1 point = 10 000 soldats',W/2,1222,38,GOLD,{w:700})}
function scTotale(t){deskBg(t);const L=['LES SOLDATS','LES USINES','LES FAMILLES'],D=[pelle,shell,cle],f=[0,.15,.30];
 L.forEach((l,i)=>pop(t,part('f1',f[i]),200+i*340,540,()=>{box(-155,-215,310,430,10,PAPER);g.fillStyle='#d3c5a1';g.fillRect(-132,-190,264,300);g.save();g.translate(0,-40);g.scale(.5,.5);D[i](t);g.restore();txt(l,0,162,42,INK,{w:800})},[-.05,.02,.05][i]));
 pop(t,part('f1',.76),W/2,980,()=>{g.fillStyle='rgba(239,230,207,.97)';rr(-450,-150,900,300,16);g.fill();g.strokeStyle=RED;g.lineWidth=15;rr(-426,-126,852,252,12);g.stroke();txt('GUERRE TOTALE',0,6,136,RED,{f:'Impact'})},-.05,.25)}
function scFin(t){deskBg(t);const s=S0('f2');pop(t,s-.3,W/2,700,()=>{box(-450,-480,900,960,14,PAPER);g.fillStyle=RED;rr(-450,-480,900,120,14);g.fill();txt('À RETENIR',0,-416,84,'#fff',{f:'Impact'});
  const q=t<E0('f2')-.2;const R=[['1914','début de la guerre'],['1915','génocide des Arméniens'],['1916','bataille de Verdun'],['????','révolution russe'],['1918','armistice, 11 novembre']];
  R.forEach(([a,b],i)=>{const y=-280+i*118;if(i==3){g.fillStyle='rgba(255,211,77,.55)';rr(-420,y-52,840,104,12);g.fill()}txt(a,-400,y,72,RED,{w:800,a:'left'});txt(b,-190,y,48,INK,{w:700,a:'left'})});
  g.fillStyle='#d3c5a1';g.fillRect(-400,302,800,4);txt('Guerre totale : toute la société',0,350,50,INK,{w:800});txt('est mobilisée ou touchée.',0,412,50,INK,{w:800})},-.012)}
function drawV1(t){
 const L=[['i1',scIntro],['i3',scEurope],['p1',t=>{deskBg(t);objCard(t,S0('p1')-.1,1,pelle,'LA PELLE');qm(t,'p1','p2')}],['p2',t=>scTrench(t,false)],['p3',t=>scTrench(t,true)],['o1',t=>{deskBg(t);objCard(t,S0('o1')-.1,2,shell,"L'OBUS");qm(t,'o1','o2')}],['o2',scUsine],['o3',scJournal],['k1',t=>{deskBg(t);objCard(t,S0('k1')-.1,3,cle,'LA CLÉ')}],['k2',scArm],['r1',scRussie],['a1',scArmistice],['a2',scPoints],['f1',scTotale],['f2',scFin]];
 const st=i=>i?S0(L[i][0])-.18:0;let i=0;while(i<L.length-1&&t>=st(i+1))i++;
 L[i][1](t);const k=(t-st(i))/.22;if(i&&k<1){g.save();g.globalAlpha=1;g.setTransform(1,0,0,1,0,0);g.fillStyle=`rgba(${L[i][0]=='k2'?'0,0,0':'255,244,220'},${(1-k)*.75})`;g.fillRect(0,0,W,H);g.restore()}
 frise(t);captions(t,1340);footer();
}
function qm(t,a,b){const s=E0(a)+.05,e=S0(b)-.2;if(t<s||t>e+.1)return;const u=1+.12*Math.abs(Math.sin((t-s)*5));g.save();g.translate(W/2,790);g.scale(u,u);txt('?',0,0,560,GOLD,{f:'Impact',stroke:'#1a100a',sw:30});g.restore()}
