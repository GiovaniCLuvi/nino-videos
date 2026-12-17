// Quadro-negro do professor: desenha a estrutura do conceito em SVG (fluxo, mapa, comparação, linha do tempo).
// Cada pedaço tem data-passo pra aparecer junto com a fala (segmentação, princípios de Mayer).

const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export function quebrar(texto, max) {
  const palavras = String(texto || '').split(/\s+/).filter(Boolean);
  const linhas = [];
  let l = '';
  for (const p of palavras) {
    if (!l) l = p;
    else if ((l + ' ' + p).length <= max) l += ' ' + p;
    else { linhas.push(l); l = p; }
  }
  if (l) linhas.push(l);
  return linhas.length ? linhas : [''];
}

function texto(x, y, t, { max = 18, tam = 13, cor = 'var(--giz)', peso = 400, ancora = 'middle', fonte = 'corpo', maxLinhas = 4 } = {}) {
  let linhas = quebrar(t, max);
  if (linhas.length > maxLinhas) { linhas = linhas.slice(0, maxLinhas); linhas[maxLinhas - 1] += '…'; }
  const alt = tam * 1.2;
  const y0 = y - (linhas.length - 1) * alt / 2;
  return `<text x="${x}" y="${y0}" text-anchor="${ancora}" dominant-baseline="middle" font-size="${tam}" font-weight="${peso}" fill="${cor}" class="q-${fonte}">${linhas.map((ln, i) => `<tspan x="${x}" dy="${i ? alt : 0}">${esc(ln)}</tspan>`).join('')}</text>`;
}

function caixa(x, y, w, h, destaque) {
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${destaque ? 'rgba(200,255,0,.10)' : 'rgba(238,242,246,.04)'}" stroke="${destaque ? 'var(--lima)' : 'var(--giz)'}" stroke-width="2" stroke-dasharray="${destaque ? '' : '0'}" class="q-traco"/>`;
}

function seta(x1, y1, x2, y2) {
  const a = Math.atan2(y2 - y1, x2 - x1), s = 7;
  const p1 = [x2 - s * Math.cos(a - 0.45), y2 - s * Math.sin(a - 0.45)], p2 = [x2 - s * Math.cos(a + 0.45), y2 - s * Math.sin(a + 0.45)];
  return `<path d="M${x1} ${y1} L${x2} ${y2} M${p1[0].toFixed(1)} ${p1[1].toFixed(1)} L${x2} ${y2} L${p2[0].toFixed(1)} ${p2[1].toFixed(1)}" stroke="var(--giz)" stroke-width="2" fill="none" stroke-linecap="round" class="q-traco"/>`;
}

const g = (passo, conteudo) => `<g class="q-el" data-passo="${passo}">${conteudo}</g>`;

function fluxo(q, W, H, topo) {
  const n = q.passos.length;
  const porLinha = n <= 3 ? n : n === 4 ? 2 : 3;
  const linhas = Math.ceil(n / porLinha);
  const gx = 26, gy = 26;
  const w = (W - 24 - gx * (porLinha - 1)) / porLinha;
  const h = Math.min(64, (H - topo - 14 - gy * (linhas - 1)) / linhas);
  const pos = q.passos.map((_, i) => {
    const lin = Math.floor(i / porLinha), col = i % porLinha;
    const usados = Math.min(porLinha, n - lin * porLinha);
    const off = (porLinha - usados) * (w + gx) / 2;
    return { x: 12 + off + col * (w + gx), y: topo + 6 + lin * (h + gy) };
  });
  let s = '';
  q.passos.forEach((p, i) => {
    const { x, y } = pos[i];
    let conteudo = caixa(x, y, w, h, i === n - 1) + `<text x="${x + 7}" y="${y + 12}" font-size="10" fill="var(--lima)" class="q-titulo">${i + 1}</text>` + texto(x + w / 2, y + h / 2 + 2, p, { max: Math.max(10, Math.floor(w / 7.2)), tam: 12.5, maxLinhas: 3 });
    if (i > 0) {
      const a = pos[i - 1];
      conteudo = (a.y === y ? seta(a.x + w + 3, a.y + h / 2, x - 3, y + h / 2) : seta(a.x + w / 2, a.y + h + 3, x + w / 2, y - 3)) + conteudo;
    }
    s += g(i, conteudo);
  });
  return { s, passos: n };
}

function mapa(q, W, H, topo) {
  const cx = W / 2, cy = topo + (H - topo) / 2 + 2;
  const n = q.ramos.length;
  const rx = W / 2 - 70, ry = (H - topo) / 2 - 22;
  let s = g(0, `<ellipse cx="${cx}" cy="${cy}" rx="62" ry="26" fill="rgba(200,255,0,.12)" stroke="var(--lima)" stroke-width="2.5" class="q-traco"/>` + texto(cx, cy, q.centro, { max: 16, tam: 13, peso: 700, cor: 'var(--lima)', maxLinhas: 2 }));
  q.ramos.forEach((r, i) => {
    const ang = -Math.PI / 2 + (i + 0.5) * 2 * Math.PI / n + (n === 2 ? Math.PI / 2 : 0);
    const x = cx + rx * Math.cos(ang), y = cy + ry * Math.sin(ang);
    const ex = cx + 62 * Math.cos(ang), ey = cy + 26 * Math.sin(ang);
    const w = 118, h = 36;
    s += g(i + 1, `<path d="M${ex.toFixed(1)} ${ey.toFixed(1)} L${(x - (w / 2) * Math.cos(ang) * 0.9).toFixed(1)} ${(y - (h / 2) * Math.sin(ang) * 0.9).toFixed(1)}" stroke="var(--giz)" stroke-width="2" stroke-dasharray="4 3" class="q-traco"/>` +
      caixa(x - w / 2, y - h / 2, w, h) + texto(x, y + 1, r, { max: 17, tam: 12, maxLinhas: 2 }));
  });
  return { s, passos: n + 1 };
}

function comparacao(q, W, H, topo) {
  const w = (W - 24 - 34) / 2;
  let s = '';
  q.colunas.forEach((c, i) => {
    const x = 12 + i * (w + 34);
    let conteudo = caixa(x, topo + 4, w, 30, true) + texto(x + w / 2, topo + 20, c.titulo, { max: 22, tam: 13.5, peso: 700, cor: 'var(--lima)', maxLinhas: 1 });
    const alt = (H - topo - 50) / Math.max(3, c.itens.length);
    c.itens.forEach((it, j) => {
      const y = topo + 46 + j * alt + alt / 2 - 6;
      conteudo += `<rect x="${x + 6}" y="${y - 3}" width="6" height="6" fill="var(--giz)"/>` + texto(x + 18, y, it, { max: Math.floor((w - 20) / 6.6), tam: 12.5, ancora: 'start', maxLinhas: 2 });
    });
    s += g(i, conteudo);
  });
  s = `<text x="${W / 2}" y="${topo + 22}" text-anchor="middle" font-size="14" fill="var(--giz2)" class="q-titulo">x</text>` + s;
  return { s, passos: 2 };
}

function linhaTempo(q, W, H, topo) {
  const n = q.marcos.length;
  const y = topo + (H - topo) / 2 + 4;
  const x0 = 26, x1 = W - 26;
  let s = `<path d="M${x0 - 10} ${y} L${x1 + 10} ${y}" stroke="var(--giz)" stroke-width="2.5" class="q-traco"/>` + seta(x1, y, x1 + 14, y);
  const larg = (x1 - x0) / Math.max(1, n - 1);
  q.marcos.forEach((m, i) => {
    const x = n === 1 ? W / 2 : x0 + i * larg;
    const cima = i % 2 === 0;
    const max = Math.max(9, Math.floor(Math.min(130, larg * 1.7) / 6.6));
    s += g(i, `<rect x="${x - 5}" y="${y - 5}" width="10" height="10" fill="var(--lima)" stroke="var(--fundo)" stroke-width="2"/>` +
      `<path d="M${x} ${cima ? y - 7 : y + 7} L${x} ${cima ? y - 22 : y + 22}" stroke="var(--giz2)" stroke-width="1.5"/>` +
      texto(x, cima ? y - 32 : y + 32, m.rotulo, { max: 14, tam: 13, peso: 700, cor: 'var(--lima)', maxLinhas: 1 }) +
      texto(x, cima ? y - 56 : y + 56, m.texto, { max, tam: 11.5, maxLinhas: 2 }));
  });
  return { s, passos: n };
}

/** Devolve { svg, passos } pro quadro. */
export function desenharQuadro(q, { largura = 360, altura = 240 } = {}) {
  if (!q) return { svg: '', passos: 0 };
  const W = largura, H = altura, topo = q.titulo ? 34 : 8;
  const f = { fluxo, mapa, comparacao, linha_tempo: linhaTempo }[q.tipo];
  if (!f) return { svg: '', passos: 0 };
  const { s, passos } = f(q, W, H, topo);
  const titulo = q.titulo ? `<text x="${W / 2}" y="20" text-anchor="middle" font-size="15" fill="var(--giz)" class="q-titulo">${esc(q.titulo)}</text><path d="M${W / 2 - 60} 30 L${W / 2 + 60} 30" stroke="var(--lima)" stroke-width="2" stroke-dasharray="2 4"/>` : '';
  const svg = `<svg class="quadro-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(descreverQuadro(q))}">${titulo}${s}</svg>`;
  return { svg, passos };
}

/** Texto do quadro pra leitor de tela. */
export function descreverQuadro(q) {
  if (!q) return '';
  if (q.tipo === 'fluxo') return `${q.titulo}: ${q.passos.join(' → ')}`;
  if (q.tipo === 'mapa') return `${q.titulo}: ${q.centro} — ${q.ramos.join('; ')}`;
  if (q.tipo === 'comparacao') return `${q.titulo}: ${q.colunas.map(c => c.titulo + ' (' + c.itens.join(', ') + ')').join(' versus ')}`;
  if (q.tipo === 'linha_tempo') return `${q.titulo}: ${q.marcos.map(m => m.rotulo + ' ' + m.texto).join('; ')}`;
  return '';
}

/** Mostra os passos até n (os outros ficam escondidos). */
export function revelar(raiz, n) {
  raiz.querySelectorAll('.q-el').forEach(el => el.classList.toggle('on', Number(el.dataset.passo) < n));
}

/** Mapa mental do resumo (centro + ramos com itens). */
export function desenharMapaResumo(m) {
  if (!m) return '';
  const W = 420, H = 300, cx = W / 2, cy = H / 2;
  const n = m.ramos.length;
  let s = `<ellipse cx="${cx}" cy="${cy}" rx="70" ry="28" fill="rgba(200,255,0,.12)" stroke="var(--lima)" stroke-width="2.5"/>` + texto(cx, cy, m.centro, { max: 18, tam: 13, peso: 700, cor: 'var(--lima)', maxLinhas: 2 });
  m.ramos.forEach((r, i) => {
    const ang = -Math.PI / 2 + i * 2 * Math.PI / n + (n % 2 ? 0 : Math.PI / n);
    const x = cx + 145 * Math.cos(ang), y = cy + 100 * Math.sin(ang);
    const x0 = cx + 72 * Math.cos(ang), y0 = cy + 30 * Math.sin(ang);
    const fx = x0 + (x - x0) * 0.55, fy = y0 + (y - y0) * 0.55;
    s += `<path d="M${x0.toFixed(1)} ${y0.toFixed(1)} L${fx.toFixed(1)} ${fy.toFixed(1)}" stroke="var(--giz2)" stroke-width="1.5" stroke-dasharray="4 3"/>`;
    s += texto(x, y - 8, r.rotulo, { max: 20, tam: 12.5, peso: 700, maxLinhas: 1 });
    s += texto(x, y + 10, r.itens.join(' · '), { max: 26, tam: 10.5, cor: 'var(--giz2)', maxLinhas: 2 });
  });
  return `<svg class="quadro-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Mapa da aula: ${esc(m.centro)}">${s}</svg>`;
}
