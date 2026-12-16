/* Yoshi Camera offline shell. Only handle our own resources. */
var CACHE = 'yoshi-v13';
var CORE = ['./', './index.html', './manifest.webmanifest',
            './assets/studio.webp', './assets/cameras.webp', './assets/collection.webp','./assets/gestures.webp','./assets/oddities.webp','./assets/stutter.webp',
            './icon-192.png', './icon-512.png', './icon-maskable.png'];
var urls = CORE.map(function(path){ return new URL(path,self.registration.scope).href; });

self.addEventListener('install',function(e){
  e.waitUntil(caches.open(CACHE).then(function(cache){
    return cache.addAll(CORE);
  }).then(function(){ return self.skipWaiting(); }));
});

self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(keys){
    return Promise.all(keys.filter(function(k){
      return /^yoshi-v[0-9]+$/.test(k) && k!==CACHE;
    }).map(function(k){ return caches.delete(k); }));
  }).then(function(){ return self.clients.claim(); }));
});

self.addEventListener('fetch',function(e){
  var req=e.request, url=new URL(req.url);
  url.search='';
  if(req.method!=='GET' || urls.indexOf(url.href)<0) return;
  e.respondWith(caches.open(CACHE).then(function(cache){
    return fetch(req).then(function(res){
      if(!res.ok) return cache.match(url.href).then(function(hit){ return hit || res; });
      return cache.put(url.href,res.clone()).catch(function(){}).then(function(){ return res; });
    }).catch(function(){ return cache.match(url.href); });
  }));
});
