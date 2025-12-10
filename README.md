# Criador de Pontos de Junção

Este projeto é uma aplicação em Python com interface gráfica (GUI), desenvolvida para facilitar e garantir a segurança na criação de Pontos de Junção (Junction Points) no Windows.

A interface, construída com Tkinter e CustomTkinter, permite que o usuário selecione as pastas de origem e destino. O programa, então, exibe o caminho final do link e realiza uma verificação que impede a criação do link caso o destino já exista. Somente após a validação e confirmação, o comando mklink /J é executado. O usuário recebe um retorno imediato indicando o sucesso ou a falha da operação.

## Requisitos

- [Python 3.13.7](https://www.python.org/downloads/)  (Recomendado)

## Como Usar

### **Baixe o zip ou clone o repositório**

1. Instale as dependências:

   ```
   python -m pip install -r requirements.txt
   ```

2. Execute o programa:

   ```
   python main.py
   ```

Utilize a interface gráfica para operar a aplicação.
