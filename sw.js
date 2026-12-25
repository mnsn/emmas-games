// Keeps the game working without internet.
// The page and the .json lists come from the network first, so an update shows up on the next visit.
// Fonts, icons and voice clips come from the cache first, and are refreshed in the background.
const CACHE_PREFIX = 'emma-numbers-'; // other sites on this github.io address have caches of their own
const CACHE = CACHE_PREFIX + 'v1';
const PAGE = './';
const CORE = [
  PAGE,
  'manifest.webmanifest',
  'icons/icon-192.png',
  'fonts/rubik-hebrew.woff2',
  'fonts/rubik-latin.woff2',
  'fonts/varela-round-hebrew.woff2',
  'fonts/varela-round-latin.woff2',
  'voice/index.json',
  'audio/index.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll(CORE.map(url => new Request(url, { cache: 'no-cache' })));
    await saveVoiceClips(cache);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const names = await caches.keys();
    await Promise.all(names.filter(n => n.startsWith(CACHE_PREFIX) && n !== CACHE).map(n => caches.delete(n)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== self.location.origin) return;
  if (request.mode === 'navigate') {
    event.respondWith(networkFirst(event, PAGE));
  } else if (url.pathname.endsWith('.json')) {
    event.respondWith(networkFirst(event, request));
  } else {
    event.respondWith(cacheFirst(event));
  }
});

// A few at a time, and a clip that fails is simply fetched again when the game needs it
async function saveVoiceClips(cache) {
  const names = await (await cache.match('voice/index.json')).json();
  const queue = names.map(name => `voice/${name}.mp3`);
  const worker = async () => {
    while (queue.length > 0) {
      const url = queue.shift();
      try {
        await cache.add(new Request(url, { cache: 'no-cache' }));
      } catch (e) {}
    }
  };
  await Promise.all(Array.from({ length: 6 }, worker));
}

async function fetchAndSave(cache, request, key) {
  const response = await fetch(request, { cache: 'no-cache' });
  if (response.status === 200) await cache.put(key, response.clone());
  return response;
}

async function networkFirst(event, key) {
  const cache = await caches.open(CACHE);
  const network = fetchAndSave(cache, event.request.url, key);
  event.waitUntil(network.catch(() => {}));
  const saved = await cache.match(key);
  if (!saved) return network;
  return Promise.race([
    network.then(response => (response.ok ? response : saved), () => saved),
    new Promise(resolve => setTimeout(resolve, 3000, saved)) // slow connection: start with the saved copy
  ]);
}

async function cacheFirst(event) {
  const cache = await caches.open(CACHE);
  const saved = await cache.match(event.request);
  const network = fetchAndSave(cache, event.request, event.request);
  if (!saved) return network;
  event.waitUntil(network.catch(() => {}));
  return saved;
}
