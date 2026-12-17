// Revisão espaçada do Professor Pixel: FSRS-5 (Free Spaced Repetition Scheduler),
// o mesmo algoritmo que o Anki usa desde a versão 23.10. Em vez de caixas fixas
// (1, 3, 7, 14 dias), cada cartão tem "estabilidade" (S, em dias) e "dificuldade" (D, 1 a 10),
// e a próxima revisão cai quando a chance de você lembrar chega a 90%.
// Notas: 1 = errei, 2 = difícil, 3 = bom, 4 = fácil.
// Tudo em dias inteiros (o app conta dias pelo calendário de Brasília).

export const W = [0.40255, 1.18385, 3.173, 15.69105, 7.1949, 0.5345, 1.4604, 0.0046, 1.54575, 0.1192,
  1.01925, 1.9395, 0.11, 0.29605, 2.2698, 0.2315, 2.9898, 0.51655, 0.6621];
const DECAY = -0.5;
const FACTOR = 19 / 81;
export const RETENCAO = 0.9;
export const MAX_INTERVALO = 365;

const limitar = (x, a, b) => Math.min(b, Math.max(a, x));

/** Chance de lembrar depois de t dias com estabilidade S. */
export function retencao(t, S) { return Math.pow(1 + FACTOR * Math.max(0, t) / S, DECAY); }

/** Dias até a retenção cair pra r (com r = 0,9 dá exatamente S). */
export function intervalo(S, r = RETENCAO) {
  const dias = S / FACTOR * (Math.pow(r, 1 / DECAY) - 1);
  return limitar(Math.round(dias), 1, MAX_INTERVALO);
}

export function dificuldadeInicial(g) { return limitar(W[4] - Math.exp(W[5] * (g - 1)) + 1, 1, 10); }

function proximaDificuldade(D, g) {
  const delta = -W[6] * (g - 3);
  const linear = D + delta * (10 - D) / 9;
  return limitar(W[7] * dificuldadeInicial(4) + (1 - W[7]) * linear, 1, 10);
}

function estabilidadeAcerto(D, S, R, g) {
  const dificil = g === 2 ? W[15] : 1;
  const facil = g === 4 ? W[16] : 1;
  return S * (1 + Math.exp(W[8]) * (11 - D) * Math.pow(S, -W[9]) * (Math.exp(W[10] * (1 - R)) - 1) * dificil * facil);
}

function estabilidadeLapso(D, S, R) {
  const s = W[11] * Math.pow(D, -W[12]) * (Math.pow(S + 1, W[13]) - 1) * Math.exp(W[14] * (1 - R));
  return Math.min(s, S);
}

function estabilidadeMesmoDia(S, g) { return S * Math.exp(W[17] * (g - 3 + W[18])); }

/** Cartão novo: ainda sem revisão. `hoje` é o número do dia. */
export function cartaoNovo(hoje) { return { s: 0, d: 0, reps: 0, lapsos: 0, ultima: null, proxima: hoje }; }

/**
 * Aplica a nota e devolve o novo estado do cartão (não muda o original).
 * A primeira nota do dia é a que conta; repetir no mesmo dia usa a fórmula de revisão curta.
 */
export function revisar(c, g, hoje) {
  g = limitar(Math.round(g), 1, 4);
  const n = { ...c };
  if (!c.reps || !c.s) {
    n.s = W[g - 1];
    n.d = dificuldadeInicial(g);
  } else {
    const t = c.ultima == null ? 0 : hoje - c.ultima;
    if (t <= 0) {
      n.s = estabilidadeMesmoDia(c.s, g);
    } else {
      const R = retencao(t, c.s);
      n.s = g === 1 ? estabilidadeLapso(c.d, c.s, R) : estabilidadeAcerto(c.d, c.s, R, g);
    }
    n.d = proximaDificuldade(c.d, g);
  }
  n.s = Math.max(0.1, n.s);
  n.reps = (c.reps || 0) + 1;
  if (g === 1 && c.reps) n.lapsos = (c.lapsos || 0) + 1;
  n.ultima = hoje;
  n.proxima = hoje + (g === 1 ? 1 : intervalo(n.s));
  return n;
}

/** Quantos dias até a próxima revisão pra cada nota (pra mostrar nos botões). */
export function previa(c, hoje) {
  return [1, 2, 3, 4].map(g => revisar(c, g, hoje).proxima - hoje);
}

export function vencido(c, hoje) { return c.proxima != null && c.proxima <= hoje; }

/** Texto curto: "amanhã", "em 3 dias", "em 2 meses". */
export function textoDias(d) {
  if (d <= 0) return 'hoje';
  if (d === 1) return 'amanhã';
  if (d < 30) return `em ${d} dias`;
  const m = Math.round(d / 30);
  return m <= 1 ? 'em 1 mês' : `em ${m} meses`;
}

export function rotuloCurto(d) {
  if (d <= 0) return 'hoje';
  if (d < 30) return d + 'd';
  if (d < 365) return Math.round(d / 30) + 'm';
  return Math.round(d / 365) + 'a';
}
