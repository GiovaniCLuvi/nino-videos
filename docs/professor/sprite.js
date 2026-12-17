// O Professor Pixel e a sala dele, desenhados em pixel inteiro num canvas pequeno (192x112),
// ampliado com image-rendering: pixelated. Sem imagem externa: tudo é código.
// Estados: parado, pensando, falando, comemorando, cocando (errou), dormindo.

export const COR = {
  k: '#0b0d12', K: '#161b24', d: '#252d3a', m: '#3b4657', g: '#687487', l: '#a6b0bf', w: '#eef2f6',
  b: '#2a1c16', B: '#4b3327', o: '#73503a', O: '#9c7354', c: '#cfa982',
  1: '#4f6600', v: '#c8ff00', 3: '#efffb0', 7: '#0f4d2b', 8: '#23a35a', 9: '#8fe3a8',
  y: '#3478f6', z: '#a8c7ff', R: '#6b1622', r: '#e5484d', s: '#ff8a65', Y: '#ffd75e', p: '#f1c09a', n: '#10183a', a: '#8ea6bd', 5: '#7b5cd6',
};

export const LARG = 192, ALT = 112;
// área do quadro-negro na cena (o app escreve por cima em HTML)
export const QUADRO = { x: 10, y: 10, w: 92, h: 50 };

const espelhar = linhas => linhas.map(l => l + [...l].reverse().join(''));

// cabeça 16x15 (metade esquerda espelhada). h/H cabelo, s pele, S sombra, b sobrancelha, k armação, g lente, e olho
const CABECA = espelhar([
  '....hHHh',
  '..hHHHHH',
  '.hHHHHss',
  '.hHsssss',
  '.hsbbbss',
  '.skkkkkk',
  'Sskgegks',
  'Sskgggks',
  '.skkkkks',
  '.ssssssS',
  '.sssmmmm',
  '.Sssssss',
  '..Ssssss',
  '...SSsss',
  '.....SSS',
]);

// tronco 22 de largura (metade esquerda espelhada): o paletó, O destaque, w camisa, v gravata
const TRONCO = espelhar([
  '........owv',
  '......ooowv',
  '....ooooowv',
  '...oOooooOw',
  '..oOoooooOw',
  '..oOoooooow',
  '..ooooooooO',
  '..ooooooooo',
  '..ooooooooo',
  '..ooooooooo',
  '..ooooooooo',
  '..ooooooooo',
]);

const MAPA = { h: COR.l, H: COR.w, s: COR.p, S: COR.c, b: COR.g, k: COR.k, g: '#9fb9dc', e: COR.k, m: COR.l, o: COR.o, O: COR.O, w: COR.w, v: COR.v };

function grade(ctx, linhas, x0, y0, troca = {}) {
  for (let y = 0; y < linhas.length; y++) for (let x = 0; x < linhas[y].length; x++) {
    const ch = linhas[y][x];
    if (ch === '.') continue;
    const cor = troca[ch] !== undefined ? troca[ch] : MAPA[ch];
    if (!cor) continue;
    ctx.fillStyle = cor; ctx.fillRect(x0 + x, y0 + y, 1, 1);
  }
}

function r(ctx, c, x, y, w = 1, h = 1) { ctx.fillStyle = COR[c] || c; ctx.fillRect(Math.round(x), Math.round(y), w, h); }

// letras 3x5 pra escrever no quadro e no Zzz
const FONTE = {
  Z: ['111', '001', '010', '100', '111'], z: ['000', '111', '010', '100', '111'], '?': ['111', '001', '011', '000', '010'],
  '!': ['010', '010', '010', '000', '010'], '.': ['000', '000', '000', '000', '010'],
};
function letra(ctx, ch, x, y, cor) {
  const f = FONTE[ch]; if (!f) return;
  for (let j = 0; j < 5; j++) for (let i = 0; i < 3; i++) if (f[j][i] === '1') r(ctx, cor, x + i, y + j);
}

function fundo(ctx, t, noite) {
  // parede
  r(ctx, 'K', 0, 0, LARG, ALT);
  for (let y = 6; y < 84; y += 8) for (let x = (y / 8) % 2 ? 0 : 12; x < LARG; x += 24) r(ctx, '#1a2030', x, y, 22, 1);
  // rodapé e chão
  r(ctx, 'b', 0, 84, LARG, 2);
  r(ctx, 'B', 0, 86, LARG, ALT - 86);
  for (let x = 0; x < LARG; x += 16) r(ctx, 'b', x, 86, 1, ALT - 86);
  for (let y = 92; y < ALT; y += 7) r(ctx, '#3f2a20', 0, y, LARG, 1);
  // quadro-negro
  const q = QUADRO;
  r(ctx, 'b', q.x - 3, q.y - 3, q.w + 6, q.h + 6);
  r(ctx, 'O', q.x - 2, q.y - 2, q.w + 4, q.h + 4);
  r(ctx, 'o', q.x - 1, q.y - 1, q.w + 2, q.h + 2);
  r(ctx, '#123d27', q.x, q.y, q.w, q.h);
  r(ctx, '#174a30', q.x + 3, q.y + 3, 30, 8); r(ctx, '#174a30', q.x + 50, q.y + 30, 34, 10);
  r(ctx, 'o', q.x - 1, q.y + q.h + 2, q.w + 2, 2); // calha do giz
  r(ctx, 'w', q.x + 8, q.y + q.h + 1, 4, 1); r(ctx, 'v', q.x + 14, q.y + q.h + 1, 3, 1); r(ctx, 'Y', q.x + 76, q.y + q.h + 1, 5, 1);
  // janela
  const jx = 152, jy = 10, jw = 30, jh = 34;
  r(ctx, 'b', jx - 2, jy - 2, jw + 4, jh + 4);
  r(ctx, noite ? 'n' : '#3d6aa8', jx, jy, jw, jh);
  if (noite) {
    r(ctx, 'Y', jx + 19, jy + 5, 5, 5); r(ctx, 'n', jx + 21, jy + 5, 3, 3);
    const brilho = Math.floor(t / 700) % 3;
    [[4, 6], [10, 20], [24, 26], [6, 28], [15, 12]].forEach(([sx, sy], i) => r(ctx, i % 3 === brilho ? 'w' : 'g', jx + sx, jy + sy));
  } else {
    r(ctx, 'w', jx + 4, jy + 8, 9, 3); r(ctx, 'w', jx + 7, jy + 6, 5, 2); r(ctx, 'Y', jx + 20, jy + 4, 6, 6);
  }
  r(ctx, 'O', jx + jw / 2 - 1, jy, 2, jh); r(ctx, 'O', jx, jy + jh / 2 - 1, jw, 2);
  r(ctx, 'O', jx - 3, jy + jh + 2, jw + 6, 2);
  // relógio
  r(ctx, 'd', 134, 12, 12, 12); r(ctx, 'w', 135, 13, 10, 10); r(ctx, 'k', 139, 15, 1, 4); r(ctx, 'k', 139, 18, 3, 1);
  // estante
  r(ctx, 'b', 4, 66, 26, 20); r(ctx, 'o', 5, 67, 24, 18); r(ctx, 'b', 5, 75, 24, 1);
  [['r', 7], ['y', 10], ['v', 13], ['5', 16], ['Y', 20]].forEach(([c, x], i) => r(ctx, c, x, 69 + (i % 2), 2, 6 - (i % 2)));
  [['8', 8], ['s', 11], ['z', 15], ['O', 18], ['r', 22]].forEach(([c, x], i) => r(ctx, c, x, 77 + (i % 2), 3, 7 - (i % 2)));
}

function mesa(ctx, t, estado) {
  const x = 64, y = 74, w = 96;
  r(ctx, 'b', x - 2, y - 1, w + 4, 4);
  r(ctx, 'O', x - 1, y, w + 2, 2);
  r(ctx, 'o', x, y + 3, w, 22);
  r(ctx, 'B', x, y + 3, w, 1);
  r(ctx, 'b', x + 34, y + 9, 28, 8); r(ctx, 'O', x + 35, y + 10, 26, 6); r(ctx, 'k', x + 47, y + 12, 2, 2);
  r(ctx, 'B', x + 4, y + 6, 2, 16); r(ctx, 'B', x + w - 6, y + 6, 2, 16);
  // livros
  r(ctx, 'R', x + 4, y - 4, 18, 3); r(ctx, '#17306e', x + 5, y - 7, 16, 3); r(ctx, '1', x + 3, y - 10, 19, 3);
  r(ctx, 'w', x + 20, y - 4, 1, 3); r(ctx, 'w', x + 19, y - 7, 1, 3); r(ctx, 'w', x + 20, y - 10, 1, 3);
  // maçã
  r(ctx, 'r', x + 9, y - 15, 6, 5); r(ctx, 'R', x + 9, y - 11, 6, 1); r(ctx, '8', x + 12, y - 17, 2, 2);
  // caneca com vapor
  const cx = x + w - 18;
  r(ctx, 'w', cx, y - 8, 9, 8); r(ctx, 'v', cx, y - 5, 9, 2); r(ctx, 'w', cx + 9, y - 6, 2, 1); r(ctx, 'w', cx + 10, y - 6, 1, 4); r(ctx, 'w', cx + 9, y - 3, 2, 1);
  if (estado !== 'dormindo') {
    const f = Math.floor(t / 400) % 3;
    r(ctx, 'g', cx + 2 + (f === 1 ? 1 : 0), y - 12 - f, 1, 2); r(ctx, 'g', cx + 5 - (f === 2 ? 1 : 0), y - 14 + (f % 2), 1, 2);
  }
  // planta
  const px = 170;
  r(ctx, 'o', px, 92, 12, 10); r(ctx, 'B', px, 92, 12, 2); r(ctx, 'O', px + 1, 94, 1, 7);
  [[3, 84], [6, 80], [9, 85], [1, 88], [10, 89], [5, 86]].forEach(([dx, dy]) => r(ctx, '8', px + dx, dy, 2, 6));
  r(ctx, '9', px + 6, 80, 1, 3); r(ctx, '9', px + 3, 84, 1, 2);
}

// O professor é desenhado numa tela própria (96x48) e ampliado 2x na cena: fica perto da "câmera".
const PROF_ESCALA = 2, PROF_X = 20, PROF_Y = -6;
function professor(ctx, t, estado) {
  const cx = 48; // centro na tela própria
  let bob = 0;
  if (estado === 'parado' || estado === 'pensando') bob = Math.floor(t / 900) % 2;
  if (estado === 'falando') bob = Math.floor(t / 260) % 2 && Math.floor(t / 1300) % 2 ? 1 : 0;
  if (estado === 'comemorando') bob = -[0, 3, 5, 3][Math.floor(t / 110) % 4];
  const dorme = estado === 'dormindo';
  const hy = 14 + bob + (dorme ? 3 : 0), hx = cx - 8;
  const by = 14 + 15 + bob;
  // braços atrás do tronco (pra cima)
  const manga = (x, y, w, h) => { r(ctx, 'b', x - 1, y - 1, w + 2, h + 2); r(ctx, 'o', x, y, w, h); };
  const mao = (x, y) => { r(ctx, 'c', x - 1, y - 1, 5, 5); r(ctx, 'p', x, y, 3, 3); };
  if (estado === 'comemorando') {
    manga(cx - 15, by - 12, 3, 14); manga(cx + 12, by - 12, 3, 14);
    mao(cx - 15, by - 16); mao(cx + 12, by - 16);
  }
  // tronco
  grade(ctx, TRONCO, cx - 11, by);
  r(ctx, 'b', cx - 9, by, 1, 1); r(ctx, 'b', cx + 8, by, 1, 1);
  // cabeça
  const piscando = !dorme && (t % 4200 < 140);
  const troca = {};
  if (dorme || piscando) { troca.e = '#9fb9dc'; }
  grade(ctx, CABECA, hx, hy, troca);
  if (estado === 'pensando') { r(ctx, '#9fb9dc', hx + 4, hy + 6); r(ctx, '#9fb9dc', hx + 11, hy + 6); r(ctx, 'k', hx + 3, hy + 6); r(ctx, 'k', hx + 10, hy + 6); }
  if (dorme || piscando) { r(ctx, 'k', hx + 3, hy + 6, 3, 1); r(ctx, 'k', hx + 10, hy + 6, 3, 1); }
  // boca
  const bx = hx + 6, my = hy + 11;
  if (estado === 'falando') {
    const ab = Math.floor(t / 150) % 3;
    if (ab === 0) r(ctx, 'R', bx + 1, my, 2, 1);
    else { r(ctx, 'k', bx, my, 4, ab === 1 ? 2 : 3); r(ctx, 'R', bx + 1, my + 1, 2, ab === 1 ? 1 : 2); }
  } else if (estado === 'comemorando') { r(ctx, 'k', bx - 1, my, 6, 2); r(ctx, 'w', bx, my, 4, 1); r(ctx, 'R', bx + 1, my + 1, 2, 1); }
  else if (estado === 'cocando') { r(ctx, 'k', bx, my + 1, 4, 1); r(ctx, 'k', bx + 3, my, 1, 1); }
  else if (dorme) { r(ctx, 'k', bx + 1, my, 2, 2); }
  else { r(ctx, 'k', bx, my, 1, 1); r(ctx, 'k', bx + 1, my + 1, 2, 1); r(ctx, 'k', bx + 3, my, 1, 1); }
  // braços na frente
  if (estado === 'falando') {
    // aponta pro quadro (esquerda) com giz
    const g = Math.floor(t / 700) % 2;
    manga(cx - 24, by + 3 - g, 14, 3); mao(cx - 28, by + 3 - g); r(ctx, 'w', cx - 31, by + 3 - g, 3, 1);
    manga(cx + 9, by + 4, 3, 10);
  } else if (estado === 'cocando') {
    manga(cx + 9, by - 2, 3, 6); manga(cx + 6, by - 6, 6, 3); mao(cx + 5, hy + 1 + (Math.floor(t / 160) % 2));
    manga(cx - 12, by + 4, 3, 10);
  } else if (estado === 'pensando') {
    manga(cx - 2, by + 6, 10, 3); manga(cx - 3, by, 3, 8); mao(cx - 3, hy + 13);
    manga(cx + 9, by + 4, 3, 10);
  } else if (estado !== 'comemorando') {
    manga(cx - 12, by + 4, 3, 10); manga(cx + 9, by + 4, 3, 10);
  }
  // efeitos
  if (estado === 'pensando') {
    const n = Math.floor(t / 350) % 4;
    for (let i = 0; i < n; i++) r(ctx, 'w', hx + 18 + i * 4, hy - 2, 2, 2);
  }
  if (estado === 'cocando') letra(ctx, '?', hx + 18, hy - 6 + (Math.floor(t / 300) % 2), COR.Y);
  if (dorme) {
    const f = (t / 60) % 40;
    letra(ctx, 'z', hx + 16 + f / 6, hy - 2 - f / 3, COR.z);
    letra(ctx, 'Z', hx + 22 + ((f + 20) % 40) / 6, hy - 5 - ((f + 20) % 40) / 3, COR.z);
  }
}

function confete(ctx, t, desde) {
  const dt = t - desde;
  if (dt > 1800) return;
  const cores = ['v', 'Y', 's', 'z', '9', 'w'];
  for (let i = 0; i < 26; i++) {
    const ang = (i / 26) * Math.PI * 2 + i;
    const vel = 30 + (i * 37) % 40;
    const x = 116 + Math.cos(ang) * vel * dt / 1000;
    const y = 30 - Math.abs(Math.sin(ang)) * vel * dt / 1000 + 40 * Math.pow(dt / 1000, 2);
    r(ctx, cores[i % cores.length], x, y, 2, 2);
  }
}

export class Cena {
  constructor(canvas) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    canvas.width = LARG; canvas.height = ALT;
    this.estado = 'parado';
    this.desde = 0;
    this.noite = true;
    this.rodando = false;
    this.reduzido = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    this._loop = this._loop.bind(this);
  }
  set(estado) {
    if (estado === this.estado) return;
    this.estado = estado; this.desde = performance.now();
    if (this.reduzido) this.desenhar(performance.now());
  }
  iniciar() {
    const h = new Date().getHours(); this.noite = h < 6 || h >= 18;
    if (this.rodando) return; this.rodando = true;
    if (this.reduzido) { this.desenhar(0); return; }
    requestAnimationFrame(this._loop);
  }
  parar() { this.rodando = false; }
  _loop(t) {
    if (!this.rodando) return;
    if (!this._ult || t - this._ult > 1000 / 12) { this._ult = t; this.desenhar(t); }
    requestAnimationFrame(this._loop);
  }
  desenhar(t) {
    const ctx = this.ctx;
    ctx.imageSmoothingEnabled = false;
    fundo(ctx, t, this.noite);
    if (!this.p) { this.p = document.createElement('canvas'); this.p.width = 96; this.p.height = 48; this.pc = this.p.getContext('2d'); }
    this.pc.clearRect(0, 0, 96, 48);
    professor(this.pc, t, this.estado);
    ctx.drawImage(this.p, PROF_X, PROF_Y, 96 * PROF_ESCALA, 48 * PROF_ESCALA);
    mesa(ctx, t, this.estado);
    if (this.estado === 'comemorando') confete(ctx, t, this.desde);
  }
}
