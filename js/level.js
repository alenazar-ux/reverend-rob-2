'use strict';
// Alle Level. Maße in Metern. Ein Level besteht aus Abschnitten: [Länge, {d:Dinge, l:Löcher, w:Wellen, b:Beute, s:Dachstücke, ...}]
// Welle: [Auslöser x, 'a8r', ...]  Art a=Schlurfer b=Renner c=Brocken s=Spucker h=Hexe k=Kriecher; Abstand; r=rechts l=von hinten g=aus dem Boden f=springt aus dem Fenster o=steht oben auf dem Deck
const DING={
 kiste:{b:[[0,.96,.9]],hp:1,holz:1},fass_rot:{b:[[0,.62,.9]],hp:1,knall:1},fass_gift:{b:[[0,.62,.9]],hp:1,knall:2},fass:{b:[[0,.62,.9]]},sperre:{b:[[.05,2.05,.84]]},
 auto:{b:[[.1,4.6,.86],[1.55,3.35,1.4]]},van:{b:[[0,3.9,1.85],[3.9,5.1,1.02]]},muell:{b:[[0,2.1,1.2]]},container0:{b:[[0,6,1.85]]},container1:{b:[[0,6,1.85]]},container2:{b:[[0,6,1.85]]},
 stand:{b:[[-.1,3.35,1.78]],ew:1},geruest:{b:[[0,3.8,1.85]],ew:1},klotz:{b:[[0,2.1,1.2]]},kamin:{b:[[0,1.2,1.64]]},saeule:{b:[[0,4.4,.92]]},block:{b:[[.05,1.9,1.03]]},
 schrott:{b:[[.1,4.75,3.05]]},
 // Häuser zum Hochspringen: Decks sind von unten durchlässig; st = Tritte [Ding, x, Höhe der Unterkante, Kennung]
 klima:{b:[[0,1.15,.64]],ew:1,tritt:1},brett:{b:[[0,1.9,.09]],ew:1,tritt:1},holzstapel:{b:[[0,2.06,1.17]]},regal:{b:[[0,1.6,2.3]],ew:1,tritt:1},
 front1:{b:[[0,10,3.35],[-.1,10.1,6.82]],ew:1,vorn:1,st:[['muell',-2.2,0,'start'],['klima',.35,1.72],['klima',4.55,4.1,'w'],['klima',6.6,5.2,'w']]},
 front2:{b:[[0,12,3.35]],ew:1,vorn:1,st:[['holzstapel',-2.2,0,'start'],['brett',.35,2.2]]},
 front3:{b:[[0,11,3.35],[-.1,11.1,6.6]],ew:1,vorn:1,st:[['holzstapel',-2.2,0,'start'],['klima',.2,1.72],['klima',3.7,4.0,'w'],['klima',5.9,5.05,'w']]},
 front6:{b:[[0,11,3.35]],ew:1,vorn:1,st:[['block',-2.2,0,'start'],['brett',.35,2.15]]},
 aufbau:{b:[[0,7,3.4]],st:[['klotz',-3.1,0,'start'],['klima',-1.2,1.74]]},buehne:{b:[[0,10,3.35]],ew:1,vorn:1,st:[['muell',-4.0,0,'start'],['regal',-1.75,0]]},kreuzstein:{b:[],halt:1},laterne:{b:[],licht:[.5,3.25,'ffb45a',230],hinten:1},mast:{b:[],licht:[1.72,4.85,'ffc27a',250],hinten:1}};
const LEVEL=[
{name:'Blutmeile',sub:'Die Erde reißt auf',musik:'blutmeile',himmel:'h1',fern:'f1',mitte:'m1',boden:'b1',nah:['a_diner','a_kino','a_hotel','a_ruine','a_pfand','a_tanke','a_ziegelruine'],luecke:[1.4,4.5],ton:[1,.94,.89],bodenton:[1.05,.98,.95],glut:'ff6a1c',arten:{a:['wander','wald'],b:['grab'],c:['flur']},boss:['schlachter','flur','Der Schlachter',150],lampe:'mast',staub:'ffb46a',haeng:0,
 text:['Ein Jahr lang war Ruhe. Die Pumpgun hing am Kreuz auf dem Friedhof. Dann hat sich die Erde bewegt.','Jetzt reißt mitten in der Stadt der Boden auf, und aus jedem Riss kommen sie wieder heraus.'],ziel:'Schlag dich durch die Blutmeile. Am Ende wartet der Schlachter.',
 teile:[
 [16,{d:[['kiste',13]],w:[[5,'a9r']]}],
 [13,{d:[['auto',4]],w:[[1,'a9r','a11r']],b:[['patronen',6.2,1.4]]}],
 [14,{l:[[5,6.8]],d:[['kiste',10],['kiste',11,0],['kiste',10.5,1]],w:[[2,'a10r'],[8,'a8r','b10r']]}],
 [13,{d:[['fass_rot',6],['sperre',9]],w:[[1,'a8r','a9r','a10r']],b:[['weihwasser',11.5,0]]}],
 [19,{d:[['front1',4],['fass_rot',11]],w:[[2,'a8r','a9r','a10r','b11r'],[8,'a7r','a-6l','a8r']],b:[['patronen',10,3.35],['weihwasser',8,6.82]]}],
 [13,{d:[['kreuzstein',2],['van',6]],w:[[3,'b9r','a11r'],[8,'a6l','a8r']],b:[['med',7.5,1.85]]}],
 [15,{l:[[4,6],[10,12]],w:[[1,'g3','a10r'],[7,'b9r','b11r']]}],
 [14,{d:[['muell',4],['fass_rot',8.2],['fass',9]],w:[[1,'a7r','a8r','g5'],[7,'f3','f6','a9r']]}],
 [14,{d:[['kiste',4],['kiste',5],['kiste',4.5,1],['auto',8]],w:[[1,'c9r'],[7,'a8r','b9r']],b:[['patronen',10,1.4]]}],
 [20,{d:[['front1',3],['schrott',8.2]],w:[[1,'a8r','a9r'],[3,'a-6l','b-7l','a-8l'],[11,'a5o'],[14,'b8r','a9r']],b:[['weihwasser',7,3.35],['patronen',5,6.82],['med',7.5,6.82]]}],
 [13,{d:[['kreuzstein',2]],l:[[8,10.2]],w:[[3,'b8r','b10r','a7l'],[10,'a8r']]}],
 [15,{d:[['van',3],['fass_rot',9.5],['sperre',11.5]],w:[[1,'a8r','f5'],[6,'a7r','a8r','a9r','b11r']],b:[['weihwasser',4,1.85]]}],
 [14,{l:[[3,4.9],[7.4,9.4]],w:[[1,'g5.6'],[5.4,'b8r'],[10,'c9r','a10r']]}],
 [13,{d:[['kiste',4],['muell',6.5]],w:[[1,'f4','f6','a9r'],[8,'b8r','b10r','a6l']],b:[['med',10.5,0]]}],
 [8,{d:[['kreuzstein',2]],b:[['patronen',5,0]]}]]},
{name:'Altstadt',sub:'Die Glocke um Mitternacht',musik:'altstadt',himmel:'h2',fern:'f2',mitte:'m2',boden:'b2',nah:['b_ochsen','b_schmal','b_rathaus','b_baecker','b_tor','b_apotheke'],luecke:[.5,2.6],ton:[.74,.82,1],bodenton:[1,1.02,1.06],glut:'5aa0ff',regen:1,spiegel:.20,arten:{a:['ruine','puppe'],b:['orakel'],c:['flur'],h:['hexe'],k:['sumpf']},boss:['witwe','hexe','Die Witwe',165],lampe:'laterne',
 text:['In der Altstadt läutet nachts eine Glocke, obwohl der Turm seit Jahren leer steht.','Mit jedem Schlag wachen mehr von ihnen auf. Und eine Frau in Schwarz geht durch die Gassen und singt.'],ziel:'Finde heraus, wer die Glocke läutet. Hüte dich vor der Witwe.',
 teile:[
 [15,{d:[['stand',8]],w:[[4,'a9r','a11r']],b:[['patronen',9.5,1.78]]}],
 [14,{d:[['kiste',4],['kiste',9],['kiste',10],['kiste',9.5,1]],w:[[1,'k9r','k11r'],[7,'a8r','b9r']]}],
 [14,{l:[[5,7.1]],d:[['fass',2.5]],w:[[1,'a9r','g3'],[8,'b8r','k9r','k10r']]}],
 [14,{d:[['kreuzstein',2],['stand',6],['fass_rot',10.5]],w:[[3,'a8r','a9r','a10r'],[8,'h10r']],b:[['weihwasser',7.5,1.78]]}],
 [18,{d:[['front2',3]],w:[[2,'a7r','a8r','a9r','k10r','k11r'],[9,'b8r','a-6l']],b:[['patronen',9,3.35]]}],
 [14,{rolle:[1,3],d:[['kiste',5]],w:[[6,'a8r','b10r']]}],
 [14,{l:[[3,5],[8,10]],w:[[1,'g6.4'],[6,'k7r','k9r'],[10.5,'a6l','a8r']],b:[['med',12,0]]}],
 [14,{d:[['kreuzstein',2],['kiste',6],['kiste',7],['kiste',6.5,1],['stand',9]],w:[[3,'c9r'],[8,'h10r','a8r']]}],
 [13,{d:[['fass_rot',5],['fass_rot',5.8]],w:[[1,'a6r','a7r','a8r','a9r'],[7,'f2','f4','f6']],b:[['patronen',11,0]]}],
 [14,{rolle:[1,4],l:[[9,11.2]],w:[[3,'a8r','k10r','k11r']]}],
 [20,{d:[['front2',3],['schrott',10]],w:[[1,'a8r','k9r'],[4,'a-6l','k-7l','k-8l'],[8,'b6o'],[14,'a8r','h10r']],b:[['weihwasser',7,3.35],['med',13,3.35]]}],
 [14,{d:[['kreuzstein',2],['stand',5],['stand',9]],w:[[3,'b8r','b10r','g5'],[9,'h9r','h-8l']],b:[['weihwasser',10.5,1.78]]}],
 [14,{d:[['kiste',4],['kiste',4,1],['fass',8]],w:[[1,'c8r','a10r'],[8,'k6l','k8r','k9r','k10r']],b:[['med',12,0]]}],
 [8,{d:[['kreuzstein',2]],b:[['patronen',5,0]]}]]},
{name:'Hafen',sub:'Fässer ohne Absender',musik:'hafen',himmel:'h3',fern:'f3',mitte:'m3',boden:'b3',nah:['c_lager','c_stapel1','c_kontor','c_kran','c_tanks','c_stapel2'],luecke:[1.5,4.5],ton:[.90,.96,.90],bodenton:[1,1,.98],nebel:'c3cdb8',glut:'3fb0a0',wasser:1,arten:{a:['gift','wander'],b:['wald'],c:['flur'],s:['gift'],k:['sumpf']},boss:['giftmischer','gift','Der Giftmischer',180],lampe:'mast',
 text:['Die Spur der Witwe führt an den Hafen. Dort stehen Hunderte Fässer, und auf keinem steht ein Absender.','Was da drin ist, macht aus Toten etwas Schlimmeres. Jemand hat es mit dem Schiff gebracht, zusammen mit einer Glocke.'],ziel:'Über Container und Kranlasten bis ans Ende vom Kai.',
 teile:[
 [14,{d:[['kiste',7],['kiste',8]],w:[[3,'a9r','a10r']]}],
 [15,{d:[['kiste',3.9],['container0',5]],w:[[1,'a11r','s12r'],[7,'a8r','b10r']],b:[['patronen',8,1.85]]}],
 [15,{l:[[4,10.6]],last:[[7.3,.62]],w:[[11,'s9r','a8r']]}],
 [15,{d:[['kreuzstein',1],['fass_gift',5],['kiste',7.9],['container1',9]],w:[[3,'a8r','a9r','k10r'],[9,'s8r']],b:[['weihwasser',12,1.85]]}],
 [14,{l:[[4,6.2],[8.6,10.8]],w:[[1,'k8r','k9r'],[7,'b9r','a10r']]}],
 [17,{d:[['kiste',2.9],['container2',4],['kiste',7,0,1.85],['geruest',11.5]],w:[[1,'s10r','s13r'],[9,'a7r','c10r']],b:[['med',13.4,1.85]]}],
 [19,{d:[['kreuzstein',1]],l:[[4,15.2]],bruecke:[[4,15.2]],w:[[3,'a10r'],[9,'s10r'],[15,'b8r','b9r']]}],
 [20,{d:[['front3',3],['schrott',8.8]],w:[[1,'a8r','a9r'],[3,'k-6l','a-7l','a-8l'],[12,'s9r'],[15,'b8r']],b:[['weihwasser',8,3.35],['patronen',5,6.6]]}],
 [14,{d:[['fass_gift',4],['fass_rot',5],['sperre',9]],w:[[1,'a6r','a7r','a8r','a9r'],[8,'k8r','k9r','k-6l']],b:[['patronen',12,0]]}],
 [20,{l:[[3,8.8],[11.8,17.6]],last:[[5.9,.52],[14.7,.52]],w:[[9,'s9r']]}],
 [14,{d:[['kreuzstein',1],['kiste',4.9],['container0',6]],w:[[2,'c9r','a11r'],[8,'s7r','b9r','a-6l']],b:[['weihwasser',9,1.85]]}],
 [8,{d:[['kreuzstein',2]],b:[['med',5,0]]}]]},
{name:'Über den Dächern',sub:'Kein Weg mehr auf der Straße',musik:'daecher',himmel:'h4',fern:'f4',mitte:'m4',nah:['d_hotel','d_turm1','d_backstein','d_turm2','d_diner'],luecke:[2.5,6.5],tief:-7.5,ton:[.84,.80,1],dach:'dachkante',glut:'ff3aa8',arten:{a:['wald','puppe'],b:['orakel','grab'],c:['flur'],h:['hexe'],k:['sumpf'],s:['gift']},boss:['furie','orakel','Die Furie',180],lampe:null,staub:'ff9ae0',
 text:['Unten auf der Straße ist kein Durchkommen mehr. Die ganze Stadt ist auf den Beinen, nur leider die falsche Hälfte.','Aus dem alten Bahnhof steigt Rauch. Rob nimmt den Weg über die Dächer.'],ziel:'Von Dach zu Dach bis zum Bahnhof. Nicht nach unten schauen.',
 teile:[
 [15,{s:[[0,13,0]],d:[['klotz',8]],w:[[3,'a9r']]}],
 [14,{s:[[0,12,.5]],d:[['kamin',7]],w:[[1,'a8r','b10r']],b:[['patronen',7.3,1.64]]}],
 [13,{s:[[0,4.6,1.1],[6.6,11,.3]],w:[[1,'a8r'],[7,'k8r','k9r']]}],
 [15,{s:[[0,13,-.4]],d:[['kreuzstein',2],['kiste',6],['kiste',7],['fass_rot',9.5]],w:[[3,'a7r','a8r','a9r'],[8,'h9r']],b:[['weihwasser',11.5,0]]}],
 [14,{s:[[0,3.4,.2],[5.5,8.4,1],[10.4,12,1.8]],w:[[5.6,'h8r']]}],
 [21,{s:[[0,19,.3]],d:[['aufbau',5],['klotz',14]],w:[[2,'a8r','k-6l','k-7l'],[7,'h9r'],[13,'a7r','a8r']],b:[['med',9,3.4]]}],
 [15,{s:[[0,13,.6]],d:[['klotz',4],['kamin',9]],w:[[1,'s9r','a10r'],[6,'b8r','b9r','a-5l']],b:[['med',9.4,1.64]]}],
 [15,{s:[[0,13,0]],d:[['kreuzstein',2],['geruest',6]],w:[[3,'c8r'],[8,'a8r','k9r','k10r']],b:[['patronen',7.5,1.85]]}],
 [16,{s:[[0,3,-.3],[11.4,14,0]],bruecke:[[3,11.4]],w:[[1,'h11r'],[11.5,'b7r']]}],
 [14,{s:[[0,12,1]],d:[['klotz',5],['fass_rot',9]],w:[[1,'a7r','a8r','s10r'],[7,'b8r','b-5l']]}],
 [20,{s:[[0,18,0]],d:[['aufbau',6]],w:[[1,'a9r'],[3,'a-6l','a-7l','b-8l'],[7,'a5o'],[13,'b7r','k8r']],b:[['patronen',10,3.4]]}],
 [13,{s:[[0,2.8,.2],[4.9,7.6,-.6],[9.7,11.2,.4]],w:[[5,'k7r'],[9.8,'h8r']],b:[['weihwasser',6.2,0]]}],
 [14,{s:[[0,12.2,0]],d:[['kreuzstein',2],['kamin',5],['klotz',8]],w:[[3,'c8r','a10r'],[8,'h8r','a-6l','a8r']],b:[['med',10.5,0]]}],
 [8,{s:[[0,30,0]],d:[['kreuzstein',2]],b:[['patronen',5,0]]}]]},
{name:'Linie 13',sub:'Der letzte Zug fährt noch',musik:'ubahn',himmel:null,boden:'b5',nah:['e_name','e_bogen','e_kiosk','e_name','e_zug_','e_bogen'],nahS:.56,luecke:[0,0],ton:[.84,.88,.78],bodenton:[.92,.95,.86],decke:1,glut:'8aff5a',dach:'zugwagen',arten:{a:['flur','gift'],b:['wald','grab'],c:['flur'],s:['gift'],k:['sumpf'],h:['hexe']},boss:['brueder','wald','Die Brüder',230],haeng:1,
 text:['Station Mauergasse. Hier unten riecht es nach Schwefel, und die Anzeige sagt: Ein Zug in Kürze.','Die Linie 13 fährt noch. Nur der Fahrer ist seit einem Jahr tot. Sie endet direkt unter der Kathedrale.'],ziel:'Durch die Station, rauf auf den Zug und oben bleiben.',
 teile:[
 [15,{d:[['kiste',8]],w:[[3,'a9r','a11r']]}],
 [14,{d:[['sperre',4],['fass_rot',8]],w:[[1,'k8r','k9r','k10r'],[7,'a8r','b9r']],b:[['patronen',11,0]]}],
 [14,{l:[[4,6.2]],d:[['muell',9]],w:[[1,'s10r'],[7,'a8r','a9r','g2']]}],
 [14,{d:[['kreuzstein',2],['kiste',6],['kiste',7],['kiste',6.5,1]],w:[[3,'c8r'],[8,'b8r','b10r','k-6l']],b:[['weihwasser',11.5,0]]}],
 [14,{l:[[3,5],[8,10.2]],w:[[1,'g6.5','a10r'],[10.5,'s9r','a8r']],b:[['med',12.6,0]]}],
 [18,{d:[['buehne',3]],l:[[4.6,11.6]],w:[[1,'k8r','a-6l','k-7l'],[10,'a7r','b9r']],b:[['weihwasser',8,3.35]]}],
 [14,{d:[['kreuzstein',2],['geruest',6],['fass_gift',11]],w:[[3,'a7r','a8r','a9r','b11r'],[9,'h9r']]}],
 [200,{zug:1,s:[]}]]},
{name:'Kathedrale',sub:'Die Erste, die je aufstand',musik:'kathedrale',himmel:'h6',fern:'f6',mitte:'m6',boden:'b6',nah:['f_brand1','f_bank','f_statue','f_brand2','f_brand1'],ende:'f_dom',luecke:[1,4],ton:[1,.84,.76],bodenton:[1.1,.98,.92],glut:'ff5a14',asche:1,arten:{a:['ruine','grab','wander'],b:['orakel','wald'],c:['flur'],h:['hexe'],s:['gift'],k:['sumpf']},boss:['erste','hexe','Die Erste',320],lampe:null,staub:'ff7a2c',
 text:['Der Zug endet unter der alten Kathedrale. Darüber brennt die Stadt.','Im Turm hängt die Glocke vom Schiff. Und davor steht sie: die Erste, die je wieder aufgestanden ist. Sie hat auf einen Reverend gewartet.'],ziel:'Bring die Glocke zum Schweigen. Für immer.',
 teile:[
 [15,{d:[['block',9]],w:[[3,'a8r','a9r','b11r']]}],
 [15,{l:[[4,6.3]],d:[['saeule',9]],w:[[1,'k9r','k10r'],[8,'a8r','s10r']],b:[['patronen',11,.92]]}],
 [14,{d:[['auto',4],['fass_rot',9.6]],w:[[1,'a7r','a8r','a9r','a10r'],[8,'h9r','b8r']]}],
 [15,{d:[['kreuzstein',2]],l:[[5,7.2],[9.6,11.8]],w:[[3,'g4.5'],[8,'b8r','b9r'],[12,'c8r']],b:[['weihwasser',13.4,0]]}],
 [20,{d:[['front6',3],['schrott',9]],w:[[1,'a8r','a9r'],[3,'b-6l','a-7l','a-8l'],[8,'a5o'],[14,'b8r','h10r']],b:[['patronen',8,3.35],['med',12,3.35]]}],
 [18,{l:[[4,14]],bruecke:[[4,14]],w:[[3,'h10r'],[9,'s9r'],[14,'a7r','a8r','k9r']]}],
 [15,{d:[['kreuzstein',2],['saeule',5],['fass_rot',11]],w:[[3,'c9r','a7r'],[9,'f2','f4','f6','b9r']],b:[['med',7,.92]]}],
 [14,{l:[[5,7.3]],d:[['block',9.5]],w:[[1,'s9r','s11r'],[8,'k7r','k8r','k9r','k-6l']]}],
 [18,{d:[['front6',3]],w:[[2,'c8r','a9r','a10r'],[9,'b8r','b-6l','k9r']],b:[['weihwasser',9,3.35]]}],
 [15,{d:[['van',4],['fass_rot',10.5],['fass_gift',11.3]],w:[[1,'a8r','a9r','h10r'],[9,'c8r','b9r','b-6l']],b:[['patronen',6,1.85]]}],
 [16,{d:[['kreuzstein',2]],l:[[4,6.2],[8.4,10.6],[12.6,14.4]],w:[[3,'h10r'],[11,'b7r','a9r']]}],
 [15,{d:[['block',4],['saeule',8]],w:[[1,'c8r','s10r'],[7,'a7r','a8r','b9r','h11r','a-6l']],b:[['weihwasser',10,.92]]}],
 [16,{d:[['kreuzstein',3]],b:[['med',6,0],['patronen',8,0]]}]]}
];
// Zug in Linie 13: zehn Wagen zu 12 m mit Kupplungen dazwischen
{const t=LEVEL[4].teile.pop();const z=[];const inh=[{w:[[2,'a8r','a9r']]},{d:[['klotz',5]],w:[[1,'b9r','k10r']]},{d:[['kiste',4],['kiste',5]],w:[[1,'h9r','a8r']],b:[['patronen',9,0]]},{d:[['kreuzstein',2],['klotz',7]],w:[[3,'c7r','a9r']]},{d:[['fass_rot',6]],w:[[1,'a6r','a7r','a8r'],[7,'s8r']],b:[['med',10,0]]},{d:[['klotz',3],['klotz',8]],w:[[1,'k8r','k9r','b10r']]},{d:[['kiste',5],['kiste',6],['kiste',5.5,1]],w:[[1,'h8r','b9r','b-5l']],b:[['weihwasser',9.5,0]]},{d:[['kreuzstein',2]],b:[['patronen',6,0]]}];
 inh.forEach((q,i)=>z.push([i<7?13.1:13,{zug:i==0?1:0,s:[[0,i<7?11.9:40,0]],...q}]));LEVEL[4].teile.push(...z)}
// Abschnitte zu einem fertigen Level zusammenrechnen
function baueLevel(i){const L=LEVEL[i],o={dinge:[],loecher:[],wellen:[],beute:[],segs:[],last:[],bruecke:[],rolle:[],kreuze:[],zug:0};let x=0;
 for(const[len,t]of L.teile){if(t.zug)o.zug=x;for(const[k,a,lv=0,z=0]of t.d||[]){o.dinge.push([k,x+a,lv,z]);for(const[q,b,h,f]of DING[k].st||[]){o.dinge.push([q,x+a+b,0,h,f]);o.kreuze.push([x+a+b+DING[q].b[0][1]/2,h+DING[q].b[0][2]+.5])}}for(const[a,b]of t.l||[])o.loecher.push([x+a,x+b]);for(const w of t.w||[])o.wellen.push([x+w[0],...w.slice(1)]);for(const[k,a,z]of t.b||[])o.beute.push([k,x+a,z]);for(const[a,b,h]of t.s||[])o.segs.push([x+a,x+b,h]);for(const[a,w]of t.last||[])o.last.push([x+a,w]);for(const[a,b]of t.bruecke||[])o.bruecke.push([x+a,x+b]);if(t.rolle)o.rolle.push([x+t.rolle[0],t.rolle[1]]);x+=len}
 o.len=x+13;o.arena=x+1;
 // Silberkreuze: Bögen über Löcher, Reihen auf freier Strecke und auf Plattformen
 const frei=(a,b)=>!o.loecher.some(([p,q])=>b>p-.6&&a<q+.6)&&!o.dinge.some(([k,p])=>{if(DING[k].vorn||DING[k].tritt)return false;const w=(DING[k].b[0]||[0,1])[1];return b>p-.5&&a<p+w+.5});
 const luecken=o.segs.length?o.segs.slice(1).map((s,j)=>[o.segs[j][1],s[0],Math.max(s[2],o.segs[j][2])]).filter(s=>s[1]-s[0]>1.4&&s[1]-s[0]<3):o.loecher.filter(([a,b])=>b-a<3).map(q=>[...q,0]);
 for(const[a,b,h]of luecken)for(let j=0;j<3;j++)o.kreuze.push([a+(b-a)*(.1+.4*j),(h||0)+[1.5,1.95,1.5][j],1]);
 for(const[k,p]of o.dinge){const q=DING[k].b[0];if(q&&q[1]-q[0]>3&&q[2]>.9&&k!='auto')for(let j=0;j<3;j++)o.kreuze.push([p+q[0]+.8+j*((q[1]-q[0]-1.6)/2),q[2]+.55]);if(DING[k].vorn)for(const Q of DING[k].b.slice(1))for(let j=0;j<5;j++)o.kreuze.push([p+2+j*1.3,Q[2]+.55])}
 for(let p=9;p<x-4;p+=8.5)if(frei(p,p+2.1)&&(!o.segs.length||o.segs.some(s=>s[0]<p-.4&&s[1]>p+2.6)||p<o.zug))for(let j=0;j<4;j++)o.kreuze.push([p+j*.7,.7]);
 o.dinge.sort((a,b)=>a[1]-b[1]);o.wellen.sort((a,b)=>a[0]-b[0]);return{...L,...o,nr:i+1}}
