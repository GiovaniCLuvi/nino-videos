// Professor Pixel · 2º andar da casa. Telas e fluxo de estudo.
import { Cena, QUADRO, LARG, ALT } from './sprite.js';
import { desenharQuadro, revelar, desenharMapaResumo, descreverQuadro } from './quadro.js';
import { previa, rotuloCurto, textoDias } from './srs.js';
import { ProfessorService, PROVEDORES, promptPacoteUnico, extrairJSON, normalizarPacote, validarPacote, corrigirLocal, cobreTermo, buscar, LIMITE_MATERIAL, SISTEMA, promptPergunta } from './ia.js';
import * as D from './dados.js';
import { DEMO_MATERIAL, DEMO_PACOTE } from './demo.js';

const P = new URLSearchParams(location.search);
let CFG = D.lerConfig();
if (P.get('mock') === '1') CFG = { ...CFG, provedor: 'mock', chave: 'x' };
let IA = new ProfessorService(CFG);
let E = D.estadoVazio();
const hoje = () => D.diaReal() + (CFG.offsetDias || 0);

// ---------------------------------------------------------------------------
// utilidades de DOM
// ---------------------------------------------------------------------------
function h(tag, attrs, ...filhos) {
  const el = document.createElement(tag);
  if (attrs) for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === 'class') el.className = v;
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
    else if (k === 'html') el.innerHTML = v;
    else if (k === 'style' && typeof v === 'object') Object.assign(el.style, v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : String(f));
  return el;
}
const $ = s => document.querySelector(s);
const limpos = f => f.flat(Infinity).filter(x => x != null && x !== false && x !== '');
function trocar(el, ...f) { el.replaceChildren(...limpos(f)); }
const painel = () => $('#painel');
function tela(...filhos) { const p = painel(); trocar(p, filhos); p.scrollTop = 0; window.scrollTo({ top: 0 }); const t = p.querySelector('h2'); if (t) { t.tabIndex = -1; t.focus({ preventScroll: true }); } }
function aviso(msg, tipo = 'ok') {
  const t = h('div', { class: 'toast ' + tipo, role: 'status' }, msg);
  document.body.append(t); setTimeout(() => t.classList.add('sai'), 3200); setTimeout(() => t.remove(), 3700);
}
function embaralhar(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const plural = (n, s, p) => n + ' ' + (n === 1 ? s : (p || s + 's'));
const aulaPorId = id => E.aulas.find(a => a.id === id);
const discPorId = id => E.disciplinas.find(d => d.id === id);

// ---------------------------------------------------------------------------
// salvar
// ---------------------------------------------------------------------------
let _tSalvar;
function salvar() { clearTimeout(_tSalvar); _tSalvar = setTimeout(() => D.kvGravar('estado', E).catch(e => aviso('Não consegui salvar: ' + e.message, 'erro')), 250); }
async function salvarJa() { clearTimeout(_tSalvar); await D.kvGravar('estado', E); }
const material = async id => (await D.kvLer('mat:' + id)) || '';

// ---------------------------------------------------------------------------
// professor: cena, fala (máquina de escrever) e voz
// ---------------------------------------------------------------------------
let cena;
let _falaTimer, _falaVolta;
function quadroNaCena(linha1, linha2) {
  trocar($('#lousaCena'), h('b', null, linha1 || ''), linha2 ? h('span', null, linha2) : '');
}
function estado(e) { cena && cena.set(e); }
function falar(texto, { estado: est = 'falando', depois = 'parado', voz = true } = {}) {
  const el = $('#fala');
  clearInterval(_falaTimer); clearTimeout(_falaVolta);
  const t = String(texto || '');
  el.textContent = '';
  $('#falaSr').textContent = t;
  estado(est);
  const reduzido = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduzido) { el.textContent = t; _falaVolta = setTimeout(() => estado(depois), 900); }
  else {
    let i = 0;
    _falaTimer = setInterval(() => {
      i += 2; el.textContent = t.slice(0, i);
      if (i >= t.length) { clearInterval(_falaTimer); if (!(CFG.voz && voz && 'speechSynthesis' in window)) _falaVolta = setTimeout(() => estado(depois), 500); }
    }, 22);
  }
  if (CFG.voz && voz && 'speechSynthesis' in window) {
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(t.replace(/\bp\. ?(\d+)/g, 'página $1'));
    u.lang = 'pt-BR'; u.rate = CFG.velocidade || 1.05;
    const v = speechSynthesis.getVoices().find(v => /pt[-_]BR/i.test(v.lang));
    if (v) u.voice = v;
    u.onend = () => estado(depois);
    speechSynthesis.speak(u);
  }
}
function calar() { if ('speechSynthesis' in window) speechSynthesis.cancel(); }

// ---------------------------------------------------------------------------
// rotas
// ---------------------------------------------------------------------------
const ROTAS = {
  '': vInicio, nova: vNova, aula: vAula, refazer: vRefazer, prova: vProva, cartoes: vCartoes, resumo: vResumo,
  pergunte: vPergunte, material: vMaterial, ajustes: vAjustes, sessao: vSessao,
};
function ir(rota) { if (location.hash === '#/' + rota) rotear(); else location.hash = '#/' + rota; }
function rotear() {
  calar();
  const [nome, ...args] = location.hash.replace(/^#\/?/, '').split('/');
  document.body.dataset.vista = nome || 'inicio';
  const f = ROTAS[nome] || vInicio;
  try { f(...args.map(decodeURIComponent)); } catch (e) { console.error(e); tela(h('p', { class: 'erro' }, 'Deu erro nesta tela: ' + e.message)); }
  atualizarTopo();
}

function atualizarTopo() {
  const n = D.sequencia(E, hoje());
  $('#seq').textContent = n ? plural(n, 'dia') : 'comece hoje';
  $('#seq').title = 'Sequência de dias estudando';
  const venc = D.cartoesDeHoje(E, hoje(), CFG.novosPorDia).length;
  $('#pend').textContent = venc ? plural(venc, 'cartão', 'cartões') : 'em dia';
  $('#pend').dataset.zero = venc ? '0' : '1';
  $('#diaTeste').hidden = !CFG.offsetDias;
  $('#diaTeste').textContent = 'modo teste: +' + plural(CFG.offsetDias, 'dia');
}

// sessão guiada: fila de passos que o botão "Estudar agora" monta
let SESSAO = null;
function proximoDaSessao() {
  if (!SESSAO) return null;
  SESSAO.i++;
  return SESSAO.passos[SESSAO.i] || null;
}
function botaoSeguir(rotuloPadrao = 'Voltar pro início') {
  if (SESSAO && SESSAO.passos[SESSAO.i + 1]) {
    const p = SESSAO.passos[SESSAO.i + 1];
    return h('button', { class: 'bt lima grande', onclick: () => { const x = proximoDaSessao(); ir(x.rota); } }, 'Próximo: ' + p.nome + ' →');
  }
  if (SESSAO) return h('button', { class: 'bt lima grande', onclick: () => { SESSAO = null; ir(''); } }, 'Fechar a sessão de hoje');
  return h('button', { class: 'bt grande', onclick: () => ir('') }, rotuloPadrao);
}

// ---------------------------------------------------------------------------
// INÍCIO
// ---------------------------------------------------------------------------
function planoDeHoje() {
  const d = hoje();
  const cartoes = D.cartoesDeHoje(E, d, CFG.novosPorDia);
  const estudadas = E.aulas.filter(a => D.statusAula(a) !== 'nova');
  const passos = [];
  if (cartoes.length) passos.push({ nome: plural(cartoes.length, 'cartão', 'cartões') + ' pra revisar', rota: 'cartoes', min: Math.max(1, Math.round(cartoes.length * 0.25)) });
  if (estudadas.length && !(E.dias[d] && E.dias[d].prova)) passos.push({ nome: 'prova relâmpago (5 questões misturadas)', rota: 'prova', min: 4 });
  const andamento = E.aulas.find(a => D.statusAula(a) === 'andamento');
  const nova = E.aulas.filter(a => D.statusAula(a) === 'nova').sort((a, b) => (a.demo ? 1 : 0) - (b.demo ? 1 : 0) || a.criada - b.criada)[0];
  const aula = andamento || nova;
  if (aula) passos.push({ nome: (andamento ? 'continuar ' : 'aula nova: ') + aula.titulo, rota: 'refazer/' + aula.id, min: Math.max(4, (aula.pacote.blocos.length - aula.progresso.bloco) * 3) });
  return passos;
}

function vInicio() {
  const d = hoje();
  const passos = planoDeHoje();
  const venc = D.cartoesDeHoje(E, d, CFG.novosPorDia).length;
  const seq = D.sequencia(E, d);
  const min = passos.reduce((s, p) => s + p.min, 0);
  // fala do professor
  if (!E.aulas.length || (E.aulas.length === 1 && E.aulas[0].demo && D.statusAula(E.aulas[0]) === 'nova')) {
    falar(`Fala, ${CFG.nome || 'Gio'}! Eu sou o Professor Pixel. Joga aqui o PDF ou o áudio da aula que eu te dou ela de novo em blocos curtos, te testo e te lembro de revisar na hora certa. Quer testar com a aula de exemplo?`);
  } else if (passos.length) {
    falar(venc ? `Tem ${plural(venc, 'cartão', 'cartões')} te esperando. Uns ${min} minutinhos e a memória agradece.` : `Hoje é ${passos[0].nome}. Bora?`);
  } else {
    falar('Tudo revisado por hoje. Zzz… Toca em mim se quiser treinar mais.', { estado: 'falando', depois: 'dormindo' });
  }
  quadroNaCena(venc ? `hoje: ${venc}` : 'em dia', venc ? 'cartões' : 'zzz');

  const plano = h('section', { class: 'caixa plano' },
    h('h2', null, 'Estudo de hoje'),
    passos.length ? [
      h('ol', { class: 'passos' }, passos.map(p => h('li', null, h('a', { href: '#/' + p.rota }, p.nome), h('small', null, '~' + p.min + ' min')))),
      h('button', { class: 'bt lima grande', onclick: () => { SESSAO = { passos, i: 0 }; ir(passos[0].rota); } }, `Estudar agora (≈ ${min} min)`),
    ] : h('p', { class: 'nota' }, E.aulas.length ? 'Nada vencido hoje. Se quiser treinar mesmo assim, faz uma prova surpresa ou sobe a próxima aula.' : 'Começa subindo a primeira aula (PDF, áudio ou texto).'),
  );

  const sem = D.semana(E, d);
  const totalCartoes = E.cartoes.length;
  const feitas = E.aulas.filter(a => a.progresso.feita).length;
  const resumoNums = h('section', { class: 'caixa numeros' },
    h('div', null, h('b', null, seq), h('small', null, 'dias seguidos')),
    h('div', null, h('b', null, totalCartoes), h('small', null, 'cartões no baralho')),
    h('div', null, h('b', null, feitas + '/' + E.aulas.length), h('small', null, 'aulas feitas')),
    h('div', { class: 'barras', role: 'img', 'aria-label': 'Acertos nos últimos 7 dias: ' + sem.map(s => D.textoData(s.dia) + ' ' + (s.pct == null ? 'sem estudo' : s.pct + '%')).join(', ') },
      sem.map(s => h('span', { class: 'barra' + (s.dia === d ? ' hoje' : ''), title: D.textoData(s.dia) + ': ' + (s.pct == null ? 'sem estudo' : s.pct + '% de ' + s.total) },
        h('i', { style: { height: (s.pct == null ? 4 : Math.max(8, s.pct)) + '%' }, 'data-vazio': s.pct == null ? '1' : null }),
        h('em', null, D.textoData(s.dia).slice(0, 3)))),
    ),
  );

  const atalhos = h('div', { class: 'atalhos' },
    h('button', { class: 'bt', onclick: () => { SESSAO = null; ir('prova'); }, disabled: !E.aulas.some(a => D.statusAula(a) !== 'nova') }, 'Prova surpresa'),
    h('button', { class: 'bt', onclick: () => { SESSAO = null; ir('cartoes'); } }, 'Cartões' + (venc ? ' (' + venc + ')' : '')),
    h('button', { class: 'bt', onclick: () => ir('pergunte/todas'), disabled: !E.aulas.length }, 'Pergunte ao professor'),
  );

  const materias = h('section', { class: 'caixa materias' },
    h('div', { class: 'cab' }, h('h2', null, 'Matérias e aulas'), h('a', { class: 'bt lima', href: '#/nova' }, '+ Nova aula')),
    E.aulas.length ? listaMaterias() : h('a', { class: 'soltar-vazio', href: '#/nova' }, h('b', null, '+ Adicionar PDF ou áudio da aula'), h('small', null, 'PDF, slides, áudio da live, vídeo ou texto colado')),
  );

  tela(plano, atalhos, resumoNums, materias);
}

function listaMaterias() {
  const d = hoje();
  const grupos = E.disciplinas.map(disc => ({ disc, aulas: E.aulas.filter(a => a.disciplinaId === disc.id).sort((a, b) => (b.data || '').localeCompare(a.data || '') || b.criada - a.criada) })).filter(g => g.aulas.length);
  return grupos.map(g => h('div', { class: 'disciplina' },
    h('h3', null, h('i', { class: 'cor', style: { background: g.disc.cor } }), g.disc.nome),
    h('ul', { class: 'aulas' }, g.aulas.map(a => {
      const st = D.statusAula(a);
      const venc = D.cartoesDeHoje(E, d, 999, a.id).length;
      const pct = a.pacote.blocos.length ? Math.round(100 * (a.progresso.feita ? 1 : a.progresso.bloco / a.pacote.blocos.length)) : 0;
      return h('li', null, h('a', { href: '#/aula/' + a.id, class: 'aula-item' },
        h('span', { class: 'livro', style: { background: g.disc.cor } }),
        h('span', { class: 'aula-txt' }, h('b', null, a.titulo), h('small', null, [a.data ? D.textoData(D.diaDoIso(a.data)) : null, a.fontes.map(f => f.tipo).join(' + ') || null, a.demo ? 'exemplo' : null].filter(Boolean).join(' · '))),
        h('span', { class: 'chip ' + st }, st === 'feita' ? 'feita' : st === 'andamento' ? pct + '%' : 'nova'),
        venc ? h('span', { class: 'chip venc', title: 'cartões pra revisar' }, venc) : null,
      ));
    })),
  ));
}

// ---------------------------------------------------------------------------
// NOVA AULA
// ---------------------------------------------------------------------------
let _pdfjs;
async function pdfjs() {
  if (!_pdfjs) { _pdfjs = await import('./vendor/pdf.min.js'); _pdfjs.GlobalWorkerOptions.workerSrc = new URL('./vendor/pdf.worker.min.js', import.meta.url).href; }
  return _pdfjs;
}
async function lerPdf(arquivo, progresso) {
  const lib = await pdfjs();
  const doc = await lib.getDocument({ data: new Uint8Array(await arquivo.arrayBuffer()) }).promise;
  const paginas = [];
  for (let i = 1; i <= doc.numPages; i++) {
    progresso(`Lendo ${arquivo.name}: página ${i} de ${doc.numPages}`);
    const pg = await doc.getPage(i);
    const tc = await pg.getTextContent();
    let t = '', ultY = null;
    for (const it of tc.items) {
      if (!('str' in it)) continue;
      const y = it.transform ? it.transform[5] : null;
      if (ultY != null && y != null && Math.abs(y - ultY) > 2) t += '\n'; else if (t && !t.endsWith(' ')) t += ' ';
      t += it.str; ultY = y;
    }
    paginas.push(`[p. ${i}]\n` + t.replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim());
  }
  const texto = paginas.join('\n');
  const media = texto.replace(/\[p\. \d+\]/g, '').replace(/\s/g, '').length / Math.max(1, doc.numPages);
  return { texto, paginas: doc.numPages, escaneado: media < 60 };
}

function tipoArquivo(f) {
  const n = f.name.toLowerCase();
  if (f.type === 'application/pdf' || n.endsWith('.pdf')) return 'pdf';
  if (/^audio\//.test(f.type) || /\.(mp3|m4a|wav|ogg|oga|opus|aac|flac|webm|amr)$/.test(n)) return 'audio';
  if (/^video\//.test(f.type) || /\.(mp4|mov|mkv|avi)$/.test(n)) return 'video';
  if (/^image\//.test(f.type) || /\.(png|jpe?g|webp|heic)$/.test(n)) return 'imagem';
  if (/^text\//.test(f.type) || /\.(txt|md|srt|vtt|csv)$/.test(n)) return 'texto';
  return 'outro';
}
function mimeDe(f) {
  if (f.type) return f.type;
  const ext = f.name.toLowerCase().split('.').pop();
  return { mp3: 'audio/mpeg', m4a: 'audio/mp4', wav: 'audio/wav', ogg: 'audio/ogg', opus: 'audio/ogg', aac: 'audio/aac', flac: 'audio/flac', webm: 'audio/webm', mp4: 'video/mp4', mov: 'video/quicktime', pdf: 'application/pdf', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp' }[ext] || 'application/octet-stream';
}
const tamanho = b => b > 1048576 ? (b / 1048576).toFixed(1) + ' MB' : Math.max(1, Math.round(b / 1024)) + ' KB';

function ultimaQuinta() {
  const d = hoje();
  const dow = D.dataDoDia(d).getUTCDay(); // 4 = quinta
  const volta = (dow - 4 + 7) % 7;
  return D.isoDoDia(d - volta);
}

function vNova() {
  estado('parado');
  falar('Me dá o material da aula: o PDF dos slides, o áudio ou vídeo da live, ou cola o texto. Pode mandar mais de um arquivo da mesma aula.');
  quadroNaCena('nova aula', '');
  let arquivos = [];
  const lista = h('ul', { class: 'arquivos' });
  const desenharLista = () => trocar(lista, ...arquivos.map((f, i) => h('li', null,
    h('span', { class: 'chip' }, tipoArquivo(f)), h('span', { class: 'nome' }, f.name), h('small', null, tamanho(f.size)),
    h('button', { class: 'x', type: 'button', 'aria-label': 'Tirar ' + f.name, onclick: () => { arquivos.splice(i, 1); desenharLista(); } }, '×'))));
  const entrada = h('input', { type: 'file', multiple: true, accept: '.pdf,audio/*,video/*,image/*,.txt,.md,.srt,.vtt', class: 'sr', id: 'arq',
    onchange: e => { arquivos.push(...e.target.files); e.target.value = ''; desenharLista(); } });
  const zona = h('label', { class: 'soltar', for: 'arq' },
    h('b', null, 'Solta os arquivos aqui'), h('small', null, 'ou toca pra escolher · PDF, áudio (mp3, m4a, wav), vídeo, foto do quadro, .txt'));
  zona.addEventListener('dragover', e => { e.preventDefault(); zona.classList.add('em-cima'); });
  zona.addEventListener('dragleave', () => zona.classList.remove('em-cima'));
  zona.addEventListener('drop', e => { e.preventDefault(); zona.classList.remove('em-cima'); arquivos.push(...e.dataTransfer.files); desenharLista(); });

  const discs = E.disciplinas.filter(d => !E.aulas.every(a => a.disciplinaId !== d.id) || true);
  const selDisc = h('input', { id: 'disc', list: 'listaDisc', required: true, placeholder: 'ex.: Gestão de projetos de IA', value: discs.length ? discs[discs.length - 1].nome : '', autocomplete: 'off' });
  const datalist = h('datalist', { id: 'listaDisc' }, discs.map(d => h('option', { value: d.nome })));
  const titulo = h('input', { id: 'titulo', required: true, placeholder: 'ex.: Aula 7 · Governança de dados' });
  const data = h('input', { id: 'data', type: 'date', value: ultimaQuinta() });
  const colado = h('textarea', { id: 'colado', rows: 5, placeholder: 'Opcional: cola aqui a transcrição, anotações ou o texto dos slides.' });
  const status = h('div', { class: 'status', 'aria-live': 'polite' });
  const btn = h('button', { class: 'bt lima grande', type: 'submit' }, IA.pronto ? 'Mandar pro professor' : 'Preparar a aula');

  const form = h('form', { class: 'caixa form', onsubmit: async e => {
    e.preventDefault();
    if (!arquivos.length && !colado.value.trim()) { aviso('Coloca pelo menos um arquivo ou cola um texto.', 'erro'); return; }
    btn.disabled = true;
    try { await processarAula({ disciplina: selDisc.value.trim(), titulo: titulo.value.trim(), data: data.value, arquivos, colado: colado.value, status }); }
    catch (err) { console.error(err); estado('cocando'); falar('Xi, deu ruim: ' + err.message, { estado: 'cocando', depois: 'cocando' }); trocar(status, h('p', { class: 'erro' }, err.message)); }
    finally { btn.disabled = false; }
  } },
    h('h2', null, 'Nova aula'),
    h('div', { class: 'campos2' },
      h('label', null, 'Matéria', selDisc, datalist),
      h('label', null, 'Data da aula', data)),
    h('label', null, 'Título da aula', titulo),
    entrada, zona, lista,
    h('details', null, h('summary', null, 'Colar texto ou transcrição'), colado),
    IA.pronto ? h('p', { class: 'nota' }, `Vai usar: ${IA.info.nome}. ` + (IA.info.audio ? '' : 'Áudio só com Gemini ou OpenAI. ')) :
      h('p', { class: 'nota alerta' }, 'Sem IA configurada: eu leio o PDF aqui mesmo e monto o pedido pra você colar no Claude. ', h('a', { href: '#/ajustes' }, 'Configurar a IA grátis (2 min)'), ' deixa tudo automático e libera áudio.'),
    btn, status,
  );
  tela(form);
}

async function processarAula({ disciplina, titulo, data, arquivos, colado, status }) {
  const passos = [];
  const linha = txt => { const li = h('li', { class: 'on' }, txt); passos.push(li); trocar(status, h('ol', { class: 'progresso' }, passos)); passos.slice(0, -1).forEach(p => p.className = 'ok'); };
  const atual = txt => { if (passos.length) passos[passos.length - 1].textContent = txt; };
  estado('pensando');
  falar('Deixa eu ler isso aqui…', { estado: 'pensando', depois: 'pensando', voz: false });
  const textos = [];
  const fontes = [];
  let anexoPdf = null;
  for (const f of arquivos) {
    const tipo = tipoArquivo(f);
    linha(`Lendo ${f.name}`);
    if (tipo === 'pdf') {
      const r = await lerPdf(f, atual);
      if (r.escaneado) {
        if (IA.pronto && IA.provedor !== 'openai') {
          atual(`${f.name} parece escaneado: pedindo pra IA ler as imagens`);
          const t = await IA.transcrever(new File([f], f.name, { type: 'application/pdf' }));
          textos.push(`### ${f.name}\n` + t);
        } else { textos.push(`### ${f.name}\n` + r.texto); aviso(f.name + ' parece ser só imagem: sem IA, quase não dá pra ler.', 'erro'); }
      } else textos.push(`### ${f.name}\n` + r.texto);
      fontes.push({ tipo: 'pdf', nome: f.name, paginas: r.paginas });
    } else if (tipo === 'texto') {
      textos.push(`### ${f.name}\n` + await f.text());
      fontes.push({ tipo: 'texto', nome: f.name });
    } else if (tipo === 'audio' || tipo === 'video' || tipo === 'imagem') {
      if (!IA.pronto) throw new Error(`Pra ler ${tipo === 'imagem' ? 'foto' : 'áudio ou vídeo'} eu preciso da IA. Coloca a chave do Gemini (grátis) em Ajustes, ou cola a transcrição como texto.`);
      atual(tipo === 'imagem' ? `Lendo a foto ${f.name}` : `Ouvindo ${f.name} (${tamanho(f.size)}): pode levar uns minutos`);
      const arq = f.type ? f : new File([f], f.name, { type: mimeDe(f) });
      const t = await IA.transcrever(arq);
      textos.push(`### ${f.name} (${tipo === 'imagem' ? 'foto' : 'transcrição'})\n` + t);
      fontes.push({ tipo: tipo === 'imagem' ? 'foto' : 'áudio', nome: f.name });
    } else throw new Error('Não sei ler o arquivo ' + f.name);
  }
  if (colado.trim()) { textos.push('### Texto colado\n' + colado.trim()); fontes.push({ tipo: 'texto', nome: 'texto colado' }); }
  const texto = textos.join('\n\n');
  if (texto.replace(/\s/g, '').length < 200) throw new Error('Achei pouquíssimo texto no material. Se for slide só com imagem, configura a IA pra eu ler as imagens.');
  if (texto.length > LIMITE_MATERIAL) aviso(`Material grande: vou usar os primeiros ${Math.round(LIMITE_MATERIAL / 1000)} mil caracteres pra montar a aula.`, 'erro');
  const disc = D.acharDisciplina(E, disciplina || 'Geral');
  const tit = titulo || (arquivos[0] ? arquivos[0].name.replace(/\.[^.]+$/, '') : 'Aula');

  if (!IA.pronto) {
    estado('parado');
    mostrarModoManual({ disc, titulo: tit, data, fontes, texto });
    return;
  }
  linha('Montando a aula refeita, o resumo, os cartões e as questões');
  const pacote = await IA.gerarPacote({ titulo: tit, disciplina: disc.nome, texto }, atual);
  const a = D.novaAula(E, { disciplinaId: disc.id, titulo: tit, data, fontes, pacote });
  await D.kvGravar('mat:' + a.id, texto);
  await salvarJa();
  estado('comemorando');
  falar(`Pronto! Montei ${plural(pacote.blocos.length, 'bloco')}, ${plural(pacote.flashcards.length, 'cartão', 'cartões')} e ${plural(pacote.questoes.length, 'questão', 'questões')}. Quer que eu te dê essa aula agora?`, { estado: 'comemorando' });
  linha('Pronto');
  status.append(h('div', { class: 'acoes' }, h('a', { class: 'bt lima grande', href: '#/refazer/' + a.id }, 'Começar a aula'), h('a', { class: 'bt', href: '#/aula/' + a.id }, 'Ver a aula')));
}

function mostrarModoManual({ disc, titulo, data, fontes, texto }) {
  const prompt = `${SISTEMA}\n\nMATERIAL DA AULA:\n${texto.slice(0, LIMITE_MATERIAL)}\n\n${promptPacoteUnico(titulo, disc.nome)}`;
  falar('Li o material! Agora copia o pedido, cola no Claude e me traz a resposta. Leva 1 minutinho.');
  const resp = h('textarea', { rows: 6, placeholder: 'Cola aqui a resposta do Claude (o JSON inteiro)' });
  const st = h('div', { 'aria-live': 'polite' });
  tela(h('section', { class: 'caixa form' },
    h('h2', null, 'Quase lá: passo pelo Claude'),
    h('ol', { class: 'passos-manual' },
      h('li', null, h('button', { class: 'bt lima', onclick: async () => { await navigator.clipboard.writeText(prompt); aviso('Pedido copiado (' + Math.round(prompt.length / 1000) + ' mil caracteres).'); } }, 'Copiar o pedido')),
      h('li', null, 'Abre o ', h('a', { href: 'https://claude.ai/new', target: '_blank', rel: 'noopener' }, 'Claude'), ', cola e manda.'),
      h('li', null, 'Copia a resposta inteira e cola aqui embaixo.')),
    resp,
    h('button', { class: 'bt lima grande', onclick: async () => {
      try {
        const pacote = normalizarPacote(extrairJSON(resp.value));
        const faltas = validarPacote(pacote);
        if (faltas.length) throw new Error('A resposta veio sem: ' + faltas.join(', ') + '. Pede pro Claude "continua o JSON" ou manda de novo.');
        const a = D.novaAula(E, { disciplinaId: disc.id, titulo, data, fontes, pacote });
        await D.kvGravar('mat:' + a.id, texto);
        await salvarJa();
        estado('comemorando'); aviso('Aula montada!');
        ir('aula/' + a.id);
      } catch (e) { trocar(st, h('p', { class: 'erro' }, e.message)); estado('cocando'); }
    } }, 'Montar a aula'),
    st,
    h('p', { class: 'nota' }, 'Dica: com a chave grátis do Gemini em ', h('a', { href: '#/ajustes' }, 'Ajustes'), ' isso tudo vira um clique só.'),
  ));
}

// ---------------------------------------------------------------------------
// PÁGINA DA AULA
// ---------------------------------------------------------------------------
function vAula(id) {
  const a = aulaPorId(id);
  if (!a) return ir('');
  const disc = discPorId(a.disciplinaId) || { nome: '', cor: '#c8ff00' };
  const st = D.statusAula(a);
  const venc = D.cartoesDeHoje(E, hoje(), 999, a.id).length;
  const nCartoes = E.cartoes.filter(c => c.aulaId === a.id).length;
  const nb = a.pacote.blocos.length;
  quadroNaCena(a.titulo.slice(0, 22), disc.nome.slice(0, 26));
  falar(st === 'nova' ? 'Essa ainda tá zerada. Começa pela aula refeita: eu pergunto antes, explico e te testo no fim de cada bloco.' :
    st === 'andamento' ? `Você parou no bloco ${a.progresso.bloco + 1} de ${nb}. Bora terminar?` :
    venc ? `Aula feita! Tem ${plural(venc, 'cartão', 'cartões')} dela pra hoje.` : 'Aula feita. Agora é deixar o espaçamento trabalhar e fazer as provas surpresa.');
  const modo = (rota, titulo, desc, icone, extra = {}) => h('a', { class: 'modo' + (extra.destaque ? ' destaque' : ''), href: '#/' + rota, 'aria-disabled': extra.off ? 'true' : null, onclick: extra.off ? e => { e.preventDefault(); aviso(extra.off, 'erro'); } : null },
    h('span', { class: 'ico', 'aria-hidden': 'true' }, icone), h('b', null, titulo), h('small', null, desc));
  tela(
    h('section', { class: 'caixa' },
      h('p', { class: 'migalha' }, h('a', { href: '#/' }, 'Início'), ' / ', disc.nome),
      h('h2', null, a.titulo),
      h('p', { class: 'nota' }, [a.data ? D.textoData(D.diaDoIso(a.data)) : null, a.fontes.map(f => f.nome).join(', '), a.demo ? 'aula de exemplo' : null].filter(Boolean).join(' · ')),
      a.pacote.ideia_central ? h('p', { class: 'ideia' }, a.pacote.ideia_central) : null,
      h('div', { class: 'progresso-aula', role: 'progressbar', 'aria-valuemin': 0, 'aria-valuemax': nb, 'aria-valuenow': a.progresso.feita ? nb : a.progresso.bloco, 'aria-label': 'Blocos feitos' },
        a.pacote.blocos.map((b, i) => h('span', { class: a.progresso.feita || i < a.progresso.bloco ? 'ok' : i === a.progresso.bloco ? 'atual' : '', title: b.titulo }))),
    ),
    h('div', { class: 'modos' },
      modo('refazer/' + a.id, st === 'feita' ? 'Refazer a aula' : st === 'andamento' ? 'Continuar a aula' : 'Começar a aula', `${plural(nb, 'bloco')} · pergunta, explicação, quadro e checagem`, '▶', { destaque: st !== 'feita' }),
      modo('prova/' + a.id, 'Prova da aula', `${plural(a.pacote.questoes.length, 'questão', 'questões')} · corrige e explica cada erro`, '!', { off: st === 'nova' ? 'Faz pelo menos o primeiro bloco antes (a prova é pra puxar da memória).' : null }),
      modo('cartoes/' + a.id, 'Cartões', nCartoes ? `${plural(nCartoes, 'cartão', 'cartões')}${venc ? ' · ' + venc + ' pra hoje' : ''}` : 'entram no baralho quando a aula termina', '▤', { off: nCartoes ? null : 'Os cartões entram no baralho quando você termina a aula.' }),
      modo('resumo/' + a.id, 'Resumo inteligente', a.progresso.checagem ? 'mapa, tópicos, glossário e o que você errou' : 'antes, 1 minuto lembrando de cabeça', '≡'),
      modo('pergunte/' + a.id, 'Pergunte ao professor', 'tira dúvida só com o material da aula', '?'),
      modo('material/' + a.id, 'Material', 'o texto lido do PDF e do áudio', '⎘'),
    ),
    a.pacote.servico ? h('section', { class: 'caixa servico' }, h('h3', null, 'Como isso vira serviço na Glai'), h('p', null, a.pacote.servico)) : null,
    h('details', { class: 'caixa perigo' }, h('summary', null, 'Mais opções'),
      h('div', { class: 'acoes' },
        h('button', { class: 'bt', onclick: () => { a.progresso = { bloco: 0, etapa: 'pre', feita: false, checagem: a.progresso.checagem, explicacao: null, recordacao: a.progresso.recordacao }; salvar(); aviso('Progresso da aula zerado (os cartões continuam).'); rotear(); } }, 'Zerar progresso da aula'),
        h('button', { class: 'bt vermelho', onclick: async () => {
          if (!confirm(`Apagar a aula "${a.titulo}" com os cartões dela?`)) return;
          E.aulas = E.aulas.filter(x => x.id !== a.id);
          E.cartoes = E.cartoes.filter(c => c.aulaId !== a.id);
          E.disciplinas = E.disciplinas.filter(d => E.aulas.some(x => x.disciplinaId === d.id));
          await D.kvApagar('mat:' + a.id); await salvarJa(); ir('');
        } }, 'Apagar aula'))),
  );
}

// ---------------------------------------------------------------------------
// QUESTÃO (componente usado na aula, na prova e na pré-pergunta)
// ---------------------------------------------------------------------------
/**
 * Mostra uma questão. Fluxo: escolhe a resposta → diz o quanto tá seguro (chutei/acho/certeza) → feedback com o porquê.
 * opcoes: { pre: true (pré-pergunta, sem confiança), aoResponder(res) }
 * res: { acertou: 0|0.5|1, confianca, resposta }
 */
function questao(q, { pre = false, rotulo = '', aoResponder } = {}) {
  const raiz = h('div', { class: 'questao', 'data-tipo': q.tipo });
  let escolha = null;
  const enun = h('p', { class: 'enunciado' }, q.tipo === 'vf' ? 'Verdadeiro ou falso? ' : '', q.enunciado);
  const conf = h('div', { class: 'confianca', hidden: true },
    h('span', null, pre ? '' : 'Quão seguro você tá?'),
    pre ? h('button', { class: 'bt lima', onclick: () => responder(0) }, 'Ver a resposta') :
      [[1, 'Chutei'], [2, 'Acho que sim'], [3, 'Certeza']].map(([n, t]) => h('button', { class: 'bt conf c' + n, onclick: () => responder(n) }, t)));
  let opcoes;
  if (q.tipo === 'multipla' || q.tipo === 'vf') {
    const alts = q.tipo === 'vf' ? ['Verdadeiro', 'Falso'] : q.alternativas;
    opcoes = h('div', { class: 'alternativas', role: 'radiogroup', 'aria-label': 'Alternativas' }, alts.map((t, i) => h('button', { class: 'alt', role: 'radio', 'aria-checked': 'false', 'data-i': i, onclick: e => {
      if (raiz.classList.contains('respondida')) return;
      escolha = i;
      opcoes.querySelectorAll('.alt').forEach(b => b.setAttribute('aria-checked', String(b === e.currentTarget)));
      conf.hidden = false;
    } }, h('span', { class: 'letra' }, q.tipo === 'vf' ? (i ? 'F' : 'V') : 'ABCDE'[i]), h('span', null, t))));
  } else {
    const ta = h('textarea', { rows: 3, placeholder: 'Escreve com as suas palavras…', oninput: e => { escolha = e.target.value; conf.hidden = !escolha.trim(); } });
    opcoes = h('div', { class: 'curta' }, ta);
  }
  const fb = h('div', { class: 'feedback', 'aria-live': 'polite' });
  raiz.append(rotulo ? h('p', { class: 'rotulo' }, rotulo) : '', enun, opcoes, conf, fb);

  async function responder(confianca) {
    if (raiz.classList.contains('respondida')) return;
    raiz.classList.add('respondida');
    conf.hidden = true;
    let acertou = 0, extra = null;
    if (q.tipo === 'multipla') acertou = escolha === q.correta ? 1 : 0;
    else if (q.tipo === 'vf') acertou = (escolha === 0) === q.correta ? 1 : 0;
    else {
      const ta = opcoes.querySelector('textarea'); ta.readOnly = true;
      trocar(fb, h('p', { class: 'nota' }, 'Corrigindo…')); estado('pensando');
      let r = null;
      try { r = await IA.corrigirCurta(q, escolha); } catch (e) { console.warn(e); }
      if (r) { acertou = r.nota; extra = r.comentario; }
      else {
        const l = corrigirLocal(escolha, q.palavras_chave, q.correta);
        acertou = l.frac >= 0.6 ? 1 : l.frac >= 0.3 ? 0.5 : 0;
        extra = l.faltou.length ? 'Faltou falar de: ' + l.faltou.join(', ') + '.' : 'Tocou nos pontos principais.';
        extra += ' (correção automática por palavras-chave; se discordar, ajusta aí embaixo)';
      }
    }
    if (q.tipo !== 'curta') {
      const certa = q.tipo === 'vf' ? (q.correta ? 0 : 1) : q.correta;
      opcoes.querySelectorAll('.alt').forEach(b => { const i = Number(b.dataset.i); b.disabled = true; if (i === certa) b.classList.add('certa'); else if (i === escolha) b.classList.add('errada'); });
    }
    mostrar(acertou, confianca, extra);
  }

  function mostrar(acertou, confianca, extra) {
    const certo = acertou >= 1, meio = acertou === 0.5;
    const titulo = pre ? (certo ? 'Mandou bem no chute!' : 'Tudo bem errar aqui: chutar antes ajuda a fixar o que vem.') :
      certo ? (confianca === 1 ? 'Acertou no chute! Vale revisar mesmo assim.' : 'Isso aí!') :
      meio ? 'Quase! Meio certo.' :
      confianca === 3 ? 'Errou com certeza: esse é o erro que mais vale corrigir. Vai voltar na revisão.' : 'Não foi dessa vez.';
    const resposta = q.tipo === 'curta' ? h('p', null, h('b', null, 'Resposta esperada: '), q.correta) : null;
    fb.className = 'feedback ' + (certo ? 'ok' : meio ? 'meio' : 'nao');
    trocar(fb, 
      h('p', { class: 'fb-titulo' }, titulo),
      resposta,
      extra ? h('p', null, extra) : null,
      q.explicacao ? h('p', null, h('b', null, 'Por quê: '), q.explicacao) : null,
      q.fonte ? h('p', { class: 'fonte' }, 'Fonte: ' + q.fonte) : null,
      q.tipo === 'curta' && !pre ? h('div', { class: 'ajuste' }, h('small', null, 'Correção justa?'),
        h('button', { class: 'bt mini', onclick: () => final(1) }, 'Eu acertei'), h('button', { class: 'bt mini', onclick: () => final(0) }, 'Eu errei')) : null,
    );
    if (!pre) estado(certo ? 'comemorando' : 'cocando');
    setTimeout(() => estado('parado'), 1800);
    let enviado = false;
    const final = v => {
      if (enviado && v === undefined) return;
      if (v !== undefined) { acertou = v; fb.querySelector('.ajuste')?.remove(); aviso('Anotado.'); }
      if (!enviado) { enviado = true; aoResponder && aoResponder({ acertou, confianca, resposta: escolha }); }
      else if (v !== undefined) aoResponder && aoResponder({ acertou, confianca, resposta: escolha, ajuste: true });
    };
    final();
  }
  return raiz;
}

// ---------------------------------------------------------------------------
// AULA REFEITA
// ---------------------------------------------------------------------------
async function vRefazer(id) {
  const a = aulaPorId(id);
  if (!a) return ir('');
  const mat = await material(a.id);
  if (a.progresso.feita) { a.progresso.bloco = 0; a.progresso.etapa = 'pre'; a.progresso.feita = false; a.progresso.revendo = true; }
  if (a.progresso.bloco >= a.pacote.blocos.length) a.progresso.etapa = 'explica';
  marcarMinutos();
  renderBloco();

  function cabecalho() {
    const nb = a.pacote.blocos.length;
    return h('div', { class: 'aula-topo' },
      h('a', { href: '#/aula/' + a.id, class: 'voltar' }, '← ', a.titulo),
      h('div', { class: 'trilha', 'aria-label': `Bloco ${Math.min(a.progresso.bloco + 1, nb)} de ${nb}` }, a.pacote.blocos.map((b, i) => h('span', { class: i < a.progresso.bloco ? 'ok' : i === a.progresso.bloco ? 'atual' : '' })), h('span', { class: a.progresso.etapa === 'explica' ? 'atual fim' : 'fim' })));
  }

  function renderBloco() {
    const i = a.progresso.bloco;
    if (a.progresso.etapa === 'explica' || i >= a.pacote.blocos.length) return renderExplica();
    const b = a.pacote.blocos[i];
    quadroNaCena(`bloco ${i + 1}`, b.titulo.slice(0, 26));
    const etapa = a.progresso.etapa;
    if (etapa === 'pre' && b.pre_pergunta) {
      falar('Antes de eu explicar, chuta essa. Errar aqui é bom: o cérebro fica esperando a resposta.', { voz: false });
      tela(cabecalho(), h('section', { class: 'caixa' }, h('h2', null, b.titulo),
        questao(b.pre_pergunta, { pre: true, rotulo: 'Pré-pergunta', aoResponder: () => {
          painel().querySelector('.caixa').append(h('button', { class: 'bt lima grande', onclick: () => { a.progresso.etapa = 'explicar'; salvar(); renderBloco(); } }, 'Agora me explica →'));
        } })));
      return;
    }
    if (etapa === 'pre' || etapa === 'explicar') return renderExplicacao(b, i);
    if (etapa === 'checar') return renderChecagem(b, i);
  }

  function renderExplicacao(b, i) {
    const pedacos = b.explicacao.slice();
    if (b.exemplo) pedacos.push('Exemplo: ' + b.exemplo);
    const { svg, passos } = desenharQuadro(b.quadro);
    const lousa = h('div', { class: 'lousa', html: svg || '<p class="lousa-vazia">' + (b.titulo || '') + '</p>' });
    const texto = h('div', { class: 'pedacos' });
    let k = 0;
    const btProx = h('button', { class: 'bt lima grande', onclick: () => avancar() });
    const btOutro = IA.pronto ? h('button', { class: 'bt', onclick: async () => {
      btOutro.disabled = true; estado('pensando');
      try { const novo = await IA.outroJeito(b, mat); novo.forEach(p => texto.append(h('p', { class: 'pedaco outro' }, p))); falar(novo.join(' ')); }
      catch (e) { aviso(e.message, 'erro'); estado('cocando'); }
    } }, 'Explica de outro jeito') : null;
    const btVoz = h('button', { class: 'bt', 'aria-pressed': String(!!CFG.voz), onclick: () => { CFG.voz = !CFG.voz; D.salvarConfig(CFG); btVoz.setAttribute('aria-pressed', String(CFG.voz)); btVoz.textContent = CFG.voz ? 'Voz ligada' : 'Ouvir'; if (!CFG.voz) calar(); else falar(pedacos[Math.max(0, k - 1)]); } }, CFG.voz ? 'Voz ligada' : 'Ouvir');
    function avancar() {
      if (k >= pedacos.length) { a.progresso.etapa = 'checar'; salvar(); renderBloco(); return; }
      const p = pedacos[k];
      texto.append(h('p', { class: 'pedaco' + (p.startsWith('Exemplo:') ? ' exemplo' : '') }, p));
      falar(p);
      k++;
      revelar(lousa, passos ? Math.ceil(passos * k / pedacos.length) : 0);
      btProx.textContent = k >= pedacos.length ? 'Entendi, me testa →' : 'Continuar';
      texto.lastChild.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }
    tela(cabecalho(),
      h('section', { class: 'caixa explicacao' },
        h('h2', null, b.titulo),
        h('div', { class: 'duas' }, lousa, h('div', null, texto, h('p', { class: 'fonte' }, b.fonte ? 'Fonte: ' + b.fonte : ''))),
        h('div', { class: 'acoes' }, btProx, btOutro, btVoz)));
    lousa.querySelector('svg')?.setAttribute('aria-label', descreverQuadro(b.quadro));
    avancar();
  }

  function renderChecagem(b, i) {
    falar('Agora sem olhar: responde e me diz o quanto você tá seguro.', { voz: false });
    const caixa = h('section', { class: 'caixa' }, h('h2', null, 'Checagem: ' + b.titulo));
    caixa.append(questao(b.checagem, { rotulo: `Bloco ${i + 1} de ${a.pacote.blocos.length}`, aoResponder: res => {
      if (res.ajuste) return;
      const d = hoje();
      D.registrarResposta(E, { qid: a.id + ':b' + i, aulaId: a.id, acertou: res.acertou, confianca: res.confianca, modo: 'aula' }, d);
      if (res.acertou < 1) D.questaoParaCartao(E, { q: b.checagem, qid: a.id + ':b' + i, aulaId: a.id }, d);
      a.progresso.checagem = true;
      a.progresso.bloco = i + 1;
      a.progresso.etapa = a.progresso.bloco >= a.pacote.blocos.length ? 'explica' : 'pre';
      salvar();
      caixa.append(h('button', { class: 'bt lima grande', onclick: () => renderBloco() }, a.progresso.etapa === 'explica' ? 'Última etapa →' : 'Próximo bloco →'));
    } }));
    tela(cabecalho(), caixa);
  }

  function renderExplica() {
    const e = a.pacote.explica;
    quadroNaCena('explica', 'pro professor');
    falar('Última: me explica com as suas palavras, como se eu fosse um cliente. Explicar é o que mais mostra o que você entendeu de verdade.');
    const ta = h('textarea', { rows: 6, placeholder: 'Escreve como se estivesse explicando pra alguém…' });
    const res = h('div', { 'aria-live': 'polite' });
    const bt = h('button', { class: 'bt lima grande', onclick: async () => {
      if (ta.value.trim().length < 30) { aviso('Escreve pelo menos umas 2 frases.', 'erro'); return; }
      bt.disabled = true; estado('pensando');
      let r = null;
      try { r = await IA.avaliarExplicacao(a, ta.value, mat); } catch (err) { console.warn(err); }
      if (!r) {
        const l = corrigirLocal(ta.value, e.palavras_chave, '');
        r = { nota: Math.round(l.frac * 10), acertou: l.acertou, faltou: l.faltou, comentario: l.faltou.length ? 'Tenta encaixar esses conceitos que faltaram.' : 'Cobriu os conceitos principais. Boa!' };
      }
      a.progresso.explicacao = { texto: ta.value, ...r, dia: hoje() };
      terminar(r);
    } }, 'Mandar pro professor');
    tela(cabecalho(), h('section', { class: 'caixa' },
      h('h2', null, 'Explica pro professor'),
      h('p', { class: 'enunciado' }, e.pergunta), ta,
      h('div', { class: 'acoes' }, bt, h('button', { class: 'bt', onclick: () => terminar(null) }, 'Pular')), res));

    function terminar(r) {
      const d = hoje();
      a.progresso.feita = true; a.progresso.etapa = 'pre'; a.progresso.bloco = a.pacote.blocos.length; a.progresso.revendo = false;
      const n = D.cartoesParaDeck(E, a, d);
      D.marcarDia(E, d, 'minutos', 1);
      salvar();
      estado('comemorando');
      falar(`Aula fechada! ${n ? plural(n, 'cartão', 'cartões') + ' entraram no seu baralho. ' : ''}Amanhã eu te cobro: revisar espaçado é o que faz isso ficar.`, { estado: 'comemorando' });
      trocar(res, 
        r ? h('div', { class: 'feedback ' + (r.nota >= 7 ? 'ok' : r.nota >= 4 ? 'meio' : 'nao') },
          h('p', { class: 'fb-titulo' }, 'Nota ' + r.nota + '/10'),
          r.comentario ? h('p', null, r.comentario) : null,
          r.acertou.length ? h('p', null, h('b', null, 'Explicou bem: '), r.acertou.join(', ')) : null,
          r.faltou.length ? h('p', null, h('b', null, 'Faltou: '), r.faltou.join(', ')) : null) : null,
        h('div', { class: 'acoes' }, botaoSeguir('Voltar pro início'), h('a', { class: 'bt', href: '#/resumo/' + a.id }, 'Ver o resumo'), h('a', { class: 'bt', href: '#/aula/' + a.id }, 'Página da aula')));
      painel().querySelectorAll('textarea,button.bt.lima.grande:not(:last-child)').forEach(x => { if (x.tagName === 'TEXTAREA') x.readOnly = true; });
    }
  }
}

function marcarMinutos() { D.marcarDia(E, hoje(), 'minutos', 0); }

// ---------------------------------------------------------------------------
// PROVA (surpresa intercalada ou da aula)
// ---------------------------------------------------------------------------
function vProva(aulaId) {
  const d = hoje();
  const a = aulaId ? aulaPorId(aulaId) : null;
  const itens = a ? embaralhar(D.bancoQuestoes(E, { aulaId: a.id })).slice(0, 8) : D.montarProva(E, d, 5);
  if (!itens.length) { falar('Ainda não tem questão: faz pelo menos um bloco de uma aula primeiro.'); tela(h('section', { class: 'caixa' }, h('h2', null, 'Prova surpresa'), h('p', null, 'Sem aulas estudadas ainda.'), botaoSeguir())); return; }
  const nAulas = new Set(itens.map(x => x.aulaId)).size;
  quadroNaCena(a ? 'prova' : 'surpresa!', `${itens.length} questões`);
  falar(a ? `Prova da aula: ${itens.length} questões. Sem consultar, hein?` : `Prova surpresa! ${itens.length} questões misturando ${plural(nAulas, 'aula')}. Misturar assunto cansa mais, mas fixa muito melhor.`);
  const res = [];
  let i = 0;
  render();
  function render() {
    if (i >= itens.length) return fim();
    const it = itens[i];
    const au = aulaPorId(it.aulaId);
    const caixa = h('section', { class: 'caixa' },
      h('div', { class: 'cab' }, h('h2', null, (a ? 'Prova da aula' : 'Prova surpresa') + ` · ${i + 1}/${itens.length}`), h('span', { class: 'chip' }, au ? au.titulo.slice(0, 32) : '')),
      questao(it.q, { aoResponder: r => {
        if (r.ajuste) { res[res.length - 1].acertou = r.acertou; E.qstats[it.qid] && (E.qstats[it.qid].erroConfiante = r.acertou < 1 && r.confianca === 3); salvar(); return; }
        D.registrarResposta(E, { qid: it.qid, aulaId: it.aulaId, acertou: r.acertou, confianca: r.confianca, modo: a ? 'prova-aula' : 'surpresa' }, d);
        let virou = false;
        if (r.acertou < 1) virou = D.questaoParaCartao(E, it, d);
        res.push({ ...it, ...r, virou });
        salvar();
        caixa.append(h('div', { class: 'acoes' }, virou ? h('small', { class: 'nota' }, 'Virou cartão pra revisar.') : null,
          h('button', { class: 'bt lima grande', onclick: () => { i++; render(); } }, i + 1 < itens.length ? 'Próxima →' : 'Ver resultado')));
        caixa.querySelector('.acoes .bt').focus();
      } }));
    tela(caixa);
  }
  function fim() {
    if (!a) { E.dias[d] = E.dias[d] || {}; E.dias[d].prova = true; salvar(); }
    const pontos = res.reduce((s, r) => s + r.acertou, 0);
    const pct = Math.round(100 * pontos / res.length);
    const erros = res.filter(r => r.acertou < 1);
    const confErr = res.filter(r => r.acertou < 1 && r.confianca === 3).length;
    estado(pct >= 70 ? 'comemorando' : 'cocando');
    falar(pct >= 80 ? `Mandou muito: ${pct}%!` : pct >= 50 ? `${pct}%. Bom, e os erros viraram cartões pra voltar nos próximos dias.` : `${pct}%. Relaxa: errar na prova é o que mais ensina. Os erros voltam como cartões.`, { estado: pct >= 70 ? 'comemorando' : 'falando' });
    const porAula = {};
    erros.forEach(r => { (porAula[r.aulaId] = porAula[r.aulaId] || []).push(r); });
    tela(h('section', { class: 'caixa' },
      h('h2', null, `Resultado: ${pontos.toString().replace('.', ',')} de ${res.length}`),
      h('div', { class: 'placar' }, res.map((r, k) => h('span', { class: r.acertou >= 1 ? 'ok' : r.acertou > 0 ? 'meio' : 'nao', title: 'Questão ' + (k + 1) }))),
      confErr ? h('p', { class: 'alerta' }, `${plural(confErr, 'erro', 'erros')} com "certeza": é aí que mora a ilusão de saber. Esses voltam primeiro.`) : null,
      erros.length ? [h('h3', null, 'O que revisar'), h('ul', { class: 'revisar' }, Object.entries(porAula).map(([aid, rs]) => {
        const au = aulaPorId(aid);
        return h('li', null, h('b', null, au ? au.titulo : 'Aula'), ': ', [...new Set(rs.map(r => r.q.fonte || 'questão'))].join(', '), ' · ', h('a', { href: '#/resumo/' + aid }, 'ver resumo'));
      }))] : h('p', null, 'Gabaritou. O espaçamento vai trazer essas questões de volta mais pra frente.'),
      h('div', { class: 'acoes' }, botaoSeguir(), a && IA.pronto ? h('button', { class: 'bt', onclick: async e => {
        e.target.disabled = true; estado('pensando');
        try { const novas = await IA.maisQuestoes(a, await material(a.id)); a.pacote.questoes.push(...novas); salvar(); aviso(plural(novas.length, 'questão nova', 'questões novas') + ' na aula.'); estado('comemorando'); }
        catch (err) { aviso(err.message, 'erro'); estado('cocando'); }
      } }, 'Gerar mais questões dessa aula') : null)));
  }
}

// ---------------------------------------------------------------------------
// CARTÕES (revisão espaçada FSRS)
// ---------------------------------------------------------------------------
function vCartoes(aulaId) {
  const d = hoje();
  let fila = D.cartoesDeHoje(E, d, aulaId ? 999 : CFG.novosPorDia, aulaId || null);
  const avaliados = new Set();
  let feitos = 0, acertos = 0;
  const total = fila.length;
  if (!fila.length) {
    const prox = E.cartoes.filter(c => !aulaId || c.aulaId === aulaId).map(c => c.srs.proxima).sort((x, y) => x - y)[0];
    estado('dormindo');
    falar(E.cartoes.length ? `Nenhum cartão vencido. O próximo vence ${prox != null ? textoDias(prox - d) : 'mais pra frente'}.` : 'Ainda não tem cartão. Eles entram no baralho quando você termina uma aula.', { depois: 'dormindo' });
    quadroNaCena('cartões', 'em dia');
    tela(h('section', { class: 'caixa' }, h('h2', null, 'Cartões'), h('p', null, 'Tudo em dia por aqui.'), h('div', { class: 'acoes' }, botaoSeguir())));
    return;
  }
  falar(`${plural(total, 'cartão', 'cartões')}. Tenta lembrar ANTES de virar: o esforço de puxar da memória é o que fixa.`, { voz: false });
  render();
  function render() {
    if (!fila.length) return fim();
    const c = fila[0];
    const au = aulaPorId(c.aulaId);
    quadroNaCena(`${feitos}/${total}`, 'cartões');
    estado('parado');
    const tentativa = h('input', { class: 'tentativa', placeholder: 'Escreve o que lembra (opcional)', 'aria-label': 'Sua tentativa (opcional)' });
    const verso = h('div', { class: 'verso', hidden: true });
    const botoes = h('div', { class: 'notas', hidden: true });
    const virar = h('button', { class: 'bt lima grande', onclick: mostrarVerso }, 'Mostrar resposta');
    const carta = h('section', { class: 'caixa cartao' },
      h('div', { class: 'cab' }, h('span', { class: 'chip' }, au ? au.titulo.slice(0, 34) : ''), h('small', null, `${feitos + 1} de ${Math.max(total, feitos + fila.length)}`)),
      h('p', { class: 'frente' }, c.frente),
      tentativa, virar, verso, botoes);
    tela(carta);
    tentativa.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); mostrarVerso(); } });
    function mostrarVerso() {
      virar.hidden = true; tentativa.readOnly = true;
      verso.hidden = false;
      trocar(verso, h('p', null, c.verso), c.fonte ? h('p', { class: 'fonte' }, 'Fonte: ' + c.fonte) : null);
      if (tentativa.value.trim()) {
        const cobre = corrigirLocal(tentativa.value, [], c.verso).frac;
        verso.prepend(h('p', { class: 'nota' }, cobre >= 0.5 ? 'Sua resposta parece bater. Confere e marca com honestidade.' : 'Compara com a sua resposta e marca com honestidade.'));
      }
      const pv = avaliados.has(c.id) ? [0, 0, 0, 0] : previa(c.srs, d);
      botoes.hidden = false;
      trocar(botoes, ...[[1, 'Errei'], [2, 'Difícil'], [3, 'Bom'], [4, 'Fácil']].map(([n, t], k) =>
        h('button', { class: 'bt nota n' + n, onclick: () => avaliar(n) }, h('b', null, t), h('small', null, avaliados.has(c.id) ? (n === 1 ? 'de novo' : 'ok') : n === 1 ? 'hoje de novo' : rotuloCurto(pv[k])))));
      botoes.querySelector('.n3').focus();
    }
    function avaliar(n) {
      if (!avaliados.has(c.id)) {
        D.avaliarCartao(E, c, n, d); avaliados.add(c.id); feitos++;
        if (n >= 2) acertos++;
      }
      fila.shift();
      if (n === 1) { fila.splice(Math.min(fila.length, 3), 0, c); estado('cocando'); } // reaprende ainda hoje (reaprendizagem sucessiva)
      else estado('comemorando');
      salvar();
      setTimeout(render, n === 1 ? 350 : 250);
    }
    carta._tecla = e => {
      if (e.target.tagName === 'TEXTAREA' || (e.target.tagName === 'INPUT' && e.key !== 'Enter')) return;
      if (!botoes.hidden && /^[1-4]$/.test(e.key)) avaliar(Number(e.key));
      else if (botoes.hidden && e.key === ' ') { e.preventDefault(); mostrarVerso(); }
    };
    teclaAtual = carta._tecla;
  }
  function fim() {
    teclaAtual = null;
    estado('comemorando');
    const pct = feitos ? Math.round(100 * acertos / feitos) : 0;
    falar(`Fechou! ${plural(feitos, 'cartão', 'cartões')}, ${pct}% lembrados de primeira. Os que você errou voltam amanhã.`, { estado: 'comemorando' });
    quadroNaCena('feito!', `${feitos} cartões`);
    tela(h('section', { class: 'caixa' }, h('h2', null, 'Revisão feita'),
      h('p', null, `${plural(feitos, 'cartão', 'cartões')} · ${pct}% lembrados de primeira.`),
      h('div', { class: 'acoes' }, botaoSeguir())));
  }
}
let teclaAtual = null;
document.addEventListener('keydown', e => { if (teclaAtual && document.body.dataset.vista === 'cartoes') teclaAtual(e); });

// ---------------------------------------------------------------------------
// RESUMO (com 1 minuto de lembrança antes)
// ---------------------------------------------------------------------------
async function vResumo(id) {
  const a = aulaPorId(id);
  if (!a) return ir('');
  quadroNaCena('resumo', a.titulo.slice(0, 26));
  if (!a.progresso.recordacao && !a.progresso.checagem) {
    falar('Antes de ler: 1 minuto escrevendo tudo que você lembra dessa aula. Puxar da memória fixa muito mais do que reler. Depois eu te mostro o que ficou de fora.');
    const ta = h('textarea', { rows: 6, placeholder: 'Tudo que vier na cabeça, em tópicos mesmo…' });
    tela(h('section', { class: 'caixa' }, h('h2', null, 'Primeiro, lembra'),
      h('p', { class: 'nota' }, 'Pode ser bagunçado. Se não lembrar nada, tudo bem: escreve o que imagina que a aula tem.'), ta,
      h('div', { class: 'acoes' },
        h('button', { class: 'bt lima grande', onclick: () => { a.progresso.recordacao = { texto: ta.value, dia: hoje() }; D.marcarDia(E, hoje(), 'minutos', 1); salvar(); vResumo(id); } }, 'Pronto, mostrar o resumo'),
        h('button', { class: 'bt', onclick: () => { a.progresso.recordacao = { texto: '', dia: hoje(), pulou: true }; salvar(); vResumo(id); } }, 'Pular'))));
    return;
  }
  const r = a.pacote.resumo;
  const recTexto = (a.progresso.recordacao && a.progresso.recordacao.texto) || '';
  // tópicos ligados a erros
  const errosTxt = E.respostas.filter(x => x.aulaId === a.id && x.acertou < 1).map(x => {
    const [, tipo, n] = x.qid.match(/:(q|b)(\d+)$/) || [];
    const q = tipo === 'q' ? a.pacote.questoes[n] : a.pacote.blocos[n] && a.pacote.blocos[n].checagem;
    return q ? q.enunciado + ' ' + (q.explicacao || '') + ' ' + (q.fonte || '') : '';
  }).join(' ');
  const pags = s => (String(s || '').match(/\d+/g) || []).map(Number);
  const errouTopico = t => errosTxt && (t.fonte && pags(t.fonte).some(p => pags(errosTxt).includes(p)) || cobreTermo(errosTxt, t.titulo));
  const lembrou = t => recTexto && cobreTermo(recTexto, t.titulo + ' ' + t.texto.split(' ').slice(0, 6).join(' '));
  const nErr = r.topicos.filter(errouTopico).length;
  falar(recTexto ? `Comparei com o que você lembrou: marquei em verde o que veio e em amarelo o que ficou de fora.${nErr ? ' Os tópicos com erro nas questões estão com alerta.' : ''}` : 'Aqui o essencial. Os tópicos onde você errou questão estão marcados.');
  tela(
    h('section', { class: 'caixa resumo' },
      h('p', { class: 'migalha' }, h('a', { href: '#/aula/' + a.id }, '← ' + a.titulo)),
      h('h2', null, 'Resumo'),
      a.pacote.ideia_central ? h('p', { class: 'ideia' }, a.pacote.ideia_central) : null,
      r.mapa ? h('div', { class: 'lousa mapa', html: desenharMapaResumo(r.mapa) }) : null,
      h('ol', { class: 'topicos' }, r.topicos.map(t => h('li', { class: [errouTopico(t) ? 'errou' : '', recTexto ? (lembrou(t) ? 'lembrou' : 'faltou') : ''].join(' ') },
        h('b', null, t.titulo), errouTopico(t) ? h('span', { class: 'chip nao' }, 'errou questão') : null, recTexto ? h('span', { class: 'chip ' + (lembrou(t) ? 'ok' : 'meio') }, lembrou(t) ? 'lembrou' : 'esqueceu') : null,
        h('p', null, t.texto), t.fonte ? h('small', { class: 'fonte' }, t.fonte) : null))),
      r.glossario.length ? [h('h3', null, 'Glossário'), h('dl', { class: 'glossario' }, r.glossario.map(g => [h('dt', null, g.termo), h('dd', null, g.definicao)]))] : null,
      a.pacote.servico ? [h('h3', null, 'Como isso vira serviço'), h('p', null, a.pacote.servico)] : null,
      h('div', { class: 'acoes' }, h('a', { class: 'bt lima', href: '#/prova/' + a.id }, 'Testar agora'), h('button', { class: 'bt', onclick: () => window.print() }, 'Imprimir'))),
  );
}

// ---------------------------------------------------------------------------
// PERGUNTE AO PROFESSOR
// ---------------------------------------------------------------------------
async function vPergunte(id) {
  const todas = id === 'todas' || !id;
  const a = todas ? null : aulaPorId(id);
  if (!todas && !a) return ir('');
  const chave = todas ? 'todas' : a.id;
  const hist = E.chat[chave] || (E.chat[chave] = []);
  quadroNaCena('dúvidas?', todas ? 'todas as aulas' : a.titulo.slice(0, 24));
  falar(todas ? 'Pergunta qualquer coisa das suas aulas. Eu respondo só com o material e digo de onde tirei.' : 'Manda a dúvida dessa aula. Se não estiver no material, eu te falo.');
  const lista = h('div', { class: 'chat', 'aria-live': 'polite' });
  const desenhar = () => { trocar(lista, ...hist.map(m => h('div', { class: 'msg ' + m.quem }, h('p', null, m.texto), m.fontes && m.fontes.length ? h('small', { class: 'fonte' }, 'Fonte: ' + m.fontes.join('; ')) : null))); lista.scrollTop = lista.scrollHeight; };
  const entrada = h('input', { placeholder: 'ex.: qual a diferença entre viés e variância?', 'aria-label': 'Sua pergunta' });
  async function contexto(pergunta) {
    if (!todas) return (await material(a.id)).slice(0, LIMITE_MATERIAL);
    const docs = [];
    for (const au of E.aulas) docs.push({ aula: au.titulo, texto: await material(au.id) });
    return buscar(pergunta, docs, 80000).map(t => `### Aula: ${t.aula}\n${t.texto}`).join('\n\n');
  }
  const form = h('form', { class: 'perguntar', onsubmit: async e => {
    e.preventDefault();
    const p = entrada.value.trim(); if (!p) return;
    entrada.value = '';
    hist.push({ quem: 'eu', texto: p }); desenhar();
    if (!IA.pronto) {
      const ctx = await contexto(p);
      const prompt = `${SISTEMA}\n\nMATERIAL:\n${ctx}\n\n${promptPergunta(p, hist.slice(0, -1))}\n(Responda em texto normal, não precisa de JSON.)`;
      await navigator.clipboard.writeText(prompt).catch(() => {});
      hist.push({ quem: 'prof', texto: 'Sem IA configurada aqui. Copiei a pergunta com o material: cola no Claude (claude.ai) que ele responde. Ou coloca a chave grátis do Gemini em Ajustes.' });
      desenhar(); salvar(); return;
    }
    estado('pensando');
    try {
      const r = await IA.perguntar(p, await contexto(p), hist.slice(0, -1));
      hist.push({ quem: 'prof', texto: r.resposta, fontes: r.fontes });
      falar(r.resposta, { estado: r.no_material ? 'cocando' : 'falando' });
    } catch (err) { hist.push({ quem: 'prof', texto: 'Deu erro: ' + err.message }); estado('cocando'); }
    if (hist.length > 60) hist.splice(0, hist.length - 60);
    desenhar(); salvar();
  } }, entrada, h('button', { class: 'bt lima', type: 'submit' }, 'Perguntar'));
  tela(h('section', { class: 'caixa' },
    h('p', { class: 'migalha' }, todas ? h('a', { href: '#/' }, '← Início') : h('a', { href: '#/aula/' + a.id }, '← ' + a.titulo)),
    h('h2', null, 'Pergunte ao professor'),
    lista, form,
    hist.length ? h('button', { class: 'bt mini', onclick: () => { hist.length = 0; salvar(); desenhar(); } }, 'Limpar conversa') : null));
  desenhar();
  entrada.focus();
}

// ---------------------------------------------------------------------------
// MATERIAL
// ---------------------------------------------------------------------------
async function vMaterial(id) {
  const a = aulaPorId(id);
  if (!a) return ir('');
  const t = await material(a.id);
  falar('Esse é o texto que eu li do seu material. É só daqui que eu tiro as aulas e as respostas.', { voz: false });
  tela(h('section', { class: 'caixa' },
    h('p', { class: 'migalha' }, h('a', { href: '#/aula/' + a.id }, '← ' + a.titulo)),
    h('h2', null, 'Material da aula'),
    h('p', { class: 'nota' }, `${a.fontes.map(f => f.nome + (f.paginas ? ` (${f.paginas} págs.)` : '')).join(', ')} · ${Math.round(t.length / 1000)} mil caracteres`),
    h('div', { class: 'acoes' }, h('button', { class: 'bt', onclick: async () => { await navigator.clipboard.writeText(t); aviso('Material copiado.'); } }, 'Copiar texto')),
    h('pre', { class: 'material' }, t)));
}

// ---------------------------------------------------------------------------
// AJUSTES
// ---------------------------------------------------------------------------
function vAjustes() {
  estado('parado');
  falar('Aqui você liga a IA. O jeito mais fácil e grátis é o Gemini: pega a chave no Google AI Studio e cola aqui. Ela fica só neste navegador.', { voz: false });
  quadroNaCena('ajustes', '');
  const c = { ...CFG };
  const status = h('p', { class: 'status', 'aria-live': 'polite' });
  const chave = h('input', { type: 'password', value: c.chave || '', placeholder: 'cola a chave aqui', autocomplete: 'off', spellcheck: 'false' });
  const modelo = h('input', { value: c.modelo || '', placeholder: '' });
  const onde = h('p', { class: 'nota' });
  const blocoChave = h('div', null, h('label', null, 'Chave da API', chave), onde, h('label', null, 'Modelo (deixa em branco pro padrão)', modelo));
  const atualizarProv = () => {
    const pv = PROVEDORES[c.provedor];
    modelo.placeholder = pv.modelo ? 'padrão: ' + pv.modelo : '';
    blocoChave.hidden = c.provedor === 'manual';
    trocar(onde, pv.dica + ' ', h('a', { href: pv.ondeChave, target: '_blank', rel: 'noopener' }, c.provedor === 'manual' ? 'Abrir o Claude' : 'Onde pego a chave'));
  };
  const provs = h('div', { class: 'provedores', role: 'radiogroup', 'aria-label': 'Provedor de IA' }, Object.entries(PROVEDORES).map(([k, pv]) =>
    h('label', { class: 'prov' }, h('input', { type: 'radio', name: 'prov', value: k, checked: c.provedor === k, onchange: () => { c.provedor = k; atualizarProv(); } }),
      h('span', null, h('b', null, pv.nome, k === 'gemini' ? h('em', { class: 'chip ok' }, 'recomendado') : null), h('small', null, pv.dica)))));
  atualizarProv();
  const guardar = () => { c.chave = chave.value.trim(); c.modelo = modelo.value.trim(); CFG = { ...CFG, ...c }; D.salvarConfig(CFG); IA = new ProfessorService(CFG); };
  const nome = h('input', { value: c.nome || '' });
  const voz = h('input', { type: 'checkbox', checked: !!c.voz });
  const vel = h('input', { type: 'range', min: '0.8', max: '1.5', step: '0.05', value: String(c.velocidade || 1.05) });
  const novos = h('input', { type: 'number', min: '5', max: '100', value: String(c.novosPorDia || 20) });
  const importar = h('input', { type: 'file', accept: 'application/json,.json', class: 'sr', id: 'imp', onchange: async e => {
    const f = e.target.files[0]; if (!f) return;
    try {
      const j = JSON.parse(await f.text());
      if (!j.estado || !Array.isArray(j.estado.aulas)) throw new Error('Arquivo não é um backup do Professor Pixel.');
      if (!confirm('Trocar tudo que está aqui pelo backup?')) return;
      E = j.estado; await salvarJa();
      for (const [k, v] of Object.entries(j.materiais || {})) await D.kvGravar('mat:' + k, v);
      aviso('Backup restaurado.'); ir('');
    } catch (err) { aviso(err.message, 'erro'); }
  } });
  tela(
    h('section', { class: 'caixa form' },
      h('h2', null, 'Inteligência artificial'),
      provs, blocoChave,
      h('div', { class: 'acoes' },
        h('button', { class: 'bt lima', onclick: async () => {
          guardar();
          if (!IA.pronto) { status.textContent = c.provedor === 'manual' ? 'Salvo: modo copiar e colar.' : 'Falta a chave.'; return; }
          status.textContent = 'Testando…'; estado('pensando');
          try { await IA.testar(); status.textContent = 'Funcionando! Salvo.'; estado('comemorando'); }
          catch (e) { status.textContent = 'Não funcionou: ' + e.message; estado('cocando'); }
        } }, 'Salvar e testar')),
      status,
      h('p', { class: 'nota' }, 'A chave fica só neste navegador (não vai pro GitHub nem pra lugar nenhum além do provedor que você escolheu). Se usar outro aparelho, cola a chave lá também. No plano grátis do Gemini o Google pode usar o conteúdo pra melhorar os modelos; não suba nada sigiloso.'),
    ),
    h('section', { class: 'caixa form' },
      h('h2', null, 'Estudo'),
      h('label', null, 'Como o professor te chama', nome),
      h('label', { class: 'linha' }, voz, ' Professor lê o balão em voz alta'),
      h('label', null, 'Velocidade da voz', vel),
      h('label', null, 'Cartões novos por dia (no máximo)', novos),
      h('button', { class: 'bt', onclick: () => { CFG.nome = nome.value.trim(); CFG.voz = voz.checked; CFG.velocidade = Number(vel.value); CFG.novosPorDia = Math.max(1, Number(novos.value) || 20); D.salvarConfig(CFG); aviso('Salvo.'); } }, 'Salvar')),
    h('section', { class: 'caixa form' },
      h('h2', null, 'Backup'),
      h('p', { class: 'nota' }, 'Tudo fica neste navegador. Exporta de vez em quando, e usa o arquivo pra levar pro celular.'),
      h('div', { class: 'acoes' },
        h('button', { class: 'bt', onclick: async () => {
          const materiais = {};
          for (const au of E.aulas) materiais[au.id] = await material(au.id);
          const blob = new Blob([JSON.stringify({ app: 'professor-pixel', versao: 1, exportado: new Date().toISOString(), estado: E, materiais })], { type: 'application/json' });
          const url = URL.createObjectURL(blob);
          h('a', { href: url, download: `professor-pixel-${D.isoDoDia(D.diaReal())}.json` }).click();
          setTimeout(() => URL.revokeObjectURL(url), 2000);
        } }, 'Exportar backup'),
        importar, h('label', { class: 'bt', for: 'imp' }, 'Importar backup'),
        h('button', { class: 'bt vermelho', onclick: async () => {
          if (!confirm('Apagar TODAS as aulas, cartões e progresso? (a chave da IA continua)')) return;
          for (const k of await D.kvChaves()) await D.kvApagar(k);
          E = D.estadoVazio(); semear(); await salvarJa(); aviso('Tudo zerado.'); ir('');
        } }, 'Zerar tudo'))),
    h('details', { class: 'caixa' }, h('summary', null, 'Teste do tempo (pra conferir o espaçamento)'),
      h('p', { class: 'nota' }, 'Avança o relógio do app sem esperar. Hoje no app: ' + D.textoData(hoje()) + (CFG.offsetDias ? ` (+${CFG.offsetDias})` : '')),
      h('div', { class: 'acoes' },
        h('button', { class: 'bt', onclick: () => { CFG.offsetDias = (CFG.offsetDias || 0) + 1; D.salvarConfig(CFG); aviso('Avancei 1 dia.'); rotear(); } }, 'Avançar 1 dia'),
        h('button', { class: 'bt', onclick: () => { CFG.offsetDias = (CFG.offsetDias || 0) + 7; D.salvarConfig(CFG); aviso('Avancei 7 dias.'); rotear(); } }, 'Avançar 7 dias'),
        h('button', { class: 'bt', onclick: () => { CFG.offsetDias = 0; D.salvarConfig(CFG); aviso('De volta pra hoje.'); rotear(); } }, 'Voltar pra hoje'))),
    h('section', { class: 'caixa nota' }, h('h2', null, 'Por que o app é assim'),
      h('ul', { class: 'ciencia' },
        h('li', null, h('b', null, 'Testar em vez de reler. '), 'Puxar da memória é a técnica de maior utilidade na revisão de Dunlosky e colegas (2013). Por isso tudo aqui é pergunta.'),
        h('li', null, h('b', null, 'Pergunta antes da explicação. '), 'Errar um pré-teste melhora o aprendizado do que vem depois (efeito do pré-teste).'),
        h('li', null, h('b', null, 'Espaçar. '), 'Os cartões usam o FSRS, o algoritmo do Anki: cada cartão volta quando sua chance de lembrar cai pra 90%.'),
        h('li', null, h('b', null, 'Reaprender até acertar. '), 'Cartão errado volta na mesma sessão até você acertar (reaprendizagem sucessiva).'),
        h('li', null, h('b', null, 'Misturar. '), 'A prova surpresa intercala aulas e matérias (prática intercalada).'),
        h('li', null, h('b', null, 'Confiança. '), 'Erro com "certeza" ganha prioridade: corrigir esses é o que mais rende (efeito de hipercorreção).'),
        h('li', null, h('b', null, 'Explicar com as suas palavras. '), 'Autoexplicação e técnica Feynman no fim de cada aula.'),
        h('li', null, h('b', null, 'Quadro + fala curta. '), 'Desenho da estrutura junto do texto, em pedaços (dupla codificação e princípios de Mayer).'),
        h('li', null, h('b', null, 'Resumo depois de lembrar. '), 'Resumir e reler têm baixa utilidade sozinhos; aqui o resumo vem depois de 1 minuto de lembrança e mostra o que ficou de fora.'))),
  );
}

// ---------------------------------------------------------------------------
// SESSÃO (atalho)
// ---------------------------------------------------------------------------
function vSessao() { const passos = planoDeHoje(); if (!passos.length) return ir(''); SESSAO = { passos, i: 0 }; ir(passos[0].rota); }

// ---------------------------------------------------------------------------
// clique no professor (estilo bichinho): faz uma pergunta rápida de um cartão
// ---------------------------------------------------------------------------
function cutucar() {
  const vistos = E.cartoes.filter(c => c.srs.reps > 0);
  const pool = vistos.length ? vistos : E.cartoes;
  if (!pool.length) { estado('comemorando'); falar(['Opa! Tô aqui.', 'Sobe uma aula que eu te dou ela de novo.', 'Bora estudar?'][Math.floor(Math.random() * 3)], { estado: 'comemorando' }); return; }
  const c = pool[Math.floor(Math.random() * pool.length)];
  falar('Rapidinho: ' + c.frente + ' (pensa… toca de novo pra ver)', { voz: true });
  cutucar.pendente = c;
  setTimeout(() => { if (cutucar.pendente === c) cutucar.pendente = null; }, 20000);
}
function cutucarOuResponder() {
  if (cutucar.pendente) { const c = cutucar.pendente; cutucar.pendente = null; falar(c.verso, { estado: 'comemorando' }); return; }
  cutucar();
}

// ---------------------------------------------------------------------------
// início
// ---------------------------------------------------------------------------
function semear() {
  const disc = D.acharDisciplina(E, 'Fundamentos de IA');
  const a = D.novaAula(E, { disciplinaId: disc.id, titulo: 'IA, machine learning e deep learning', data: null, fontes: [{ tipo: 'texto', nome: 'exemplo do Professor Pixel' }], pacote: normalizarPacote(JSON.parse(JSON.stringify(DEMO_PACOTE))), demo: true });
  D.kvGravar('mat:' + a.id, DEMO_MATERIAL);
}

async function iniciar() {
  const canvas = $('#cena');
  cena = new Cena(canvas);
  cena.iniciar();
  canvas.addEventListener('click', cutucarOuResponder);
  canvas.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); cutucarOuResponder(); } });
  const lq = $('#lousaCena');
  Object.assign(lq.style, { left: (QUADRO.x / LARG * 100) + '%', top: (QUADRO.y / ALT * 100) + '%', width: (QUADRO.w / LARG * 100) + '%', height: (QUADRO.h / ALT * 100) + '%' });
  try {
    const salvo = await D.kvLer('estado');
    if (salvo && salvo.versao) E = { ...D.estadoVazio(), ...salvo };
    else { semear(); await salvarJa(); }
  } catch (e) { console.error(e); aviso('Este navegador bloqueou o armazenamento: o progresso não vai ficar salvo.', 'erro'); if (!E.aulas.length) semear(); }
  window.addEventListener('hashchange', rotear);
  rotear();
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => {});
  window.__pp = { get E() { return E; }, D, IA: () => IA, hoje, salvarJa };
}
iniciar();
