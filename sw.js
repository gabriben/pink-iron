/* Pink Iron service worker: offline-first app shell */
var VERSION = 'pinkiron-v1';
var SHELL = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-512.png'];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); })
  );
});
self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});
self.addEventListener('fetch', function (e) {
  var url = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  // never intercept Google auth/API traffic
  if (url.hostname.indexOf('googleapis.com') >= 0 && url.hostname !== 'fonts.googleapis.com') return;
  if (url.hostname.indexOf('accounts.google.com') >= 0) return;

  // app shell + navigations: network first (so updates arrive), cache fallback (so offline works)
  if (e.request.mode === 'navigate' || url.origin === location.origin) {
    e.respondWith(
      fetch(e.request).then(function (r) {
        var copy = r.clone();
        caches.open(VERSION).then(function (c) { c.put(e.request, copy); });
        return r;
      }).catch(function () {
        return caches.match(e.request, { ignoreSearch: true }).then(function (m) {
          return m || caches.match('./index.html');
        });
      })
    );
    return;
  }
  // fonts: cache first
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(
      caches.match(e.request).then(function (m) {
        return m || fetch(e.request).then(function (r) {
          var copy = r.clone();
          caches.open(VERSION).then(function (c) { c.put(e.request, copy); });
          return r;
        });
      })
    );
  }
});
