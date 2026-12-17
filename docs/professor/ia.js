// O "cérebro" do Professor Pixel. Toda chamada de IA passa por aqui (o ProfessorService).
// A chave fica só no navegador do Gio (localStorage), nunca no repositório.
// Provedores: Gemini (recomendado: grátis e entende PDF e áudio), Claude e OpenAI.
// Sem chave: modo "copiar e colar" com o Claude do site (o app gera o prompt, você cola a resposta).

export const PROVEDORES = {
  gemini: { nome: 'Gemini (Google)', modelo: 'gemini-flash-latest', audio: true, pdf: true,
    ondeChave: 'https://aistudio.google.com/apikey', dica: 'Grátis no Google AI Studio. Lê PDF e áudio da aula.' },
  claude: { nome: 'Claude (Anthropic)', modelo: 'claude-sonnet-5-5', audio: false, pdf: true,
    ondeChave: 'https://console.anthropic.com/settings/keys', dica: 'Pago por uso. Ótimo pra aula refeita. Áudio: só com transcrição pronta.' },
  openai: { nome: 'OpenAI', modelo: 'gpt-5-mini', audio: true, pdf: false,
    ondeChave: 'https://platform.openai.com/api-keys', dica: 'Pago por uso. Áudio até 25 MB por arquivo.' },
  manual: { nome: 'Sem chave (copiar e colar no Claude)', modelo: '', audio: false, pdf: false,
    ondeChave: 'https://claude.ai/new', dica: 'O app monta o pedido, você cola no Claude e traz a resposta de volta.' },
};

export const LIMITE_MATERIAL = 300000; // caracteres mandados pra montar a aula

// ---------------------------------------------------------------------------
// Prompts
// ---------------------------------------------------------------------------
export const SISTEMA = `Você é o Professor Pixel, professor particular do Giovani, aluno de Gestão de IA (graduação online). \
Fala português do Brasil, informal e direto, como um professor gente boa explicando pra um colega. \
Quando ajuda, usa exemplos de automação, n8n, atendimento no WhatsApp e negócios locais (o Giovani tem uma agência de IA, a Glai). \
Regras: use SÓ o conteúdo do material recebido. Cite a fonte de cada ponto importante como "p. 3" (página do PDF) ou "12:30" (minuto do áudio), \
usando as marcas [p. N] e [mm:ss] do material. Se algo não estiver no material, diga que não está, em vez de completar de cabeça. \
Nunca invente datas, nomes de professores ou regras da faculdade. Responda SEMPRE só com JSON válido, sem texto antes ou depois e sem crases.`;

const FORMATO_QUESTAO = `{"tipo":"multipla"|"vf"|"curta","enunciado":"...","alternativas":["A","B","C","D"] (só em multipla, 4 itens),"correta":0-3 em multipla | true/false em vf | "resposta esperada em 1 frase" em curta,"explicacao":"por que a certa é certa e o erro comum, 1 a 3 frases","palavras_chave":["só em curta: 2 a 5 termos que a resposta precisa ter"],"fonte":"p. 3"}`;

const FORMATO_QUADRO = `um destes: {"tipo":"fluxo","titulo":"...","passos":["até 6 itens curtos"]} | {"tipo":"mapa","titulo":"...","centro":"...","ramos":["até 6 itens curtos"]} | {"tipo":"comparacao","titulo":"...","colunas":[{"titulo":"...","itens":["até 4"]},{"titulo":"...","itens":["até 4"]}]} | {"tipo":"linha_tempo","titulo":"...","marcos":[{"rotulo":"ano ou etapa","texto":"curto"}]}`;

export function promptAula(titulo, disciplina) {
  return `Tarefa: refazer a aula "${titulo}" (disciplina: ${disciplina}) em blocos curtos, pra quem perdeu a aula ao vivo.
Base científica que você deve seguir: pergunta antes da explicação (pré-teste), explicação em pedaços curtos com um quadro visual ao lado (dupla codificação), \
e checagem no fim de cada bloco (prática de recuperação). Mostre a estrutura do conceito no quadro, nada decorativo.
Monte de 3 a 6 blocos cobrindo o material todo, na ordem da aula. Cada explicação tem de 2 a 4 pedaços de no máximo 45 palavras cada.
Devolva JSON neste formato:
{"ideia_central":"a aula numa frase",
"blocos":[{"titulo":"...","pre_pergunta":${FORMATO_QUESTAO.replace('"tipo":"multipla"|"vf"|"curta"', '"tipo":"multipla"')},
"explicacao":["pedaço 1","pedaço 2","pedaço 3"],"exemplo":"um exemplo concreto do dia a dia de automação/negócio, 1 a 2 frases",
"quadro":${FORMATO_QUADRO},
"checagem":${FORMATO_QUESTAO.replace('"tipo":"multipla"|"vf"|"curta"', '"tipo":"multipla"|"vf"')},"fonte":"p. 2-4"}],
"explica":{"pergunta":"pergunta aberta pro aluno explicar a ideia principal com as próprias palavras","palavras_chave":["5 a 8 conceitos que uma boa explicação tem"]},
"servico":"2 a 3 frases: como essa matéria vira serviço ou produto numa agência de IA pra pequenos negócios"}`;
}

export function promptEstudo(titulo, disciplina) {
  return `Tarefa: montar o material de estudo da aula "${titulo}" (disciplina: ${disciplina}).
Devolva JSON neste formato:
{"resumo":{"topicos":[{"titulo":"...","texto":"2 a 3 frases","fonte":"p. 3"}] (5 a 8 tópicos),
"glossario":[{"termo":"...","definicao":"1 frase"}] (os termos novos da aula, até 12),
"mapa":{"centro":"tema da aula","ramos":[{"rotulo":"...","itens":["até 3 itens curtos"]}] (3 a 6 ramos)}},
"flashcards":[{"frente":"pergunta curta e específica (uma ideia por cartão)","verso":"resposta curta, até 25 palavras","fonte":"p. 3"}] (12 a 20 cartões, sem repetidos; prefira "por que" e "qual a diferença" além de definições),
"questoes":[${FORMATO_QUESTAO}] (10 a 14 questões: metade multipla, 3 a 4 vf, 3 curta; alternativas erradas plausíveis, baseadas em confusões comuns)}`;
}

export function promptPacoteUnico(titulo, disciplina) {
  return `${promptAula(titulo, disciplina)}

E, no MESMO JSON, junte também estas chaves:
${promptEstudo(titulo, disciplina).split('\n').slice(1).join('\n')}

Ou seja: um único objeto JSON com as chaves ideia_central, blocos, explica, servico, resumo, flashcards e questoes.`;
}

export const PROMPT_TRANSCRICAO = `Transcreva este arquivo em português, completo, sem resumir. \
Se for áudio ou vídeo: a cada mudança de assunto (ou a cada ~1 minuto) comece uma linha com a marca de tempo no formato [mm:ss] ou [h:mm:ss]. \
Se for PDF ou imagem: comece cada página com [p. N] e transcreva texto, tabelas e o que estiver escrito nos slides; descreva diagramas em 1 frase. \
Devolva só o texto transcrito, sem comentários.`;

export function promptCorrigir(q, resposta) {
  return `Corrija a resposta curta de um aluno. Seja justo: vale a ideia, não as palavras exatas.
Pergunta: ${q.enunciado}
Resposta esperada: ${q.correta}
Conceitos que precisam aparecer: ${(q.palavras_chave || []).join(', ') || '(não informado)'}
Resposta do aluno: ${resposta}
Devolva JSON: {"nota":0|0.5|1,"comentario":"1 a 2 frases, diga o que acertou e o que faltou"}`;
}

export function promptExplicacao(aula, texto) {
  const e = aula.pacote.explica || {};
  return `Técnica Feynman / autoexplicação: o aluno explicou com as próprias palavras a aula "${aula.titulo}".
Pergunta feita: ${e.pergunta || 'Explique a ideia principal da aula.'}
Conceitos que uma boa explicação tem: ${(e.palavras_chave || []).join(', ')}
Explicação do aluno: ${texto}
Avalie como um professor gentil e exigente. Aponte erros de conceito se houver.
Devolva JSON: {"nota":0-10,"acertou":["conceitos que ele explicou bem"],"faltou":["conceitos que faltaram ou ficaram errados"],"comentario":"2 a 3 frases, com 1 dica concreta"}`;
}

export function promptPergunta(pergunta, historico) {
  const h = (historico || []).slice(-6).map(m => `${m.quem === 'eu' ? 'Aluno' : 'Professor'}: ${m.texto}`).join('\n');
  return `${h ? 'Conversa até aqui:\n' + h + '\n\n' : ''}Pergunta do aluno: ${pergunta}
Responda só com base no material acima, citando as fontes. Se não estiver no material, diga isso e sugira onde procurar.
Devolva JSON: {"resposta":"até 120 palavras, direta, com exemplo se ajudar","fontes":["Aula X, p. 3"],"no_material":true|false}`;
}

export function promptOutroJeito(bloco) {
  return `O aluno não entendeu este trecho da aula e pediu "explica de outro jeito".
Bloco: ${bloco.titulo}
Explicação dada: ${(bloco.explicacao || []).join(' ')}
Explique de novo com OUTRA analogia, bem concreta (de preferência do mundo de automação, atendimento ou negócio local), em até 90 palavras, usando só o material.
Devolva JSON: {"explicacao":["pedaço 1","pedaço 2"]}`;
}

export function promptMaisQuestoes(titulo, jaTem) {
  return `Crie 6 questões NOVAS sobre a aula "${titulo}", diferentes destas: ${jaTem.slice(0, 30).map(q => q.enunciado).join(' | ')}
Varie o nível: algumas de aplicação ("num caso assim, o que você faria?").
Devolva JSON: {"questoes":[${FORMATO_QUESTAO}]}`;
}

// ---------------------------------------------------------------------------
// JSON: ler e normalizar o que a IA devolve
// ---------------------------------------------------------------------------
export function extrairJSON(texto) {
  if (texto && typeof texto === 'object') return texto;
  let t = String(texto || '').trim();
  t = t.replace(/^```(?:json)?\s*/i, '').replace(/```\s*$/i, '').trim();
  try { return JSON.parse(t); } catch {}
  const ini = t.search(/[{[]/);
  if (ini < 0) throw new Error('A IA não devolveu JSON.');
  const abre = t[ini], fecha = abre === '{' ? '}' : ']';
  const fim = t.lastIndexOf(fecha);
  if (fim <= ini) throw new Error('JSON incompleto (a resposta pode ter sido cortada).');
  const pedaco = t.slice(ini, fim + 1);
  try { return JSON.parse(pedaco); } catch {}
  // vírgulas sobrando antes de } ou ]
  try { return JSON.parse(pedaco.replace(/,\s*([}\]])/g, '$1')); } catch (e) {
    throw new Error('Não consegui ler o JSON da IA: ' + e.message);
  }
}

const str = v => (v == null ? '' : String(v)).trim();
const lista = v => (Array.isArray(v) ? v : v == null ? [] : [v]);
const strs = v => lista(v).map(x => typeof x === 'object' && x ? str(x.texto || x.rotulo || x.titulo || x.nome || JSON.stringify(x)) : str(x)).filter(Boolean);

export function normalizarQuestao(q, tipoPadrao) {
  if (!q || typeof q !== 'object') return null;
  let tipo = str(q.tipo).toLowerCase().replace(/[^a-z_]/g, '');
  if (['multipla_escolha', 'multiplaescolha', 'mc', 'multiple', 'escolha'].includes(tipo)) tipo = 'multipla';
  if (['verdadeiro_falso', 'verdadeirofalso', 'tf', 'vouf', 'v_f', 'boolean'].includes(tipo)) tipo = 'vf';
  if (['aberta', 'resposta_curta', 'respostacurta', 'discursiva', 'short'].includes(tipo)) tipo = 'curta';
  if (!['multipla', 'vf', 'curta'].includes(tipo)) tipo = tipoPadrao || (Array.isArray(q.alternativas) ? 'multipla' : typeof q.correta === 'boolean' ? 'vf' : 'curta');
  const enunciado = str(q.enunciado || q.pergunta);
  if (!enunciado) return null;
  const out = { tipo, enunciado, explicacao: str(q.explicacao || q.porque), fonte: str(q.fonte) };
  if (tipo === 'multipla') {
    const alts = strs(q.alternativas || q.opcoes);
    if (alts.length < 2) return null;
    let c = q.correta;
    if (typeof c === 'string') {
      const letra = c.trim().match(/^[A-Ea-e]$/);
      if (letra) c = letra[0].toUpperCase().charCodeAt(0) - 65;
      else if (/^\d+$/.test(c.trim())) c = Number(c);
      else c = alts.findIndex(a => a.toLowerCase() === c.trim().toLowerCase());
    }
    if (!Number.isInteger(c) || c < 0 || c >= alts.length) return null;
    out.alternativas = alts.map(a => a.replace(/^[A-Ea-e][).]\s+/, ''));
    out.correta = c;
  } else if (tipo === 'vf') {
    let c = q.correta;
    if (typeof c === 'string') c = /^(v|verdadeiro|true|sim|certo)/i.test(c.trim());
    if (typeof c !== 'boolean') return null;
    out.correta = c;
  } else {
    out.correta = str(q.correta || q.resposta);
    if (!out.correta) return null;
    out.palavras_chave = strs(q.palavras_chave).slice(0, 6);
  }
  return out;
}

export function normalizarQuadro(q) {
  if (!q || typeof q !== 'object') return null;
  const tipo = str(q.tipo).toLowerCase().replace(/[\s-]/g, '_').replace('linhadotempo', 'linha_tempo').replace('linha_do_tempo', 'linha_tempo');
  const titulo = str(q.titulo);
  if (tipo === 'fluxo') { const passos = strs(q.passos || q.itens).slice(0, 6); return passos.length ? { tipo, titulo, passos } : null; }
  if (tipo === 'mapa') { const ramos = strs(q.ramos || q.itens).slice(0, 6); return ramos.length ? { tipo, titulo, centro: str(q.centro) || titulo, ramos } : null; }
  if (tipo === 'comparacao') {
    const colunas = lista(q.colunas).slice(0, 2).map(c => ({ titulo: str(c && c.titulo), itens: strs(c && c.itens).slice(0, 5) })).filter(c => c.titulo || c.itens.length);
    return colunas.length === 2 ? { tipo, titulo, colunas } : null;
  }
  if (tipo === 'linha_tempo') {
    const marcos = lista(q.marcos || q.itens).slice(0, 6).map(m => typeof m === 'object' && m ? { rotulo: str(m.rotulo || m.ano || m.data), texto: str(m.texto || m.descricao) } : { rotulo: str(m), texto: '' }).filter(m => m.rotulo || m.texto);
    return marcos.length ? { tipo, titulo, marcos } : null;
  }
  return null;
}

/** Junta as partes (aula + estudo) e deixa tudo no formato que as telas esperam. */
export function normalizarPacote(bruto) {
  const p = bruto || {};
  const blocos = lista(p.blocos).map(b => {
    if (!b || typeof b !== 'object') return null;
    const pre = normalizarQuestao(b.pre_pergunta || b.prePergunta, 'multipla');
    const chec = normalizarQuestao(b.checagem, 'multipla');
    let explicacao = strs(b.explicacao);
    if (explicacao.length === 1 && explicacao[0].length > 260) explicacao = explicacao[0].split(/(?<=[.!?])\s+/).reduce((acc, f) => {
      if (!acc.length || (acc[acc.length - 1] + ' ' + f).length > 240) acc.push(f); else acc[acc.length - 1] += ' ' + f; return acc;
    }, []);
    if (!explicacao.length || !chec) return null;
    return { titulo: str(b.titulo) || 'Bloco', pre_pergunta: pre, explicacao, exemplo: str(b.exemplo), quadro: normalizarQuadro(b.quadro), checagem: chec, fonte: str(b.fonte) };
  }).filter(Boolean);
  const r = p.resumo || {};
  const mapa = r.mapa && typeof r.mapa === 'object' ? {
    centro: str(r.mapa.centro),
    ramos: lista(r.mapa.ramos).map(x => typeof x === 'object' && x ? { rotulo: str(x.rotulo || x.titulo), itens: strs(x.itens).slice(0, 4) } : { rotulo: str(x), itens: [] }).filter(x => x.rotulo).slice(0, 6),
  } : null;
  const vistos = new Set();
  const flashcards = lista(p.flashcards).map(f => f && ({ frente: str(f.frente || f.pergunta), verso: str(f.verso || f.resposta), fonte: str(f.fonte) }))
    .filter(f => f && f.frente && f.verso && !vistos.has(f.frente.toLowerCase()) && vistos.add(f.frente.toLowerCase()));
  const questoes = lista(p.questoes).map(q => normalizarQuestao(q)).filter(Boolean);
  const e = p.explica || {};
  return {
    ideia_central: str(p.ideia_central),
    blocos,
    explica: { pergunta: str(e.pergunta) || 'Explica pra mim, com as suas palavras, a ideia principal da aula.', palavras_chave: strs(e.palavras_chave).slice(0, 10) },
    servico: str(p.servico),
    resumo: {
      topicos: lista(r.topicos).map(t => typeof t === 'object' && t ? { titulo: str(t.titulo), texto: str(t.texto), fonte: str(t.fonte) } : { titulo: '', texto: str(t), fonte: '' }).filter(t => t.titulo || t.texto).slice(0, 10),
      glossario: lista(r.glossario).map(g => g && ({ termo: str(g.termo), definicao: str(g.definicao) })).filter(g => g && g.termo).slice(0, 16),
      mapa: mapa && mapa.ramos.length ? mapa : null,
    },
    flashcards,
    questoes,
  };
}

export function validarPacote(p) {
  const faltas = [];
  if (!p.blocos.length) faltas.push('blocos da aula');
  if (!p.flashcards.length) faltas.push('flashcards');
  if (!p.questoes.length) faltas.push('questões');
  if (!p.resumo.topicos.length) faltas.push('resumo');
  return faltas;
}

// ---------------------------------------------------------------------------
// Correção local (sem IA): por palavras-chave, tolerante a acento e plural
// ---------------------------------------------------------------------------
export function semAcento(s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
function raiz(p) { return semAcento(p).replace(/[^a-z0-9]/g, '').replace(/(oes|aes|ais|eis|res|es|s)$/, '').slice(0, 7); }
export function cobreTermo(texto, termo) {
  const t = semAcento(texto).split(/[^a-z0-9]+/).filter(Boolean).map(raiz);
  const partes = semAcento(termo).split(/[^a-z0-9]+/).filter(p => p.length > 2).map(raiz);
  if (!partes.length) return false;
  const achou = partes.filter(p => t.some(w => w.startsWith(p) || (p.length >= 5 && p.startsWith(w) && w.length >= 4))).length;
  return achou / partes.length >= 0.6;
}
export function corrigirLocal(resposta, chaves, esperada) {
  const termos = lista(chaves).length ? chaves : semAcento(esperada).split(/\s+/).filter(w => w.length > 5).slice(0, 5);
  const acertou = termos.filter(k => cobreTermo(resposta, k));
  const faltou = termos.filter(k => !acertou.includes(k));
  const frac = termos.length ? acertou.length / termos.length : 0;
  return { frac, acertou, faltou };
}

// ---------------------------------------------------------------------------
// Busca local nos trechos (pra "pergunte ao professor" com várias aulas)
// ---------------------------------------------------------------------------
export function trechos(texto, tam = 1400) {
  const partes = String(texto || '').split(/\n(?=\[(?:p\. ?\d+|\d+:\d{2}(?::\d{2})?)\])/);
  const out = [];
  for (const p of partes) {
    if (p.length <= tam) { if (p.trim()) out.push(p); continue; }
    for (let i = 0; i < p.length; i += tam - 200) out.push(p.slice(i, i + tam));
  }
  return out;
}
export function buscar(pergunta, docs, limite = 60000) {
  const termos = [...new Set(semAcento(pergunta).split(/[^a-z0-9]+/).filter(w => w.length > 3).map(raiz))];
  const todos = [];
  for (const d of docs) for (const t of trechos(d.texto)) {
    const palavras = semAcento(t).split(/[^a-z0-9]+/).map(raiz);
    let nota = 0;
    for (const k of termos) { const n = palavras.filter(w => w === k || w.startsWith(k)).length; if (n) nota += 1 + Math.log(n); }
    todos.push({ aula: d.aula, texto: t, nota });
  }
  todos.sort((a, b) => b.nota - a.nota);
  const out = []; let total = 0;
  for (const t of todos) { if (total + t.texto.length > limite) break; out.push(t); total += t.texto.length; }
  return out;
}

// ---------------------------------------------------------------------------
// Chamadas aos provedores
// ---------------------------------------------------------------------------
function paraBase64(buf) {
  const bytes = new Uint8Array(buf); let s = '';
  for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return btoa(s);
}

async function lerErro(r) {
  let msg = r.status + ' ' + r.statusText;
  try { const j = await r.json(); msg = (j.error && (j.error.message || j.error.type)) || j.message || msg; } catch {}
  if (r.status === 401 || r.status === 403 || /api.?key/i.test(msg)) msg = 'Chave recusada (' + msg + '). Confere a chave em Ajustes.';
  if (r.status === 429) msg = 'Limite de uso da IA por agora (' + msg + '). Espera 1 minuto e tenta de novo.';
  if (r.status === 404) msg = 'Modelo não encontrado (' + msg + '). Troca o modelo em Ajustes.';
  const e = new Error(msg); e.status = r.status; return e;
}

async function comRetentativa(fn, tentativas = 3) {
  let ult;
  for (let i = 0; i < tentativas; i++) {
    try { return await fn(); } catch (e) {
      ult = e;
      if (!(e.status === 429 || e.status >= 500 || e.name === 'TypeError')) throw e;
      await new Promise(r => setTimeout(r, 1500 * Math.pow(2, i)));
    }
  }
  throw ult;
}

// partes: [{texto}] ou [{arquivo: {mime, base64}}]
async function gemini(cfg, sistema, partes, { json = true, maxTokens = 32000 } = {}) {
  const modelo = cfg.modelo || PROVEDORES.gemini.modelo;
  const body = {
    systemInstruction: { parts: [{ text: sistema }] },
    contents: [{ role: 'user', parts: partes.map(p => p.arquivo
      ? (p.arquivo.uri ? { fileData: { mimeType: p.arquivo.mime, fileUri: p.arquivo.uri } } : { inlineData: { mimeType: p.arquivo.mime, data: p.arquivo.base64 } })
      : { text: p.texto }) }],
    generationConfig: { maxOutputTokens: maxTokens, temperature: 0.4, ...(json ? { responseMimeType: 'application/json' } : {}) },
  };
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(modelo)}:generateContent`;
  const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-goog-api-key': cfg.chave }, body: JSON.stringify(body) });
  if (!r.ok) {
    const e = await lerErro(r);
    // alguns modelos não aceitam responseMimeType: tenta sem
    if (json && r.status === 400 && /mime|response/i.test(e.message)) return gemini(cfg, sistema, partes, { json: false, maxTokens });
    throw e;
  }
  const j = await r.json();
  const c = j.candidates && j.candidates[0];
  if (!c) throw new Error('O Gemini não respondeu' + (j.promptFeedback && j.promptFeedback.blockReason ? ' (bloqueado: ' + j.promptFeedback.blockReason + ')' : '') + '.');
  const texto = ((c.content && c.content.parts) || []).filter(p => !p.thought).map(p => p.text || '').join('');
  if (!texto && c.finishReason) throw new Error('O Gemini parou sem texto (' + c.finishReason + ').');
  return texto;
}

async function geminiUpload(cfg, arquivo) {
  // Arquivos grandes (> ~70 MB): upload pela Files API.
  const ini = await fetch('https://generativelanguage.googleapis.com/upload/v1beta/files', {
    method: 'POST',
    headers: { 'x-goog-api-key': cfg.chave, 'X-Goog-Upload-Protocol': 'resumable', 'X-Goog-Upload-Command': 'start',
      'X-Goog-Upload-Header-Content-Length': String(arquivo.size), 'X-Goog-Upload-Header-Content-Type': arquivo.type, 'Content-Type': 'application/json' },
    body: JSON.stringify({ file: { display_name: arquivo.name } }),
  });
  if (!ini.ok) throw await lerErro(ini);
  const url = ini.headers.get('x-goog-upload-url');
  if (!url) throw new Error('Arquivo grande demais pra mandar direto do navegador. Converte pra MP3 mono 32 kbps (fica uns 20 MB por hora) e tenta de novo.');
  const up = await fetch(url, { method: 'POST', headers: { 'X-Goog-Upload-Offset': '0', 'X-Goog-Upload-Command': 'upload, finalize' }, body: arquivo });
  if (!up.ok) throw await lerErro(up);
  let f = (await up.json()).file;
  for (let i = 0; i < 60 && f && f.state === 'PROCESSING'; i++) {
    await new Promise(r => setTimeout(r, 3000));
    const g = await fetch('https://generativelanguage.googleapis.com/v1beta/' + f.name, { headers: { 'x-goog-api-key': cfg.chave } });
    if (g.ok) f = await g.json();
  }
  if (!f || !f.uri) throw new Error('O upload do arquivo não terminou.');
  return { mime: arquivo.type, uri: f.uri };
}

async function claude(cfg, sistema, partes, { maxTokens = 32000 } = {}) {
  const content = partes.map(p => p.arquivo
    ? { type: 'document', source: { type: 'base64', media_type: p.arquivo.mime, data: p.arquivo.base64 } }
    : { type: 'text', text: p.texto });
  const r = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-api-key': cfg.chave, 'anthropic-version': '2023-06-01', 'anthropic-dangerous-direct-browser-access': 'true' },
    body: JSON.stringify({ model: cfg.modelo || PROVEDORES.claude.modelo, max_tokens: maxTokens, system: sistema, messages: [{ role: 'user', content }] }),
  });
  if (!r.ok) throw await lerErro(r);
  const j = await r.json();
  return (j.content || []).filter(b => b.type === 'text').map(b => b.text).join('');
}

async function openai(cfg, sistema, partes, { json = true, maxTokens = 32000 } = {}) {
  const content = partes.map(p => p.arquivo
    ? { type: 'file', file: { filename: 'material.pdf', file_data: `data:${p.arquivo.mime};base64,${p.arquivo.base64}` } }
    : { type: 'text', text: p.texto });
  const r = await fetch('https://api.openai.com/v1/chat/completions', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + cfg.chave },
    body: JSON.stringify({ model: cfg.modelo || PROVEDORES.openai.modelo, max_completion_tokens: maxTokens,
      ...(json ? { response_format: { type: 'json_object' } } : {}),
      messages: [{ role: 'system', content: sistema }, { role: 'user', content }] }),
  });
  if (!r.ok) throw await lerErro(r);
  const j = await r.json();
  return (j.choices && j.choices[0] && j.choices[0].message && j.choices[0].message.content) || '';
}

async function openaiTranscrever(cfg, arquivo) {
  if (arquivo.size > 25 * 1024 * 1024) throw new Error('A OpenAI aceita áudio de até 25 MB. Converte pra MP3 mono 32 kbps ou usa o Gemini (aceita bem mais).');
  const fd = new FormData();
  fd.append('file', arquivo, arquivo.name);
  fd.append('model', 'gpt-4o-mini-transcribe');
  fd.append('language', 'pt');
  const r = await fetch('https://api.openai.com/v1/audio/transcriptions', { method: 'POST', headers: { Authorization: 'Bearer ' + cfg.chave }, body: fd });
  if (!r.ok) throw await lerErro(r);
  return (await r.json()).text || '';
}

// ---------------------------------------------------------------------------
// O serviço que as telas usam
// ---------------------------------------------------------------------------
export class ProfessorService {
  constructor(cfg) { this.cfg = cfg || {}; }
  get provedor() { return this.cfg.provedor || 'manual'; }
  get pronto() { return this.provedor === 'mock' || (this.provedor !== 'manual' && !!this.cfg.chave); }
  get info() { return PROVEDORES[this.provedor] || PROVEDORES.manual; }

  async _texto(sistema, partes, op) {
    const p = this.provedor;
    if (p === 'gemini') return comRetentativa(() => gemini(this.cfg, sistema, partes, op));
    if (p === 'claude') return comRetentativa(() => claude(this.cfg, sistema, partes, op));
    if (p === 'openai') return comRetentativa(() => openai(this.cfg, sistema, partes, op));
    throw new Error('Configura a IA em Ajustes primeiro.');
  }
  async _json(material, tarefa, op = {}) {
    const partes = [];
    if (material && material.arquivo) partes.push({ arquivo: material.arquivo });
    if (material && material.texto) partes.push({ texto: 'MATERIAL DA AULA:\n' + material.texto.slice(0, LIMITE_MATERIAL) });
    partes.push({ texto: tarefa });
    const t = await this._texto(SISTEMA, partes, { json: true, ...op });
    return extrairJSON(t);
  }

  /** Teste rápido da chave. */
  async testar() {
    if (this.provedor === 'mock') return 'ok';
    const j = await this._json(null, 'Responda {"ok":true}', { maxTokens: 200 });
    if (!j || j.ok !== true) throw new Error('Resposta estranha da IA.');
    return 'ok';
  }

  /** Arquivo (áudio, vídeo, PDF escaneado, imagem) → texto com marcas [mm:ss] ou [p. N]. */
  async transcrever(arquivo) {
    if (this.provedor === 'mock') { await espera(600); return '[00:00] (transcrição de teste) ' + arquivo.name; }
    if (this.provedor === 'openai' && /^audio|^video/.test(arquivo.type)) return openaiTranscrever(this.cfg, arquivo);
    if (this.provedor === 'claude' && /^audio|^video/.test(arquivo.type)) throw new Error('O Claude não ouve áudio. Coloca a chave do Gemini (grátis) em Ajustes, ou cola a transcrição da aula como texto.');
    let parte;
    if (this.provedor === 'gemini' && arquivo.size > 70 * 1024 * 1024) parte = await geminiUpload(this.cfg, arquivo);
    else parte = { mime: arquivo.type || 'application/octet-stream', base64: paraBase64(await arquivo.arrayBuffer()) };
    return this._texto('Você transcreve material de aula com fidelidade.', [{ arquivo: parte }, { texto: PROMPT_TRANSCRICAO }], { json: false, maxTokens: 65000 });
  }

  /** Material → pacote completo (aula refeita, resumo, cartões, questões). */
  async gerarPacote({ titulo, disciplina, texto, arquivo }, aviso = () => {}) {
    if (this.provedor === 'mock') { aviso('Montando a aula'); await espera(800); aviso('Criando cartões e questões'); await espera(500); const { DEMO_PACOTE } = await import('./demo.js'); return normalizarPacote(JSON.parse(JSON.stringify(DEMO_PACOTE))); }
    const material = { texto, arquivo };
    aviso('Montando a aula refeita e o material de estudo');
    const [a, b] = await Promise.all([
      this._json(material, promptAula(titulo, disciplina)),
      this._json(material, promptEstudo(titulo, disciplina)),
    ]);
    aviso('Conferindo tudo');
    const p = normalizarPacote({ ...a, ...b });
    const faltas = validarPacote(p);
    if (faltas.length) throw new Error('A IA não devolveu: ' + faltas.join(', ') + '. Tenta de novo.');
    return p;
  }

  async corrigirCurta(q, resposta) {
    if (!this.pronto || this.provedor === 'mock') return null;
    const j = await this._json(null, promptCorrigir(q, resposta), { maxTokens: 600 });
    const nota = Number(j.nota);
    return { nota: nota >= 1 ? 1 : nota >= 0.5 ? 0.5 : 0, comentario: str(j.comentario) };
  }

  async avaliarExplicacao(aula, texto, material) {
    if (!this.pronto || this.provedor === 'mock') return null;
    const j = await this._json({ texto: material }, promptExplicacao(aula, texto), { maxTokens: 1200 });
    return { nota: Math.max(0, Math.min(10, Number(j.nota) || 0)), acertou: strs(j.acertou), faltou: strs(j.faltou), comentario: str(j.comentario) };
  }

  async perguntar(pergunta, material, historico) {
    if (this.provedor === 'mock') { await espera(500); return { resposta: 'Resposta de teste sobre: ' + pergunta, fontes: ['Aula de exemplo, p. 1'], no_material: false }; }
    const j = await this._json({ texto: material }, promptPergunta(pergunta, historico), { maxTokens: 2000 });
    return { resposta: str(j.resposta), fontes: strs(j.fontes), no_material: !!j.no_material };
  }

  async outroJeito(bloco, material) {
    if (this.provedor === 'mock') { await espera(500); return ['(teste) Pensa num atendente de WhatsApp que aprende com as conversas antigas.']; }
    const j = await this._json({ texto: material }, promptOutroJeito(bloco), { maxTokens: 1200 });
    return strs(j.explicacao);
  }

  async maisQuestoes(aula, material) {
    if (this.provedor === 'mock') { await espera(500); return []; }
    const j = await this._json({ texto: material }, promptMaisQuestoes(aula.titulo, aula.pacote.questoes), { maxTokens: 8000 });
    return lista(j.questoes).map(q => normalizarQuestao(q)).filter(Boolean);
  }
}

function espera(ms) { return new Promise(r => setTimeout(r, ms)); }
export { paraBase64 };
