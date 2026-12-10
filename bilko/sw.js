/* Zikirmatik servis çalışanı — çevrimdışı kullanım */
var CACHE='zikirmatik-v10';
var ASSETS=[
  './',
  './index.html',
  './manifest.json',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png','./aksa.jpg','./aksa-qibli.jpg','./aksa-avlu.jpg','./aksa-sabah.jpg','./aksa-siluet.jpg','./aksa-gece.jpg','./aksa-zeytin.jpg'
];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(ASSETS);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(keys){
    return Promise.all(keys.filter(function(k){return k!==CACHE;}).map(function(k){return caches['delete'](k);}));
  }).then(function(){return self.clients.claim();}));
});
self.addEventListener('fetch',function(e){
  if(e.request.method!=='GET')return;
  e.respondWith(
    caches.match(e.request).then(function(hit){
      var fetchp=e.request.mode==='navigate'
        ?fetch(e.request).then(function(res){
          var copy=res.clone();
          caches.open(CACHE).then(function(c){c.put('./index.html',copy);})['catch'](function(){});
          return res;
        })['catch'](function(){return caches.match('./index.html');})
        :fetch(e.request).then(function(res){
          var copy=res.clone();
          caches.open(CACHE).then(function(c){c.put(e.request,copy);})['catch'](function(){});
          return res;
        })['catch'](function(){return hit;});
      return hit||fetchp;
    })
  );
});
