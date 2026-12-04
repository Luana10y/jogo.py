import random
palavras = ["foca","gato","borboleta","coruja","girafa","pato"]
max_tentativas = 6
palavra_secreta = random.choice(palavras)

num = 0
while num < max_tentativas:
 letra = input("digite uma letra:")
 palavra_secreta.find(letra)
 if letra in palavra_secreta:
  print("acertou")
 else:
  print("errou")
