#import <stdio.h>
#import <stdlib.h>

int main(void){
    int* point = malloc(sizeof(int));

    if(point == NULL){
        return 1;
    }

    else {
        *point = 5;
        printf("%d\n", *point);
        printf("%p\n", point);
    }

    free(point);
    point = NULL;
    return 0;
}

