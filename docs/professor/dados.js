// Estado do Professor Pixel: disciplinas, aulas, cartões, respostas e configuração.
// Fica no navegador (IndexedDB pro estado e pro texto das aulas; localStorage pra config e chave).

import { cartaoNovo, revisar, vencido } from './srs.js';

const TZ = 'America/Sao_Paulo';
const CHAVE_CFG = 'professor-pixel:config';

// ---------------------------------------------------------------------------
// Dias (contados no calendário de Brasília)
// ---------------------------------------------------------------------------
export function diaReal(d = new Date()) {
  const p = new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit' }).format(d);
  const [a, m, dd] = p.split('-').map(Number);
  return Math.round(Date.UTC(a, m - 1, dd) / 86400000);
}
export function dataDoDia(n) { return new Date(n * 86400000 + 12 * 3600000); }
export function textoData(n) {
  return new Intl.DateTimeFormat('pt-BR', { timeZone: 'UTC', weekday: 'short', day: '2-digit', month: '2-digit' }).format(new Date(n * 86400000)).replace('.', '');
}
export function isoDoDia(n) { return new Date(n * 86400000).toISOString().slice(0, 10); }
export function diaDoIso(s) { const [a, m, d] = String(s).split('-').map(Number); return a ? Math.round(Date.UTC(a, m - 1, d) / 86400000) : null; }

// ---------------------------------------------------------------------------
// Configuração (a chave da IA mora aqui, só neste navegador)
// ---------------------------------------------------------------------------
export const CFG_PADRAO = { provedor: 'manual', chave: '', modelo: '', voz: false, velocidade: 1.05, novosPorDia: 20, offsetDias: 0, nome: 'Gio' };
export function lerConfig() {
  try { return { ...CFG_PADRAO, ...JSON.parse(localStorage.getItem(CHAVE_CFG) || '{}') }; } catch { return { ...CFG_PADRAO }; }
}
export function salvarConfig(c) { localStorage.setItem(CHAVE_CFG, JSON.stringify(c)); }

// ---------------------------------------------------------------------------
// IndexedDB mínimo (chave-valor)
// ---------------------------------------------------------------------------
let _db;
function abrir() {
  if (_db) return _db;
  _db = new Promise((ok, erro) => {
    const r = indexedDB.open('professor-pixel', 1);
    r.onupgradeneeded = () => r.result.createObjectStore('kv');
    r.onsuccess = () => ok(r.result);
    r.onerror = () => erro(r.error);
  });
  return _db;
}
export async function kvLer(k) {
  const db = await abrir();
  return new Promise((ok, erro) => { const r = db.transaction('kv').objectStore('kv').get(k); r.onsuccess = () => ok(r.result); r.onerror = () => erro(r.error); });
}
export async function kvGravar(k, v) {
  const db = await abrir();
  return new Promise((ok, erro) => { const t = db.transaction('kv', 'readwrite'); t.objectStore('kv').put(v, k); t.oncomplete = () => ok(); t.onerror = () => erro(t.error); });
}
export async function kvApagar(k) {
  const db = await abrir();
  return new Promise((ok, erro) => { const t = db.transaction('kv', 'readwrite'); t.objectStore('kv').delete(k); t.oncomplete = () => ok(); t.onerror = () => erro(t.error); });
}
export async function kvChaves() {
  const db = await abrir();
  return new Promise((ok, erro) => { const r = db.transaction('kv').objectStore('kv').getAllKeys(); r.onsuccess = () => ok(r.result); r.onerror = () => erro(r.error); });
}

// ---------------------------------------------------------------------------
// Estado
// ---------------------------------------------------------------------------
export const CORES_DISC = ['#c8ff00', '#8fe3a8', '#a8c7ff', '#ffd75e', '#ff8a65', '#c3b4f7', '#e5484d'];

export function estadoVazio() {
  return { versao: 1, disciplinas: [], aulas: [], cartoes: [], qstats: {}, respostas: [], dias: {}, chat: {}, criado: Date.now() };
}

export const uid = (p = '') => p + Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

export function acharDisciplina(E, nome) {
  const n = String(nome || '').trim();
  if (!n) return null;
  let d = E.disciplinas.find(x => x.nome.toLowerCase() === n.toLowerCase());
  if (!d) { d = { id: uid('d'), nome: n, cor: CORES_DISC[E.disciplinas.length % CORES_DISC.length] }; E.disciplinas.push(d); }
  return d;
}

export function novaAula(E, { disciplinaId, titulo, data, fontes, pacote, demo }) {
  const a = { id: uid('a'), disciplinaId, titulo, data: data || null, criada: Date.now(), fontes: fontes || [], pacote, demo: !!demo,
    progresso: { bloco: 0, etapa: 'pre', feita: false, checagem: false, explicacao: null, recordacao: null } };
  E.aulas.push(a);
  return a;
}

/** Status pra mostrar: nova, andamento, feita. */
export function statusAula(a) {
  if (a.progresso.feita) return 'feita';
  if (a.progresso.bloco > 0 || a.progresso.etapa !== 'pre') return 'andamento';
  return 'nova';
}

/** Coloca os cartões da aula no baralho (uma vez só). */
export function cartoesParaDeck(E, a, hoje) {
  let n = 0;
  a.pacote.flashcards.forEach((f, i) => {
    const id = a.id + ':c' + i;
    if (E.cartoes.some(c => c.id === id)) return;
    E.cartoes.push({ id, aulaId: a.id, frente: f.frente, verso: f.verso, fonte: f.fonte, srs: cartaoNovo(hoje), criado: hoje });
    n++;
  });
  return n;
}

/** Questão errada vira cartão (pra voltar espaçada). */
export function questaoParaCartao(E, item, hoje) {
  const id = 'q:' + item.qid;
  if (E.cartoes.some(c => c.id === id)) return false;
  const q = item.q;
  let verso = '';
  if (q.tipo === 'multipla') verso = q.alternativas[q.correta];
  else if (q.tipo === 'vf') verso = q.correta ? 'Verdadeiro' : 'Falso';
  else verso = q.correta;
  if (q.explicacao) verso = q.explicacao.toLowerCase().startsWith(verso.toLowerCase()) ? q.explicacao : verso + ' — ' + q.explicacao;
  const frente = q.tipo === 'vf' ? 'Verdadeiro ou falso: ' + q.enunciado : q.enunciado;
  E.cartoes.push({ id, aulaId: item.aulaId, frente, verso, fonte: q.fonte, srs: cartaoNovo(hoje), criado: hoje, deErro: true });
  return true;
}

export function marcarDia(E, hoje, campo, valor = 1) {
  const d = E.dias[hoje] || (E.dias[hoje] = { cartoes: 0, cAcertos: 0, questoes: 0, qAcertos: 0, novos: 0, minutos: 0 });
  d[campo] = (d[campo] || 0) + valor;
}

export function registrarResposta(E, { qid, aulaId, acertou, confianca, modo }, hoje) {
  const s = E.qstats[qid] || (E.qstats[qid] = { tent: 0, acertos: 0, seguidas: 0, ultima: null, erroConfiante: false, ultimoErro: null });
  s.tent++;
  const ok = acertou >= 1;
  if (ok) { s.acertos++; s.seguidas++; } else { s.seguidas = 0; s.ultimoErro = hoje; }
  s.erroConfiante = !ok && confianca === 3 ? true : ok ? false : s.erroConfiante;
  s.ultima = hoje;
  E.respostas.push({ qid, aulaId, acertou, confianca, dia: hoje, modo });
  if (E.respostas.length > 3000) E.respostas.splice(0, E.respostas.length - 3000);
  marcarDia(E, hoje, 'questoes');
  if (ok) marcarDia(E, hoje, 'qAcertos');
}

export function avaliarCartao(E, cartao, nota, hoje) {
  const novo = !cartao.srs.reps;
  cartao.srs = revisar(cartao.srs, nota, hoje);
  marcarDia(E, hoje, 'cartoes');
  if (nota >= 2) marcarDia(E, hoje, 'cAcertos');
  if (novo) marcarDia(E, hoje, 'novos');
}

/** Cartões pra hoje: vencidos já vistos + novos até o limite diário. */
export function cartoesDeHoje(E, hoje, novosPorDia = 20, aulaId = null) {
  const doDia = E.cartoes.filter(c => (!aulaId || c.aulaId === aulaId) && vencido(c.srs, hoje));
  const vistos = doDia.filter(c => c.srs.reps > 0).sort((a, b) => a.srs.proxima - b.srs.proxima);
  const jaNovos = (E.dias[hoje] && E.dias[hoje].novos) || 0;
  const novos = doDia.filter(c => !c.srs.reps).sort((a, b) => (b.deErro ? 1 : 0) - (a.deErro ? 1 : 0) || a.criado - b.criado).slice(0, Math.max(0, novosPorDia - jaNovos));
  return [...vistos, ...novos];
}

export function sequencia(E, hoje) {
  let n = 0;
  let d = hoje;
  const ativo = x => E.dias[x] && (E.dias[x].cartoes || E.dias[x].questoes || E.dias[x].minutos);
  if (!ativo(d)) d--;
  while (ativo(d)) { n++; d--; }
  return n;
}

/** Todas as questões (banco + checagens) das aulas já estudadas. */
export function bancoQuestoes(E, { aulaId = null, soEstudadas = true } = {}) {
  const out = [];
  for (const a of E.aulas) {
    if (aulaId && a.id !== aulaId) continue;
    if (soEstudadas && !aulaId && statusAula(a) === 'nova') continue;
    a.pacote.questoes.forEach((q, i) => out.push({ q, qid: a.id + ':q' + i, aulaId: a.id }));
    a.pacote.blocos.forEach((b, i) => { if (b.checagem) out.push({ q: b.checagem, qid: a.id + ':b' + i, aulaId: a.id }); });
  }
  return out;
}

function pesoQuestao(E, qid, hoje) {
  const s = E.qstats[qid];
  if (!s) return 1.2;
  if (s.ultima === hoje) return 0.05;
  let w = 1;
  if (s.erroConfiante) w = 4;
  else if (s.seguidas === 0) w = 3;
  else if (s.seguidas >= 3) w = 0.3;
  else if (s.seguidas >= 2) w = 0.5;
  return w;
}

/**
 * Prova surpresa intercalada: mistura aulas (e disciplinas), puxa mais do que você errou
 * (principalmente erro com certeza), e evita duas seguidas da mesma aula.
 */
export function montarProva(E, hoje, n = 5, rnd = Math.random, aulaId = null) {
  const banco = bancoQuestoes(E, { aulaId });
  if (!banco.length) return [];
  const pool = banco.map(it => ({ ...it, w: pesoQuestao(E, it.qid, hoje) }));
  const escolhidas = [];
  const sortear = lista => {
    const tot = lista.reduce((s, x) => s + x.w, 0);
    let r = rnd() * tot;
    for (const x of lista) { r -= x.w; if (r <= 0) return x; }
    return lista[lista.length - 1];
  };
  // garante 1 de resposta curta se existir
  const curtas = pool.filter(x => x.q.tipo === 'curta');
  if (curtas.length && n >= 4) { const c = sortear(curtas); escolhidas.push(c); pool.splice(pool.indexOf(c), 1); }
  while (escolhidas.length < n && pool.length) {
    const usadas = new Set(escolhidas.map(x => x.aulaId));
    const aulasNoPool = new Set(pool.map(x => x.aulaId));
    // intercalar: prefere aula ainda não usada, enquanto houver
    const teto = Math.ceil(n / 2);
    const conta = id => escolhidas.filter(x => x.aulaId === id).length;
    let cand = pool.filter(x => !usadas.has(x.aulaId));
    if (!cand.length || aulaId) cand = pool.filter(x => conta(x.aulaId) < teto);
    if (!cand.length || aulasNoPool.size === 1) cand = pool;
    const x = sortear(cand);
    escolhidas.push(x); pool.splice(pool.indexOf(x), 1);
  }
  // ordena pra não ter duas seguidas da mesma aula
  const ord = [];
  const resto = escolhidas.slice();
  while (resto.length) {
    const ult = ord.length ? ord[ord.length - 1].aulaId : null;
    const qtd = id => resto.filter(x => x.aulaId === id).length;
    let i = -1, melhor = -1;
    resto.forEach((x, k) => { if (x.aulaId !== ult && qtd(x.aulaId) > melhor) { melhor = qtd(x.aulaId); i = k; } });
    if (i < 0) i = 0;
    ord.push(resto.splice(i, 1)[0]);
  }
  return ord;
}

/** Acerto por dia (últimos 7), juntando cartões e questões. */
export function semana(E, hoje) {
  const out = [];
  for (let d = hoje - 6; d <= hoje; d++) {
    const x = E.dias[d];
    const tot = x ? (x.cartoes || 0) + (x.questoes || 0) : 0;
    const ok = x ? (x.cAcertos || 0) + (x.qAcertos || 0) : 0;
    out.push({ dia: d, total: tot, pct: tot ? Math.round(100 * ok / tot) : null });
  }
  return out;
}

/** Calibração: quanto você acerta em cada nível de confiança. */
export function calibracao(E, desde = 0) {
  const out = { 1: [0, 0], 2: [0, 0], 3: [0, 0] };
  for (const r of E.respostas) if (r.dia >= desde && out[r.confianca]) { out[r.confianca][1]++; if (r.acertou >= 1) out[r.confianca][0]++; }
  return out;
}
