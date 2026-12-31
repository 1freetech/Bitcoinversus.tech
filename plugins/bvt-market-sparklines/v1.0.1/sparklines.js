(() => {
 'use strict';
 if (!document.body || !document.body.classList.contains('home')) return;
 const coins = ['BTC','ZEC','DOGE','LTC','BCH','XMR','ETC'];
 const svgNS='http://www.w3.org/2000/svg';
 const endpoint='/wp-json/bvt-sparklines/v1/history';
 let current=window.bvtSparklineSnapshot||null, inFlight=false;
 const fmt = n => new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',minimumFractionDigits:n<1?4:2,maximumFractionDigits:n<1?6:2}).format(n);
 function valid(entry, now) {
   if (!entry || !Array.isArray(entry.points) || entry.points.length!==25) return false;
   return entry.points.every((p,i,a)=>Array.isArray(p)&&p.length===2&&Number.isInteger(p[0])&&p[0]>0&&p[0]%3600===0&&Number.isFinite(p[1])&&p[1]>0&&p[0]<=now+60&&(i===0||p[0]-a[i-1][0]===3600))&&now-entry.points[24][0]<=21600;
 }
 function draw(tile,entry,now) {
   let box=tile.querySelector(':scope > .bvt-sp-history');
   if (!box) {box=document.createElement('div'); box.className='bvt-sp-history';tile.append(box);}
   const good=valid(entry,now);
   const key=good?JSON.stringify(entry.points):'unavailable';
   const stale=good&&(now-entry.points[24][0]>7200||entry.stale===true);
   const signature=key+'|'+stale;
   if (box.dataset.render===signature) return;
   box.dataset.render=signature;
   box.replaceChildren();
   const label=document.createElement('small');label.className='bvt-sp-label';
   if (!good){label.textContent='No 24h history';box.append(label);return;}
   const p=entry.points,first=p[0][1],last=p[24][1],v=p.map(x=>x[1]),lo=Math.min(...v),hi=Math.max(...v);
   const svg=document.createElementNS(svgNS,'svg');
   svg.setAttribute('viewBox','0 0 96 25');
   svg.setAttribute('role','img');
   const description=tile.dataset.coin+' 24-hour completed hourly USD closes, '+fmt(first)+' to '+fmt(last)+', last close '+new Date(p[24][0]*1000).toUTCString()+(stale?' (delayed)':'')+'. Source: Kraken.';
   svg.setAttribute('aria-label',description);
   const title=document.createElementNS(svgNS,'title');title.textContent=description;svg.append(title);
   const line=document.createElementNS(svgNS,'polyline');
   line.setAttribute('points',v.map((x,i)=>(2+i*92/24).toFixed(2)+','+(hi===lo?12.5:23-(x-lo)/(hi-lo)*21).toFixed(2)).join(' '));
   line.setAttribute('fill','none');line.setAttribute('stroke',last>first?'#39ff14':last<first?'#ff7777':'#b9c2be');line.setAttribute('stroke-width','1.45');
   line.setAttribute('stroke-linejoin','round');line.setAttribute('stroke-linecap','round');line.setAttribute('vector-effect','non-scaling-stroke');
   svg.append(line);
   label.textContent=stale?'24h delayed':'24h close';
   label.title=description;box.append(svg,label);
 }
 function paint(){
   const root=document.querySelector('.bvt-market-strip[data-endpoint]');
   if (!root)return;
   const now=Math.floor(Date.now()/1000);
   for(const coin of coins) {
     const tile=root.querySelector('[data-coin="'+coin+'"]');
     if(tile) draw(tile,current?.coins?.[coin],now);
   }
 }
 async function refresh(){
   if(inFlight||document.hidden||!document.querySelector('.bvt-market-strip[data-endpoint]'))return;
   inFlight=true;
   const controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),35000);
   try {
     const r=await fetch(endpoint,{credentials:'same-origin',referrerPolicy:'no-referrer',cache:'default',signal:controller.signal,headers:{Accept:'application/json'}});
     if(!r.ok)throw Error('History unavailable');
     const data=await r.json();
     if(!data||data.period_seconds!==86400||!data.coins||typeof data.coins!=='object')throw Error('Invalid history');
     current=data;
   }catch(_){/* Keep previously verified data until its explicit timestamp expires. */}
   finally{clearTimeout(timeout);inFlight=false;paint();}
 }
 let seenRoot=null;
 function check(){
   const root=document.querySelector('.bvt-market-strip[data-endpoint]');
   if(root!==seenRoot){seenRoot=root;if(root){if(current)paint();else refresh();}}
 }
 check();
 // Native ticker is normally server-rendered. Observe only its initial late appearance,
 // for a bounded period, and do not monitor ordinary article or price mutations.
 if(!seenRoot){
   const observer=new MutationObserver(()=>{
     check();
     if(seenRoot)observer.disconnect();
   });
   observer.observe(document.body,{childList:true,subtree:true});
   setTimeout(()=>observer.disconnect(),20000);
 }
 setInterval(()=>{check();refresh();},900000);
 document.addEventListener('visibilitychange',()=>{if(!document.hidden){check();paint();}});
})();
