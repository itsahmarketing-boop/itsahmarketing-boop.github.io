(function(){
  /* মোবাইল মেনু */
  var b=document.querySelector(".burger"),n=document.querySelector(".nav");
  if(b&&n){b.onclick=function(){var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o);};}
  var yr=document.getElementById("yr"); if(yr) yr.textContent=new Date().getFullYear();


  /* দাম: দেশ অনুযায়ী মুদ্রা (আগের সাইটের মতো) */
  var PR={"BDT":[7500,14500,24500,5000,20000,6000,8000],"USD":[149,299,549,99,399,129,159],"GBP":[119,239,439,79,319,99,129],"EUR":[139,279,509,89,369,119,149],"CAD":[199,399,749,139,549,179,219],"AUD":[229,449,829,149,599,199,239],"AED":[549,1099,1999,369,1469,479,589],"SAR":[559,1119,2049,379,1499,489,599]};
  if(document.querySelector("[data-pi]")){
    var EU=/^(Europe\/(Berlin|Paris|Madrid|Rome|Amsterdam|Brussels|Vienna|Dublin|Lisbon|Helsinki|Athens|Luxembourg|Bratislava|Ljubljana|Tallinn|Riga|Vilnius|Malta|Nicosia|Zagreb|Monaco|Andorra|San_Marino|Vatican|Busingen)|Atlantic\/(Canary|Madeira|Azores)|Africa\/Ceuta|Asia\/Famagusta)$/;
    var guess=function(){var tz="";try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||"";}catch(e){}
      if(tz==="Asia/Dhaka"||!tz)return"BDT";if(/^Europe\/(London|Belfast|Guernsey|Jersey|Isle_of_Man)$/.test(tz))return"GBP";if(EU.test(tz))return"EUR";
      if(/^America\/(Toronto|Vancouver|Edmonton|Winnipeg|Halifax|St_Johns|Regina|Moncton|Montreal)$/.test(tz))return"CAD";if(/^Australia\//.test(tz))return"AUD";if(tz==="Asia/Dubai")return"AED";if(tz==="Asia/Riyadh")return"SAR";return"USD";};
    var BN="০১২৩৪৫৬৭৮৯";
    var fmt=function(c,v){if(c==="BDT")return("৳"+v.toLocaleString("en-IN")).replace(/\d/g,function(d){return BN[d];});
      try{return new Intl.NumberFormat("en",{style:"currency",currency:c,maximumFractionDigits:0,currencyDisplay:(c==="AED"||c==="SAR")?"code":"narrowSymbol"}).format(v);}catch(e){return c+" "+v;}};
    var setC=function(c){if(!PR[c])c="USD";document.querySelectorAll("[data-pi]").forEach(function(el){el.textContent=fmt(c,PR[c][+el.getAttribute("data-pi")]);});
      document.querySelectorAll(".curSel").forEach(function(s){s.value=c;});try{localStorage.setItem("ahm_cur",c);}catch(e){}};
    var q=(location.search.match(/[?&]cur=([A-Za-z]{3})/)||[])[1],sv=null;try{sv=localStorage.getItem("ahm_cur");}catch(e){}
    setC((q&&q.toUpperCase())||sv||guess());
    document.querySelectorAll(".curSel").forEach(function(s){s.addEventListener("change",function(){setC(s.value);});});
  }

  /* যোগাযোগ ফর্ম → WhatsApp মেসেজ (কোনো সার্ভার লাগে না) */
  var f=document.getElementById("waform");
  if(f){f.onsubmit=function(e){e.preventDefault();
    var g=function(k){var el=f.elements[k];return el?el.value.trim():"";};
    var msg="আসসালামু আলাইকুম, আমি "+g("name")+"।\n"+(g("biz")?"ব্যবসা: "+g("biz")+"\n":"")+"যে সার্ভিস দরকার: "+g("service")+"\n"+(g("phone")?"ফোন: "+g("phone")+"\n":"")+(g("msg")?"\n"+g("msg"):"");
    window.open("https://wa.me/8801644396203?text="+encodeURIComponent(msg),"_blank","noopener");};}


  /* প্রতিদিনের লেখা (posts.json — অটোমেশন অ্যাপ এখানে লেখে) */
  var feed=document.getElementById("feed"); if(!feed) return;
  var limit=+feed.dataset.limit||0;
  var P={Facebook:["#1877f2","M14 8h3V4h-3c-2.8 0-4 1.7-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6.7-.6z"],
    YouTube:["#ff0000","M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 23.5 12a31 31 0 0 0-.5-4.8zM9.7 15.1V8.9L15.5 12z"],
    Instagram:["#e1306c","M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2A3.2 3.2 0 1 1 12 8.8a3.2 3.2 0 0 1 0 6.4z"],
    LinkedIn:["#0a66c2","M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"],
    Bluesky:["#0085ff","M5.2 3.6C7.9 5.6 10.8 9.7 12 11.9c1.2-2.2 4.1-6.3 6.8-8.3 1.9-1.4 5.2-2.6 5.2 1 0 .7-.4 6-.7 6.9-.9 3.2-4.2 4-7.1 3.5 5.1.9 6.4 3.7 3.6 6.6-5.3 5.4-7.6-1.4-8.2-3.1L12 18l-.4.5c-.6 1.7-2.9 8.5-8.2 3.1-2.8-2.9-1.5-5.7 3.6-6.6-2.9.5-6.2-.3-7.1-3.5C-.4 10.6 0 5.3 0 4.6c0-3.6 3.3-2.4 5.2-1z"],
    TikTok:["#111111","M16.5 2c.3 2.4 1.7 3.9 4 4v3.1a7 7 0 0 1-4-1.3v6.6c0 4.3-3.4 6.6-6.6 6.6-3.6 0-6.4-2.8-6.4-6.3 0-3.9 3.4-6.8 7.5-6.2v3.4c-1.9-.6-4 .7-4 2.8 0 1.7 1.3 2.9 2.9 2.9 1.8 0 3.1-1.3 3.1-3.3V2z"],
    Telegram:["#229ed9","M21.5 3.6 2.9 10.8c-1.3.5-1.3 1.2-.2 1.6l4.8 1.5 1.8 5.6c.2.6.4.8.9.8s.6-.2.9-.5l2.2-2.1 4.6 3.4c.8.5 1.4.2 1.6-.8l3-14.3c.3-1.3-.5-1.8-1.3-1.5z"]};
  var esc=function(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});};
  var ico=function(x){var k=Object.keys(P).filter(function(y){return String(x).toLowerCase().indexOf(y.toLowerCase())===0;})[0];return k?P[k]:null;};
  var svg=function(p){return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+p[1]+'"/></svg>';};
  var dt=function(d){return d?new Date(d).toLocaleDateString("bn-BD",{day:"numeric",month:"long",year:"numeric"}):"";};
  var media=function(p,big){
    if(p.yt) return big?'<iframe loading="lazy" src="https://www.youtube.com/embed/'+esc(p.yt)+'" allowfullscreen></iframe>':'<img loading="lazy" src="https://i.ytimg.com/vi/'+esc(p.yt)+'/hqdefault.jpg" alt="">';
    if(p.img) return '<img loading="lazy" src="/'+esc(String(p.img).replace(/^\//,""))+'" alt="">';
    return '<div class="ph">'+esc(title(p)||"AH Marketing")+'</div>';};
  var lks=function(p){var h=(p.links||[]).map(function(l){var c=ico(l.name);return '<a class="lk" href="'+esc(l.url)+'" target="_blank" rel="noopener" onclick="event.stopPropagation()">'+(c?'<i style="background:'+c[0]+'">'+svg(c)+'</i>':'')+esc(l.name)+'-এ দেখুন</a>';}).join("");return h?'<div class="lks">'+h+'</div>':"";};
  /* অ্যাপের "নতুন নিয়মিত পোস্ট (সোমবার)" ধরনের শিরোনাম দেখানো হয় না */
  var title=function(p){var t=String(p.title||"").trim();return(!t||/নিয়মিত পোস্ট|^নতুন পোস্ট/.test(t))?"":t;};
  var all=[],cur="";
  function open(p){
    var u=location.origin+"/news.html#"+p.id, w=document.createElement("div"); w.className="rd";
    w.innerHTML='<article><button class="x" aria-label="বন্ধ করুন">✕</button>'+((p.img||p.yt)?'<div class="media">'+media(p,true)+'</div>':'')+'<div class="in"><p class="muted" style="font-size:15px;margin:0 0 6px">'+esc(dt(p.date))+'</p>'+(title(p)?'<h2>'+esc(title(p))+'</h2>':'')+'<div class="txt">'+esc(p.text)+'</div>'+lks(p)
      +'<div class="share">শেয়ার করুন: <a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(u)+'">Facebook</a><a target="_blank" rel="noopener" href="https://wa.me/?text='+encodeURIComponent((title(p)||"AH Marketing টিপস")+" "+u)+'">WhatsApp</a><button type="button" data-copy>লিংক কপি</button></div></div></article>';
    document.body.appendChild(w); document.body.style.overflow="hidden";
    if(location.pathname.indexOf("news")>-1) history.replaceState(null,"","#"+p.id);
    var esck=function(e){if(e.key==="Escape")close();};
    var close=function(){w.remove();document.body.style.overflow="";document.removeEventListener("keydown",esck);if(location.hash)history.replaceState(null,"",location.pathname+location.search);};
    document.addEventListener("keydown",esck);
    w.onclick=function(e){if(e.target===w)close();}; w.querySelector(".x").onclick=close; w.querySelector(".x").focus();
    w.querySelector("[data-copy]").onclick=function(){try{navigator.clipboard.writeText(u);this.textContent="কপি হয়েছে";}catch(e){}};
  }
  function card(p,i,big){return '<article class="post'+(big?' big':'')+(title(p)?'':' nt')+'" data-i="'+i+'" tabindex="0"><div class="media">'+media(p,false)+'</div><div><p class="date">'+esc(dt(p.date))+'</p>'+(title(p)?'<h3>'+esc(title(p))+'</h3>':'')+'<p>'+esc(p.text)+'</p>'+lks(p)+'</div></article>';}
  function render(){
    var list=all.filter(function(p){return !cur||p.page===cur;}); if(limit) list=list.slice(0,limit);
    if(!list.length){feed.innerHTML='<p class="empty">এখনো কোনো লেখা আসেনি। কাল আবার দেখুন।</p>';return;}
    feed.innerHTML=limit?'<div class="posts">'+list.map(function(p,i){return card(p,i);}).join("")+'</div>'
      :card(list[0],0,true)+(list.length>1?'<div class="posts">'+list.slice(1).map(function(p,i){return card(p,i+1);}).join("")+'</div>':'');
    feed.querySelectorAll("[data-i]").forEach(function(a){a.onclick=function(){open(list[+a.dataset.i]);};a.onkeydown=function(e){if(e.key==="Enter")open(list[+a.dataset.i]);};});
  }
  function chips(){
    var c=document.getElementById("chips"); if(!c) return;
    var pages=[];all.forEach(function(p){if(p.page&&pages.indexOf(p.page)===-1)pages.push(p.page);});
    if(pages.length<2){c.innerHTML="";return;}
    c.innerHTML=['<button type="button" data-p="">সব</button>'].concat(pages.map(function(x){return '<button type="button" data-p="'+esc(x)+'">'+esc(x)+'</button>';})).join("");
    c.querySelectorAll("button").forEach(function(bt){bt.classList.toggle("on",bt.dataset.p===cur);bt.onclick=function(){cur=bt.dataset.p;chips();render();};});
  }
  fetch("/posts.json?v="+Date.now()).then(function(r){return r.json();}).then(function(j){
    all=(Array.isArray(j)?j:[]).sort(function(a,b){return new Date(b.date)-new Date(a.date);});
    cur=new URLSearchParams(location.search).get("page")||""; chips(); render();
    var h=location.hash.slice(1); if(h){var p=all.filter(function(x){return x.id===h;})[0]; if(p) open(p);}
  }).catch(function(){feed.innerHTML='<p class="empty">লেখাগুলো এই মুহূর্তে আনা যাচ্ছে না। পেজটা একটু পরে আবার খুলুন।</p>';});
})();
