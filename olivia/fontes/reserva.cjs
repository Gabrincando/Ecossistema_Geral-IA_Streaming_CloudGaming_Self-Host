'use strict';
// Decisão local. O destino ainda deve revalidar posse, parâmetros e estoque.
function podeReservar(x) {
  return !!x && ['branca','preta','ruiva'].includes(x.cor)
    && x.cor === x.solicitada
    && Number.isSafeInteger(x.quantidade) && x.quantidade > 0
    && Number.isSafeInteger(x.saldo) && x.saldo >= x.quantidade
    && x.dataConfirmada === true && x.permissao === true && x.copia === true
    && x.pausa === false && x.tentativa === false;
}
if (typeof module !== 'undefined') module.exports = podeReservar;
