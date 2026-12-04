const V='vivit-v10',IMG=/\.(webp|jpg|png|svg|woff2|mp4)$/;
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||r.headers.has('range'))return;
 if(IMG.test(new URL(r.url).pathname)){e.respondWith(caches.open(V).then(c=>c.match(r).then(m=>m||fetch(r).then(n=>{if(n.ok)c.put(r,n.clone());return n}))));}
 else e.respondWith(fetch(r).then(n=>{const cl=n.clone();caches.open(V).then(c=>c.put(r,cl));return n}).catch(()=>caches.match(r)));});
