int main(){
    //declaraciones de varios tipos de variables
    //@
    int a, b;
    //¨
    /*comentario 
    de bloque*/
    int *aptr, vec[10],categ=2;
    int *aVecPtr[3];
    float vecFloat[3]={2.3,5.0,3.1},sueldo;
    printf("Teclea dos numeros enteros:");
    scanf("%d%d",&a,&b);
    c=a%2;
    if(c==0){
        printf("%d es par\n",c);
    }
    else{
        --c;
    }
    
    
    switch(categ){
        case 1: nsueldo=sueldo*1.15;
                break;
        case '2':break;
        default: nsueldo=sueldo*1.10;
    }
    for(i=5;i>=0;i--)
        printf("%d=%f\n",i,c);
    for(i=0;i<=n;i++){
        pot=1;
        for(j=0;j<i;j++){
            pot=pot*2;
        }
        suma=suma+1/pot;
    }
    suma=0;
    i=0;
    while(i<=4&&suma){
        suma+=2;
        i++;
    }
    i=1;
    do{
        printf("Teclea la calificacion %d:",i);
        scanf("%f",&calif);
        i-=1;
    }while(i>0||calif);
    return 0;
    }
    
    float suma(float a, float b){
    return a+b;
    }