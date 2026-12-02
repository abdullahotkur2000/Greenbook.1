/* Greenbook service worker.
   Bump V when the app shell changes. Bump DATA only when question data changes and cached chunks must be refetched. */
const V='gb-shell-v3',DATA='gb-data-v1',NET_TIMEOUT=4000;
const SHELL=['./','index.html','manifest.webmanifest','data/meta.js','favicon-32.png','icon-167.png','icon-512.png','apple-touch-icon.png'];

self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL))));
/* No automatic skipWaiting: the page shows an "Update ready" bar and asks the worker to activate,
   so an update can never reload a test in progress. */
self.addEventListener('message',e=>{if(e.data==='skip')self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(
  caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k!==DATA).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));

/* Network first, but fall back to the cache after NET_TIMEOUT so a weak connection never hangs the app. */
const netFirst=(r,cacheName)=>{
  const net=fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(cacheName).then(c=>c.put(r,cp))}return res});
  const timeout=new Promise((_,no)=>setTimeout(no,NET_TIMEOUT));
  return Promise.race([net,timeout]).catch(()=>caches.match(r,{ignoreSearch:true}).then(h=>h||net.catch(()=>
    r.mode==='navigate'?caches.match('index.html'):Response.error())));
};

self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  if(u.origin===location.origin&&/\/data\/c\d+\.js$/.test(u.pathname)){            // question chunks: cache first
    e.respondWith(caches.match(r,{cacheName:DATA}).then(h=>h||fetch(r).then(res=>{
      if(res.ok){const cp=res.clone();caches.open(DATA).then(c=>c.put(r,cp))}return res})));return}
  if(u.origin===location.origin){e.respondWith(netFirst(r,V));return}              // app shell
  if(/fonts\.(googleapis|gstatic)\.com|desmos\.com/.test(u.host)){                  // third-party: stale while revalidate
    e.respondWith(caches.open(V).then(c=>c.match(r).then(h=>{
      const n=fetch(r).then(res=>{if(res.ok||res.type==='opaque')c.put(r,res.clone());return res}).catch(()=>h);return h||n})))}
});
