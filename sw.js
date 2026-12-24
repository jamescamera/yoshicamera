/* Yoshi Camera offline shell. Only handle our own resources. */
var CACHE = 'yoshi-v18';
var CORE = ['./', './index.html', './manifest.webmanifest',
            './assets/studio.webp', './assets/cameras.webp', './assets/collection.webp','./assets/gestures.webp','./assets/oddities.webp','./assets/stutter.webp','./assets/noon.webp','./assets/nest.webp',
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
  // Pictures come straight from the cache and refresh behind the scenes.
  // The page prefers the network, but a weak signal only gets a moment.
  var page=req.mode==='navigate';
  var store=caches.open(CACHE), hit=store.then(function(cache){ return cache.match(url.href); });
  var net=fetch(req).then(function(res){
    if(!res.ok) return hit.then(function(old){ return old || res; });
    var copy=res.clone();
    return store.then(function(cache){ return cache.put(url.href,copy); })
      .catch(function(){}).then(function(){ return res; });
  });
  e.waitUntil(net.catch(function(){}));
  e.respondWith(hit.then(function(old){
    if(!old) return net;
    if(!page) return old;
    return Promise.race([
      net.catch(function(){ return old; }),
      new Promise(function(resolve){ setTimeout(resolve,1500,old); })
    ]);
  }));
});
