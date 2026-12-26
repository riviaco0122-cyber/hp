// 計画書の見本の部品（plan.html・hire.html で共通）。図は SVG、色は doc.css と同じ値
/* 部品 */
const D='#143a2b',G='#23614a',M='#7daa95',K='#b4cbc0',L='#e6eeea',P='#f5f7f6',R='#dce2df',T='#586560',S='#b5431f',I='#1b2623',A='#9fb0a8';
const tx=(x,y,t,o={})=>`<text x="${x}" y="${y}" font-size="${o.s||13}" text-anchor="${o.a||'start'}" font-weight="${o.b||400}" fill="${o.c||I}">${t}</text>`;
const rc=(x,y,w,h,c,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" ${o}/>`;
const ln=(x,y,u,v,c=R,o='')=>`<path d="M${x} ${y}L${u} ${v}" stroke="${c}" fill="none" ${o}/>`,DS='stroke-dasharray="3 3"';
const dia=(x,y,c,r=6)=>`<path d="M${x} ${y-r}l${r} ${r}-${r} ${r}-${r}-${r}Z" fill="${c}"/>`;
const svg=(w,h,s)=>`<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}">${s}</svg>`;
const hd=(t,u='')=>`<h2>${t}${u?`<small>${u}</small>`:''}</h2>`;
/* 工程表：[名前, [[始まりの列, 終わりの列, 文字, 色]]]。節目は [列, 文字, 色]。ms は列の月。文字は棒の上に置く */
const gantt=(rows,w,lab,rh,marks=[],top=26,ms=[1,2,3,4,5,6])=>{const cw=(w-lab)/ms.length,x=m=>lab+(m-1)*cw,h=top+rows.length*rh;
 return svg(w,h,ms.map((n,i)=>tx(x(i+1)+cw/2,top-10,n+'月',{a:'middle',c:T})+ln(x(i+1),top,x(i+1),h,'#e8ecea')).join('')+ln(0,top,w,top,A)
 +(rows[0][2]?tx(0,top-10,'施策',{c:T})+tx(132,top-10,'担当',{c:T}):'')+rows.map(([n,bs,who],i)=>{const y=top+i*rh;return tx(0,y+rh/2+5,n,{b:500})+(who?tx(132,y+rh/2+5,who,{c:T}):'')+ln(0,y+rh,w,y+rh)+bs.map(([a,b,t,c])=>rc(x(a)+4,y+rh/2+4,(b-a+1)*cw-8,7,c,'rx="1.5"')+tx(x(a)+4,y+rh/2-2,t).replace('<text','<text stroke="#fff" stroke-width="4" paint-order="stroke"')).join('')}).join('')
 +marks.map(([m,t,c],i)=>ln(x(m),top-38,x(m),h,c,DS)+dia(x(m),top-44,c)+tx(x(m)+(i?12:-12),top-39,t,{b:600,c,a:i?'start':'end',s:14})).join(''))};
/* 四分円で示す評価（2=充実 1=一部 0=なし） */
const ball=v=>svg(18,18,`<circle cx="9" cy="9" r="7.5" fill="${v==2?G:'#fff'}" stroke="${v?G:A}" stroke-width="1.3"/>`+(v==1?`<path d="M9 1.5a7.5 7.5 0 0 1 0 15Z" fill="${G}"/>`:''));
const kpi=(a,v,u,c,on)=>`<div class="card" style="padding:9px 14px 8px"><small>${a}</small><p style="display:flex;align-items:baseline;gap:4px;line-height:1.3"><span class="n ${on?'s':''}" style="font-size:26px;${on?'':'color:var(--d)'}">${v}</span>${u}<small style="margin-left:auto">${c}</small></p></div>`;
/* 1ページの枠。v は [章, 現在地（1〜4。0は章に属さないページ、−1は章の並びを出さない）, ページ名, 結論, 図, 決定事項, ページ番号, 出所・注, 決定事項の札] */
const page=(v,CH)=>{const [ch,at,nm,h,m,dec,no,src,lab='決定事項']=v;
 document.body.innerHTML=`<p class="pos"><b>${ch}</b>${nm}</p>${at<0?'':`<ol class="trk">${CH.map((c,i)=>`<li class="${i+1==at?'on':''}">${c}</li>`).join('')}</ol>`}<h1>${h}</h1><main>${m}</main><p class="dec"><small>${lab}</small>${dec}</p><p class="src"><span>${src}</span><span>RIVIA&amp;CO.　${no}</span></p>`};
const P1=new URLSearchParams(location.search).get('p');
