#Grupo 7 - Arthur, Gabrielly, Giulia, Rafael Silva
#https://drive.google.com/file/d/1WD5RNKLPnWTJ0w86zcyTheMkW9AwFEnu/view?usp=sharing


import random

energia = 100

print("---------------------------------------")
print("-----Jogo de Sobrevivência na Ilha-----")
print("---------------------------------------")
print("")
print("Você está preso em uma ilha deserta após um naufrágio. Para sobreviver, precisará tomar decisões certas."
      "Escolhas erradas podem levar ao fracasso, enquanto boas escolhas aumentam suas chances de ser resgatado.")
print("Objetivo: Tomar decisões para sobreviver e ser resgatado com o maior nível de energia possível.")
print("")
print("Precione qualquer tecla para proseguir. . . .")
respiro = input(". . . .")
print("")
print("Você acorda em uma ilha deserta após um naufrágio. O sol quente bate em sua pele, e o som das ondas quebra o silêncio. "
      "Sua última lembrança é do barco afundando durante uma tempestade. Agora, você precisa tomar decisões para garantir sua sobrevivência.")
print("(1) Explorar a floresta em busca de recursos.")
print("(2) Caminhar pela praia e procurar sinais de vida.")
escolha1 = input("Escolha: ")

#Cenário 2A – Explorando a Floresta (se escolheu 1)
if escolha1 == "1":
    perda = random.randint(20, 40)
    energia -= perda
    print(f"Você perdeu {perda} pontos de energia. Energia atual: {energia}")
    print("Você entra na floresta e logo encontra um pequeno rio de água cristalina."
          "A sombra das árvores oferece um alívio do calor intenso")
    print("(1) Beber a água do rio")
    print("(2) Procurar uma outra fonte de água")
    escolha2 = input("Escolha: ")
    
    if escolha2 == "1":
        perda = random.randint(15, 35)
        energia -= perda
        print(f"Humm, você começou a passar mal! Você perdeu {perda} pontos de energia. Energia atual: {energia}")
        print("(1) Beber mais a água do rio?")
        print("(2) Procurar uma fonte de água mais segura")
        escolha3 = input("Escolha: ")
        
        if escolha3 == "1":
            perda = random.randint(15, 35)
            energia -= perda
            print(f"Você perdeu {perda} pontos de energia. Energia atual: {energia}")
        else:
            ganho = random.randint(5, 15)
            energia += ganho
            print(f"Você encontra um coqueiro e consegue beber água de coco. Ganhou {ganho} pontos de energia. Energia atual: {energia}")
    else:
        ganho = random.randint(5, 15)
        energia += ganho
        print(f"Você encontra um coqueiro e consegue beber água de coco. Ganhou {ganho} pontos de energia. Energia atual: {energia}")

#Cenário 2B – Caminhando pela Praia
else:
    perda = random.randint(20, 40)
    energia -= perda
    print(f"Você perdeu {perda} pontos de energia. Energia atual: {energia}")
    print("Você decide caminhar pela praia, sentindo o calor do sol e a areia quente sob seus pés."
          "Você também começa a sentir fome e cansaço.")
    print("(1) Caçar ou Pescar")
    print("(2) Procurar Frutas")
    escolha2 = input("Escolha: ")
    
    if escolha2 == "1":
        perda = random.randint(15, 35)
        energia -= perda
        print(f"Você não consegue coletar nada de proteína e consome {perda} pontos de energia. Energia atual: {energia}")
    else:
        ganho = random.randint(10, 25)
        energia += ganho
        print(f"Você encontra frutas e recupera {ganho} pontos de energia. Energia atual: {energia}")

#Cenário 3 – A Noite Chega
print("O sol começa a se pôr, e a temperatura cai rapidamente. O vento aumenta,"
      "e você sabe que precisa se preparar para a noite. Após algum tempo, você encontra destroços do barco,"
      " incluindo madeira, cordas e pedaços de tecido.")
print("(1) Construir um abrigo")
print("(2) Acender uma fogueira")
escolha3 = input("Escolha: ")

if escolha3 == "1":
    perda = random.randint(15, 30)
    energia -= perda
    print(f"Você gasta {perda} pontos de energia para construir o abrigo. Pela manhã, pescadores da ilha o encontram e decidem ajudá-lo. Energia atual: {energia}")
else:
    perda = random.randint(5, 15)
    energia -= perda
    print(f"Você acende a fogueira e gasta {perda} pontos de energia. Um navio distante vê a fumaça e envia uma equipe de resgate rapidamente. Energia atual: {energia}")

if energia > 70:
    print("Resgate com alta energia, foi um final alegre.")
elif energia >= 30:
    print("Resgate com energia baixa, foi um final irônico.")
else:
    print("Resgate com muita fraqueza, foi um final surreal.")

