import os
import psutil
import shutil

def limpar_temp():
    temp = os.getenv('TEMP')
    arquivos_removidos = 0

    for arquivo in os.listdir(temp):
        caminho = os.path.join(temp, arquivo)
        try:
            if os.path.isfile(caminho):
                os.remove(caminho)
                arquivos_removidos += 1
            elif os.path.isdir(caminho):
                shutil.rmtree(caminho)
                arquivos_removidos += 1
        except:
            pass

    print(f"\n🧹 {arquivos_removidos} arquivos temporários removidos!")

def verificar_disco():
    disco = psutil.disk_usage('/')

    print("\n💾 Espaço do Disco")
    print("Total:", round(disco.total / (1024**3),2), "GB")
    print("Usado:", round(disco.used / (1024**3),2), "GB")
    print("Livre:", round(disco.free / (1024**3),2), "GB")

def verificar_cpu():
    uso = psutil.cpu_percent(interval=1)
    print("\n⚙️ Uso da CPU:", uso, "%")

def verificar_memoria():
    memoria = psutil.virtual_memory()

    print("\n🧠 Memória RAM")
    print("Total:", round(memoria.total / (1024**3),2), "GB")
    print("Usado:", round(memoria.used / (1024**3),2), "GB")
    print("Livre:", round(memoria.available / (1024**3),2), "GB")

def menu():
    print("\n==============================")
    print("   BOT OTIMIZADOR DO PC")
    print("==============================")
    print("1 - Limpar arquivos temporários")
    print("2 - Ver espaço do disco")
    print("3 - Ver uso da CPU")
    print("4 - Ver memória RAM")
    print("5 - Sair")
    print("==============================")

while True:

    menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        limpar_temp()

    elif opcao == "2":
        verificar_disco()

    elif opcao == "3":
        verificar_cpu()

    elif opcao == "4":
        verificar_memoria()

    elif opcao == "5":
        print("👋 Encerrando bot...")
        break

    else:
        print("❌ Opção inválida")
        