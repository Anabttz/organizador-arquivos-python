import os
import shutil

def organizador_arquivos(pasta):
    if not os.path.exists(pasta):
        print(f'A pasta {pasta} não existe!')
        return
    
    categorias= {'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
        'Documentos': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
        'Áudios': ['.mp3', '.wav', '.ogg'],
        'Vídeos': ['.mp4', '.mov', '.avi', '.mkv'],
        'Compactados': ['.zip', '.rar', '.7z'],
        'Executáveis': ['.exe', '.msi'],
        'Scripts': ['.py', '.js', '.html', '.css'],
        'Outros': []}

    arquivos= os.listdir(pasta)

    if not arquivos:
        print('Nenhum arquivo encontrado para organizar. ')
        return
    
    for arquivo in arquivos:
        caminho_arquivo= os.path.join(pasta, arquivo)

        if os.path.isdir(caminho_arquivo):
            continue

        nome, extensao= os.path.splitext(arquivo)
        extensao= extensao.lower()

        categoria_destino= 'Outros'
        for categoria, exts in categorias.items():
            if extensao in exts:
                categoria_destino= categoria
                break

        pasta_destino = os.path.join(pasta, categoria_destino)
        os.makedirs(pasta_destino, exist_ok=True)

        destino_final = os.path.join(pasta_destino, arquivo)

        contador= 1
        while os.path.exists(destino_final):
            nome_ajustado= f'{nome}_{contador}{extensao}'
            destino_final= os.path.join(pasta_destino, nome_ajustado)
            contador += 1

        shutil.move(caminho_arquivo, destino_final)
        print(f' {arquivo} {categoria_destino}')

    print('\nOrganização concluída!')

if __name__ == '__main__':
        caminho = input("Digite o caminho da pasta a ser organizada: ").strip()
        organizador_arquivos(caminho)

