// Pareja Picante - servidor API sin dependencias (solo Node.js 18+)
// Uso: node server.js   (luego abre http://IP_DE_TU_PC:3000 en los dos celulares)

const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const PORT = process.env.PORT || 3000;
const PUBLIC_DIR = path.join(__dirname, 'public');
const ROOM_TTL_MS = 6 * 60 * 60 * 1000; // las salas expiran tras 6 horas sin actividad
const MAX_PASSES = 2;                    // pasos permitidos por jugador
const MAX_PLAYERS = 2;

// Preguntas y retos. Contenido flirteante y sugerente entre adultos que consienten;
// nada explícito. Cada nivel sube la intensidad.
const CARDS = {
  suave: {
    verdad: [
      '¿Qué fue lo primero que te enamoró de mí?',
      '¿Cuál es tu recuerdo favorito de nosotros dos?',
      '¿Qué detalle pequeño hago que te derrite?',
      '¿Cuándo sentiste por primera vez que yo era tu persona?',
      '¿Qué te gustaría que hiciéramos juntos este mes?',
      '¿Qué palabra te hace sentir más querido/a?',
    ],
    reto: [
      'Dime en voz alta algo que admires de mí.',
      'Dame una caricia en la mano durante 30 segundos sin hablar.',
      'Imita mi risa favorita.',
      'Mándame una foto con la cara que pones cuando me ves.',
      'Escribe un mensaje de 3 frases para mí, ahora mismo.',
      'Abrázame fuerte durante 20 segundos.',
    ],
  },
  picante: {
    verdad: [
      '¿Cuál fue la primera vez que me miraste con otros ojos?',
      '¿Qué parte de mi cuerpo te gusta más y por qué?',
      '¿Qué fue lo más atrevido que has pensado mientras nos besábamos?',
      '¿Qué fantasía romántica nunca me has contado?',
      '¿Qué fue lo último que te hizo sonrojar de mí?',
      '¿Qué te pone nervioso/a cuando te toco?',
    ],
    reto: [
      'Dame un beso de 10 segundos, sin usar las manos.',
      'Susúrrame al oído lo que te gustaría hacerme mañana.',
      'Dame un masaje de 1 minuto en los hombros.',
      'Envíame un audio de 15 segundos diciéndome algo que no le dirías a nadie más.',
      'Descríbeme con tres palabras cómo te gusta que te bese.',
      'Bésame el cuello durante 20 segundos.',
    ],
  },
  muy_picante: {
    verdad: [
      '¿Qué parte de mi cuerpo te gustaría recorrer con la boca esta noche?',
      '¿Qué fantasía tuya conmigo te da un poco de vergüenza admitir?',
      '¿Qué prenda mía te gustaría verme puesta solo para ti?',
      '¿En qué momento del día te pones más ansioso/a por tocarme?',
      '¿Qué te gustaría que te susurrara mientras te quito la ropa?',
      '¿Qué sueño erótico conmigo te ha despertado con ganas?',
      '¿Cómo te gusta que te toquen? Descríbelo con detalle, sin filtro.',
      '¿Dónde te gustaría que nos pillaran en un momento travieso, aunque sea una fantasía?',
    ],
    reto: [
      'Susúrrame, con la voz más baja que tengas, lo que quieres que te haga antes de dormir.',
      'Dame un beso en el cuello y dime en qué parte lo sentiste más.',
      'Hazme una caricia lenta en la espalda durante 1 minuto, sin prisa.',
      'Elige una prenda mía y quítamela tú, despacio, mientras me miras.',
      'Mírame a los ojos 30 segundos y luego bésame como si fuera la última vez.',
      'Escribe en el chat el lugar de la casa donde más te gustaría estar conmigo esta noche.',
      'Dame una mordida suave en el labio inferior como premio.',
      'Déjame elegir un lugar de tu cuerpo para besar durante 20 segundos, si los dos estamos de acuerdo.',
    ],
  },
};

const LEVEL_LABELS = { suave: 'Suave', picante: 'Picante', muy_picante: 'Muy picante' };

const rooms = new Map();

function newCode() {
  let code;
  do {
    code = crypto.randomBytes(3).toString('hex').toUpperCase();
  } while (rooms.has(code));
  return code;
}

function cleanName(name) {
  return String(name || '').replace(/\s+/g, ' ').trim().slice(0, 20);
}

function createRoom() {
  const room = {
    code: newCode(),
    level: 'picante',
    players: [],
    turn: 0,
    card: null,      // { type, text } o null
    used: new Set(), // textos ya salidos, para no repetir
    passes: {},      // playerId -> pasos usados
    history: [],     // { player, type, text, result }
    updatedAt: Date.now(),
  };
  rooms.set(room.code, room);
  return room;
}

function addPlayer(room, name) {
  const player = { id: crypto.randomBytes(8).toString('hex'), name };
  room.players.push(player);
  room.updatedAt = Date.now();
  return player;
}

function getRoom(code) {
  const room = rooms.get(String(code || '').toUpperCase());
  if (!room) return null;
  if (Date.now() - room.updatedAt > ROOM_TTL_MS) {
    rooms.delete(room.code);
    return null;
  }
  return room;
}

function findPlayer(room, playerId) {
  return room.players.find((p) => p.id === playerId) || null;
}

function currentPlayer(room) {
  return room.players.length ? room.players[room.turn % room.players.length] : null;
}

function drawCard(room, type) {
  const pool = CARDS[room.level][type];
  // Si ya salieron todas las de este tipo, vuelven a entrar al mazo.
  if (pool.every((t) => room.used.has(t))) pool.forEach((t) => room.used.delete(t));
  const available = pool.filter((t) => !room.used.has(t));
  const text = available[Math.floor(Math.random() * available.length)];
  room.used.add(text);
  return { type, text };
}

function publicState(room, viewerId) {
  const turnPlayer = currentPlayer(room);
  return {
    code: room.code,
    level: room.level,
    levelLabel: LEVEL_LABELS[room.level],
    levels: Object.entries(LEVEL_LABELS).map(([id, label]) => ({ id, label })),
    players: room.players.map((p) => ({ id: p.id, name: p.name })),
    started: room.players.length >= MAX_PLAYERS,
    turnPlayerId: turnPlayer ? turnPlayer.id : null,
    turnPlayerName: turnPlayer ? turnPlayer.name : null,
    card: room.card,
    passesLeft: MAX_PASSES - (room.passes[viewerId] || 0),
    you: viewerId,
    history: room.history.slice(-8).reverse(),
  };
}

function send(res, status, data) {
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
  });
  res.end(JSON.stringify(data));
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    let raw = '';
    req.on('data', (chunk) => {
      raw += chunk;
      if (raw.length > 100000) {
        reject(new Error('too_large'));
        req.destroy();
      }
    });
    req.on('end', () => {
      try {
        resolve(raw ? JSON.parse(raw) : {});
      } catch {
        reject(new Error('bad_json'));
      }
    });
    req.on('error', reject);
  });
}

async function handleApi(req, res, url, parts) {
  // POST /api/rooms  -> crea sala
  if (req.method === 'POST' && parts.length === 1 && parts[0] === 'rooms') {
    const body = await readBody(req);
    const name = cleanName(body.name);
    if (!name) return send(res, 400, { error: 'Escribe tu nombre.' });
    const room = createRoom();
    if (CARDS[body.level]) room.level = body.level;
    const player = addPlayer(room, name);
    return send(res, 201, { code: room.code, playerId: player.id, state: publicState(room, player.id) });
  }

  if (parts[0] !== 'rooms' || !parts[1]) return send(res, 404, { error: 'No encontrado.' });

  const room = getRoom(parts[1]);
  if (!room) return send(res, 404, { error: 'La sala no existe o expiró.' });

  // GET /api/rooms/:code?player=ID  -> estado (para sondeo desde el celular)
  if (req.method === 'GET' && parts.length === 2) {
    const playerId = url.searchParams.get('player');
    if (!findPlayer(room, playerId)) return send(res, 403, { error: 'Jugador no válido en esta sala.' });
    return send(res, 200, publicState(room, playerId));
  }

  if (req.method !== 'POST' || parts.length !== 3) return send(res, 405, { error: 'Método no permitido.' });

  const action = parts[2];
  const body = await readBody(req);

  if (action === 'join') {
    const name = cleanName(body.name);
    if (!name) return send(res, 400, { error: 'Escribe tu nombre.' });
    if (room.players.length >= MAX_PLAYERS) return send(res, 409, { error: 'La sala ya está llena.' });
    const player = addPlayer(room, name);
    return send(res, 200, { playerId: player.id, state: publicState(room, player.id) });
  }

  // Las acciones siguientes requieren un jugador válido
  const player = findPlayer(room, body.playerId);
  if (!player) return send(res, 403, { error: 'Jugador no válido en esta sala.' });

  if (action === 'level') {
    if (!CARDS[body.level]) return send(res, 400, { error: 'Nivel no válido.' });
    room.level = body.level;
    room.updatedAt = Date.now();
    return send(res, 200, publicState(room, player.id));
  }

  if (action === 'choose') {
    if (room.players.length < MAX_PLAYERS) return send(res, 409, { error: 'Esperando a tu pareja.' });
    if (currentPlayer(room).id !== player.id) return send(res, 409, { error: 'No es tu turno.' });
    if (room.card) return send(res, 409, { error: 'Ya hay un reto en curso.' });
    if (!['verdad', 'reto'].includes(body.type)) return send(res, 400, { error: 'Elige verdad o reto.' });
    room.card = { ...drawCard(room, body.type), by: player.name };
    room.updatedAt = Date.now();
    return send(res, 200, publicState(room, player.id));
  }

  if (action === 'done' || action === 'pass') {
    if (!room.card) return send(res, 409, { error: 'No hay nada que responder.' });
    if (currentPlayer(room).id !== player.id) return send(res, 409, { error: 'No es tu turno.' });
    if (action === 'pass') {
      const used = room.passes[player.id] || 0;
      if (used >= MAX_PASSES) return send(res, 409, { error: 'Ya no te quedan pasos.' });
      room.passes[player.id] = used + 1;
    }
    room.history.push({
      player: player.name,
      type: room.card.type,
      text: room.card.text,
      result: action === 'done' ? 'cumplido' : 'pasó',
    });
    room.card = null;
    room.turn += 1;
    room.updatedAt = Date.now();
    return send(res, 200, publicState(room, player.id));
  }

  return send(res, 404, { error: 'Acción no encontrada.' });
}

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.png': 'image/png',
  '.svg': 'image/svg+xml',
};

function serveStatic(res, pathname) {
  const rel = pathname === '/' ? 'index.html' : decodeURIComponent(pathname).replace(/^\/+/, '');
  const file = path.normalize(path.join(PUBLIC_DIR, rel));
  if (!file.startsWith(PUBLIC_DIR)) {
    res.writeHead(403);
    return res.end();
  }
  fs.readFile(file, (err, data) => {
    if (err) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      return res.end('No encontrado');
    }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream' });
    res.end(data);
  });
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
  if (req.method === 'OPTIONS') return send(res, 204, {});
  try {
    if (url.pathname.startsWith('/api/')) {
      const parts = url.pathname.split('/').filter(Boolean).slice(1);
      return await handleApi(req, res, url, parts);
    }
    return serveStatic(res, url.pathname);
  } catch (err) {
    if (err.message === 'bad_json') return send(res, 400, { error: 'Datos inválidos.' });
    if (err.message === 'too_large') return send(res, 413, { error: 'Solicitud muy grande.' });
    console.error(err);
    return send(res, 500, { error: 'Error del servidor.' });
  }
});

// Limpia salas vencidas cada 10 minutos
setInterval(() => {
  for (const code of [...rooms.keys()]) getRoom(code);
}, 10 * 60 * 1000).unref();

server.listen(PORT, () => {
  console.log(`Pareja Picante lista en http://localhost:${PORT}`);
});
