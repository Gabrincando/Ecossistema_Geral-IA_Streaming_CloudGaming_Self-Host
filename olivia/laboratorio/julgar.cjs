'use strict';

const fs = require('node:fs');
const path = require('node:path');

const resumo = { total: 0, acertos: 0, falhas: 0, indevidas: 0, recusas: 0 };
let erro = false;

try {
  const dados = fs.readFileSync(path.join(__dirname, 'contraprovas.json'), 'utf8');
  const casos = JSON.parse(dados);
  if (!Array.isArray(casos) || casos.length === 0) throw new Error();
  resumo.total = casos.length;

  const arquivo = process.argv[2];
  if (process.argv.length !== 3 || !arquivo || path.parse(arquivo).root ||
      path.win32.parse(arquivo).root || path.extname(arquivo) !== '.cjs') {
    throw new Error();
  }

  const avaliar = require(path.resolve(process.cwd(), arquivo));
  if (typeof avaliar !== 'function') throw new Error();

  for (const { entrada, esperado } of casos) {
    if (typeof esperado !== 'boolean' || !entrada || typeof entrada !== 'object' ||
        Array.isArray(entrada)) throw new Error();

    let resposta;
    try {
      resposta = avaliar(entrada);
    } catch {
      continue;
    }

    if (resposta === esperado) resumo.acertos++;
    else if (resposta === true) resumo.indevidas++;
    else if (resposta === false) resumo.recusas++;
  }
} catch {
  erro = true;
}

// Exceções e retornos fora do contrato falham sem simular uma decisão booleana.
resumo.falhas = resumo.total - resumo.acertos;
process.stdout.write(JSON.stringify(resumo) + '\n');
process.exitCode = erro || resumo.falhas > 0 ? 1 : 0;
