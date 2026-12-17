// Testes do Professor Pixel (lógica pura). Rodar: node --test professor-testes/
import test from 'node:test';
import assert from 'node:assert/strict';
import { revisar, cartaoNovo, intervalo, retencao, previa } from '../docs/professor/srs.js';
import { extrairJSON, normalizarPacote, normalizarQuestao, validarPacote, corrigirLocal, buscar, normalizarQuadro } from '../docs/professor/ia.js';
import { DEMO_PACOTE } from '../docs/professor/demo.js';
import * as D from '../docs/professor/dados.js';
import { desenharQuadro } from '../docs/professor/quadro.js';

test('FSRS: retenção em t=S é 90% e intervalo(S)=S', () => {
  assert.ok(Math.abs(retencao(10, 10) - 0.9) < 1e-9);
  assert.equal(intervalo(10), 10);
});

test('FSRS: notas melhores dão intervalos maiores; errar volta amanhã', () => {
  const c = cartaoNovo(100);
  const p = previa(c, 100);
  assert.equal(p[0], 1);
  assert.ok(p[1] <= p[2] && p[2] <= p[3], JSON.stringify(p));
  let x = revisar(c, 3, 100);
  const i1 = x.proxima - 100;
  x = revisar(x, 3, x.proxima);
  const i2 = x.proxima - x.ultima;
  assert.ok(i2 > i1, `intervalo cresce: ${i1} -> ${i2}`);
  const lapso = revisar(x, 1, x.proxima);
  assert.equal(lapso.proxima - lapso.ultima, 1);
  assert.ok(lapso.s < x.s);
  assert.equal(lapso.lapsos, 1);
});

test('JSON: tira crases, texto em volta e vírgula sobrando', () => {
  assert.deepEqual(extrairJSON('```json\n{"a":1}\n```'), { a: 1 });
  assert.deepEqual(extrairJSON('Claro! Aqui está: {"a":[1,2,],} fim'), { a: [1, 2] });
  assert.throws(() => extrairJSON('nada'));
});

test('questões: aceita letra, texto e booleano em string', () => {
  assert.equal(normalizarQuestao({ tipo: 'multipla_escolha', enunciado: 'x', alternativas: ['A) um', 'B) dois'], correta: 'B' }).correta, 1);
  assert.equal(normalizarQuestao({ tipo: 'multipla', enunciado: 'x', alternativas: ['um', 'dois'], correta: 'dois' }).correta, 1);
  assert.equal(normalizarQuestao({ tipo: 'verdadeiro_falso', enunciado: 'x', correta: 'Verdadeiro' }).correta, true);
  assert.equal(normalizarQuestao({ tipo: 'multipla', enunciado: 'x', alternativas: ['um', 'dois'], correta: 7 }), null);
});

test('pacote de exemplo passa na validação e todos os quadros desenham', () => {
  const p = normalizarPacote(JSON.parse(JSON.stringify(DEMO_PACOTE)));
  assert.deepEqual(validarPacote(p), []);
  assert.equal(p.blocos.length, 4);
  for (const b of p.blocos) { assert.ok(b.quadro, b.titulo); const r = desenharQuadro(b.quadro); assert.ok(r.passos > 0 && r.svg.startsWith('<svg')); }
  assert.equal(normalizarQuadro({ tipo: 'linha do tempo', marcos: ['2012'] }).tipo, 'linha_tempo');
});

test('correção local por palavra-chave tolera acento e plural', () => {
  const r = corrigirLocal('É uma rede neural com várias camadas treinada com muitos dados', ['rede neural', 'camadas', 'dados'], '');
  assert.equal(r.frac, 1);
  assert.equal(corrigirLocal('não sei', ['rede neural'], '').frac, 0);
});

test('busca devolve o trecho certo', () => {
  const docs = [{ aula: 'A', texto: '[p. 1]\nviés em dados de treino\n[p. 2]\nLGPD e consentimento' }];
  assert.match(buscar('o que diz a LGPD sobre consentimento?', docs, 100)[0].texto, /LGPD/);
});

test('prova surpresa intercala aulas e inclui resposta curta', () => {
  const E = D.estadoVazio();
  for (const n of ['Um', 'Dois', 'Três']) {
    const d = D.acharDisciplina(E, 'Disc ' + n);
    const a = D.novaAula(E, { disciplinaId: d.id, titulo: n, pacote: normalizarPacote(JSON.parse(JSON.stringify(DEMO_PACOTE))) });
    a.progresso.bloco = 1;
  }
  let seed = 1; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const p = D.montarProva(E, 500, 5, rnd);
  assert.equal(p.length, 5);
  assert.ok(new Set(p.map(x => x.aulaId)).size >= 3, 'mistura as 3 aulas');
  assert.ok(p.some(x => x.q.tipo === 'curta'));
  for (let i = 1; i < p.length; i++) assert.notEqual(p[i].aulaId, p[i - 1].aulaId, 'sem duas seguidas da mesma aula');
});

test('erro com certeza vira prioridade e vira cartão', () => {
  const E = D.estadoVazio();
  const d = D.acharDisciplina(E, 'X');
  const a = D.novaAula(E, { disciplinaId: d.id, titulo: 'A', pacote: normalizarPacote(JSON.parse(JSON.stringify(DEMO_PACOTE))) });
  a.progresso.bloco = 1;
  const banco = D.bancoQuestoes(E);
  D.registrarResposta(E, { qid: banco[0].qid, aulaId: a.id, acertou: 0, confianca: 3, modo: 't' }, 10);
  assert.equal(E.qstats[banco[0].qid].erroConfiante, true);
  assert.ok(D.questaoParaCartao(E, banco[0], 10));
  assert.ok(!D.questaoParaCartao(E, banco[0], 10), 'não duplica');
  let conta = 0;
  for (let s = 0; s < 200; s++) { if (D.montarProva(E, 11, 3).some(x => x.qid === banco[0].qid)) conta++; }
  assert.ok(conta > 60, 'questão errada com certeza aparece bastante: ' + conta);
});

test('cartões de hoje respeitam o limite de novos e a sequência conta dias', () => {
  const E = D.estadoVazio();
  const d = D.acharDisciplina(E, 'X');
  const a = D.novaAula(E, { disciplinaId: d.id, titulo: 'A', pacote: normalizarPacote(JSON.parse(JSON.stringify(DEMO_PACOTE))) });
  assert.equal(D.cartoesParaDeck(E, a, 50), 12);
  assert.equal(D.cartoesDeHoje(E, 50, 5).length, 5);
  D.marcarDia(E, 49, 'cartoes'); D.marcarDia(E, 50, 'cartoes');
  assert.equal(D.sequencia(E, 50), 2);
  assert.equal(D.sequencia(E, 51), 2, 'hoje ainda não estudou: não quebra');
});

test('provedores: monta a chamada certa e lê a resposta (Gemini, Claude, OpenAI)', async () => {
  const { ProfessorService } = await import('../docs/professor/ia.js');
  const aula = { ideia_central: 'x', blocos: DEMO_PACOTE.blocos, explica: DEMO_PACOTE.explica, servico: 's' };
  const estudo = { resumo: DEMO_PACOTE.resumo, flashcards: DEMO_PACOTE.flashcards, questoes: DEMO_PACOTE.questoes };
  const chamadas = [];
  globalThis.fetch = async (url, op) => {
    const body = JSON.parse(op.body); chamadas.push({ url, op, body });
    const txt = JSON.stringify(op.body).includes('refazer a aula') ? JSON.stringify(aula) : JSON.stringify(estudo);
    const json = url.includes('googleapis') ? { candidates: [{ content: { parts: [{ text: txt }] } }] }
      : url.includes('anthropic') ? { content: [{ type: 'text', text: txt }] }
      : { choices: [{ message: { content: txt } }] };
    return { ok: true, json: async () => json };
  };
  for (const provedor of ['gemini', 'claude', 'openai']) {
    chamadas.length = 0;
    const s = new ProfessorService({ provedor, chave: 'k' });
    const p = await s.gerarPacote({ titulo: 'T', disciplina: 'D', texto: '[p. 1] abc' });
    assert.equal(p.blocos.length, 4, provedor);
    assert.equal(chamadas.length, 2);
    if (provedor === 'gemini') { assert.equal(chamadas[0].op.headers['x-goog-api-key'], 'k'); assert.match(chamadas[0].url, /gemini-flash-latest:generateContent/); }
    if (provedor === 'claude') assert.equal(chamadas[0].op.headers['anthropic-dangerous-direct-browser-access'], 'true');
    if (provedor === 'openai') assert.equal(chamadas[0].body.response_format.type, 'json_object');
  }
});
