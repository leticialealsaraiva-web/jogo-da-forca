

import random
import time











palavras = {
        "ABACAXI": "Fruta tropical com casca espinhosa e coroa de folhas.",
        "ELEFANTE": "Animal terrestre de grande porte e com tromba.",
        "GUITARRA": "Instrumento musical de cordas.",
        "COMPUTADOR": "Máquina utilizada para processar informações.",
        "BORBOLETA": "Inseto conhecido por suas asas coloridas.",
        "ASTRONAUTA": "Profissional que viaja pelo espaço.",
        "CHOCOLATE": "Doce feito a partir do cacau.",
        "DINOSSAURO": "Animal pré-histórico que já habitou a Terra.",
        "BIBLIOTECA": "Lugar onde encontramos muitos livros.",
        "ARCOIRIS": "Fenômeno colorido que aparece no céu após a chuva.",
        "GELADEIRA": "Eletrodoméstico usado para conservar alimentos.",
        "CANGURU": "Animal australiano que se locomove aos saltos.",
        "TELESCOPIO": "Instrumento utilizado para observar estrelas e planetas.",
        "PIRAMIDE": "Construção antiga muito associada ao Egito.",
        "ABACATE": "Fruta verde muito utilizada para fazer vitaminas.",
        "PIPOCA": "Alimento feito com milho que estoura quando aquecido.",
        "VULCAO": "Estrutura geológica que pode expelir lava.",
        "GIRAFA": "Animal conhecido por seu pescoço comprido.",
        "RELAMPAGO": "Clarão produzido durante uma tempestade.",
        "LABIRINTO": "Caminho cheio de passagens e obstáculos.",
        "ESMERALDA": "Pedra preciosa geralmente de cor verde.",
        "PANTUFA": "Calçado confortável utilizado dentro de casa.",
        "HELICOPTERO": "Aeronave que possui hélices no topo.",
        "FUTEBOL": "Esporte disputado por duas equipes de onze jogadores.",
        "CALCULADORA": "Objeto utilizado para realizar operações matemáticas.",
        "ESTRELA": "Astro que possui luz própria.",
        "DINHEIRO": "Meio utilizado para realizar pagamentos.",
        "CACHOEIRA": "Queda natural de água em um rio.",
        "BORRACHA": "Material utilizado para apagar o que foi escrito a lápis.",
        "UNIVERSO": "Conjunto de tudo o que existe."
}










#FUNÇÕES====================================================================

def boneco( c, p):

      
    if c == 0:

        print("   \\X/")
        print("    | ")
        print("   / \\")
        print("Acabaram suas chances, a palavra era:", p)
        #animacao_boneco()
    
    elif c == 1 : 
        print("   \\O/")
        print("    | ")
        print("   / \\")
    
    elif c == 2:
        print("   \\O/")
        print("    | ")
        print("   / ")

    elif c == 3:
        print("   \\O/")
        print("    | ")          

    elif c == 4:
        print("   \\O/")
        
    elif c == 5:
        print("   \\O")
        
    elif c == 6:
        print("    O ")

    elif c == 7:
        print("Mantenha seu boneco vivo!")



def animacao_boneco(n):
    for i in range(n):
      
        print("  \\O/")
        print("   | ")
        print("  / \\ Parabéns você acertou a palavra(:")

        time.sleep(0.25)

        print(chr(27) + "[2J")

        print("   O")
        print("  /|\\ ")
        print("  / \\ Parabéns você acertou a palavra(:")

        time.sleep(0.25)

        print(chr(27) + "[2J")


#===========================================================================================

#BANCO_DE_PALAVRAS

banco = list(palavras.items())

#=======================================


resposta = "s"
while resposta == "s" or resposta == "S":

   
    

    item_escolhido = random.choice(banco)

    palavra, dica = item_escolhido

    banco.remove(item_escolhido)

    print("Palavra:", palavra)

    palavra = palavra.lower()

#TABULEIRO============================================

    tamanho = len( palavra )
    tabuleiro = "_" * tamanho
    tabuleiro = list( tabuleiro )
    print( tabuleiro )

#=====================================================
    chances = 7

    testadas = ""

#ENTRADA DA LETRA========================================

    while ( chances > 0 ) and ( "_" in tabuleiro ):

        escolha = input("Escolha uma letra: ")
        escolha = escolha.lower()

#VERIFICAÇÕES================================================



        if escolha == " ":
            print("Escolha uma letra valida")
            continue
        
        if escolha in testadas:
            print("Essa letra já foi testada escolha outra!")
            continue

        testadas += escolha
      
        
#TESTE=======================================================        

        if escolha in palavra:

           for posicao in range( tamanho ):

                if palavra[ posicao ] == escolha:
                
                    tabuleiro[ posicao ] = escolha

#passa a letra escolhida por todas as posições dentro do tamanho da palavra no tabuleiro, se a letra estiver na palavra, a letra fica na sua posição dentro da palavra
       

#SISTEMA DE CHANCES

        else:
            chances -= 1
            print(f"A letra '{escolha}' não se encontra na palavra e você ainda tem {chances}!")
        
        if (chances == 1):
            print ("Dica:", dica)

        
            
        
        
            

        print( tabuleiro )
        print( "Letras testadas: ", testadas )
        print( "___________________________________________ " )


        
               

        boneco(chances, palavra)


#SE A PESSOA COMPLETAR A PALAVRA===================================================================
        if "_" not in tabuleiro:
            (animacao_boneco(10))

    resposta = input("Deseja jogar novamente? (s/n): ")














