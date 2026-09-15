
#**********attributi e metodi speciali************

def main():
    print("Questo il programma principale.")

if __name__ == '__main__':
    main()
    

'''
In questo esempio, la funzione main() viene definita come punto di ingresso principale 
del programma. Se lo script viene eseguito direttamente, la condizione if __name__ == '__main__': 
risulta essere vera e quindi viene chiamata la funzione main(), stampando "Questo è il programma principale.".

Esempio 2: Importazione dello script come modulo
'''

def funzione_secondaria():
    print("Questa è una funzione secondaria.")

if __name__ == '__main__':
    print("Questo è il programma principale.")
else:
    print("Lo script è stato importato come modulo.")

'''
Se lo script viene invece importato come modulo in un altro script, la condizione è falsa
quindi viene stampato "Lo script è stato importato come modulo.".

Questa è la base dell'utilizzo di if __name__ == '__main__':. 
Può essere utilizzato per eseguire del codice specifico solo quando lo script viene eseguito direttamente,
mentre il codice all'interno del blocco else verrà eseguito solo quando lo script viene importato 
come modulo in un altro script.
'''







'''
def somma(a,b): 
	return a+b 
 
if __name__ == '__main__': 
	print(1,2) 

 
 Questa aggiunta permette di eseguire la funzione somma solo quando lo script viene eseguito direttamente.
 
 (modifica per testare git)
 '''