/*
    Compilar o código usando:
        - Windows e Linux: g++ -I . mochila-exaustiva.cpp -o mochila
    Executar:
        - Linux: ./mochila <num-itens> <cap-mochila>
        - Windows: mochila.exe <num-itens> <cap-mochila>
*/
#include <iostream>
#include "boost/dynamic_bitset.hpp"
#include <tuple>
#include <vector>
#include <cstdlib>
#include <ctime>

#define MAX_PESO 10 // peso máximo de um item na mochila
#define MAX_VALOR 100 // valor máximo de um item na mochila

using namespace std;
using namespace boost;

// definições de tipos
typedef dynamic_bitset<> solucao;
typedef tuple<int, int> item; 

typedef struct _mochila {
    int capacidade;
    solucao sol;
} Mochila;

// gera itens aleatórios baseando-se no número de itens passados por parâmetro
vector<item> gerarItens(int numItens) {
    vector<item> itens;

    // valores "aleatórios" -> 1 <= peso <= MAX_PESO e 1 <= valor <= MAX_VALOR
    for (int i = 0; i < numItens; i++) 
        itens.push_back({rand() % MAX_PESO + 1, rand() % MAX_VALOR + 1});
    
    return itens;
}

/*
	A função abaixo deverá calcular e obter a melhor solução analisando de forma
	exaustiva todo o espaço de soluções.
*/
void buscarMelhorSol(vector<item> itens, Mochila *mochFinal) {
    int nItens = itens.size();
    int valorMelhor = 0;
    for (int sol = 0; sol < (1 << nItens); sol++) {
		dynamic_bitset<> bset(nItens, sol);

        int pesoTotalMochila = 0;
        int valorTotalMochila = 0;

        for (int i = 0; i <nItens; i++){
            if (bset[i]){
                pesoTotalMochila += get<0>(itens[i]);

                valorTotalMochila += get<1>(itens[i]);
            }
            
            if (pesoTotalMochila <=mochFinal->capacidade && valorTotalMochila > valorMelhor){
                valorMelhor = valorTotalMochila;
                mochFinal ->sol = bset;
            }
        }

		//cout << sol << " " << bset << "\n";
	} 
}


int main(int argc, char* argv[]) {
    Mochila mochila;

    if (argc < 3) {
        cerr << "opss!\nparâmetros incorretos\nuso: <nome_exec> <num_itens> <cap_mochila>\n";
        return 1;
    }

    
	const int nItens = stoi(argv[1]);
    solucao iniSol(nItens);

    vector<item> itens = gerarItens(nItens);
   
    
    mochila.sol = iniSol;
    mochila.capacidade = stoi(argv[2]);
    
//    cout << "num. itens: " << nItens << "\n";
//    cout << "cap. moch.: " << mochila.capacidade << "\n";
//    cout << "sol. ini.: " << mochila.sol << "\n";

	// mostrando os itens gerados
    for (auto it = itens.begin(); it != itens.end(); ++it){
     	//for (int i = 0; i < itens.size(); i++){
		//cout << get<0>(itens[i]) << " " << get<1>(itens[i]) << "\n";
//		cout << get<0>(*it) << " " << get<1>(*it) << "\n";
	}

    // busca pela melhor solução
    buscarMelhorSol(itens, &mochila);
    
    cout << "Melhor Solução : " << mochila.sol << "\n";

}
