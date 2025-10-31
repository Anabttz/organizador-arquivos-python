# 🗃️ Sistema de Cadastro com MySQL em Python

Script simples em Python que organiza automaticamente os arquivos de uma pasta em subpastas, conforme o tipo (imagens, documentos, vídeos, etc).

## Funcionalidades

* Identifica e separa arquivos por extensão.  

* Cria pastas automaticamente (Imagens, Documentos, Vídeos, etc).  

* Evita sobrescrever arquivos com nomes repetidos.  

* Exibe o progresso da organização no terminal.

## Tecnologias

* Python 3

* Módulos nativos: os, shutil


## Como Usar

**1. Clone o repositório**

`git clone https://github.com/seu-usuario/organizador_arquivos.git
cd organizador_arquivos`

**2. Executar o script**

`python main.py`

**3. Digite o caminho da pasta que deseja organizar:**

Ex: ` C:\Users\Ana\Downloads
`

O programa criará automaticamente as pastas:

`Imagens, Documentos, Áudios, Vídeos, Compactados, Executáveis, Scripts, Outros
`
E moverá os arquivos para suas respectivas categorias.


## Estrutura do Código

* **organizador_arquivos(pasta) →** Função principal que organiza os arquivos.
* **Dicionário categorias →** Define as extensões e pastas de destino.
* **Uso de os e shutil →** Para manipulação e movimentação de arquivos.
  




