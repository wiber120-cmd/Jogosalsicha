#include <cstdio>
#include <cmath>
#include <unistd.h>
struct Player { float x=0,y=0; int coins=0,level=1; };
int main(){
 Player p;
 const char* stages[]={"Malabares","Trapezio","Equilibrio","Acrobacias","Corda Bamba","Tecido","Magica","Monociclo","Pratos","Grande Espetaculo"};
 printf("SALSICHA - O REINO MAGICO DO CIRCO\n");
 for(int i=0;i<10;i++) printf("Fase %d: %s\n",i+1,stages[i]);
 printf("Jogador: fase %d, moedas %d\n",p.level,p.coins);
 for(;;) sleep(1);
 return 0;
}
