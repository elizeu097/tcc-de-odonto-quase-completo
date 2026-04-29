// Criando instâncias das classes filhas
FormaPagamento pgto1 = new  CartaoCredito(valor: 350.00);
FormaPagamento pgto2 = new Pix(valor: 80.00):

        // Chamada o método polimórfico
        pgto1.processarPagamento();
        pgto2.processarPagamento();
    }
            }