# SOP: Criar Repositório e Enviar Código para o GitHub

**Objetivo**: Automatizar a criação de um repositório no GitHub usando a API REST e realizar o primeiro push do código local utilizando os comandos nativos do Git.

**Sempre que o usuário pedir para colocar o código/projeto no GitHub:**
1. Verifique se o `GITHUB_TOKEN` está configurado no arquivo `.env`.
2. O script não pedirá inputs manuais se as credenciais e nome da pasta estiverem definidos.
3. Se o nome do repositório a criar não for explicitamente enviado, use o nome da pasta raiz.

## Ferramenta a utilizar
`execution/upload_to_github.py`

## Entradas:
- `GITHUB_TOKEN` (Variável de ambiente importada do `.env`)

## Passos do Script:
1. Extrair o nome da pasta atual para servir como o nome do repositório, caso não seja passado um nome pelo CLI.
2. Usar a biblioteca `requests` para bater na API do GitHub (`POST https://api.github.com/user/repos`) e tentar criar o repositório.
3. Se o repositório já existir, pegar sua URL silenciosamente e prosseguir para as etapas do Git.
4. Inicializar o repositório local com `git init`.
5. Adicionar a "origin" com o token do GitHub inserido na URL de clone HTTPS para fácil autenticação: `https://<TOKEN>@github.com/<USER>/<REPO>.git`.
6. Garantir que a branch se chame `main` usando `git branch -M main`.
7. Fazer o stage de todos os arquivos (`git add .`) verificando adequadamente o `.gitignore`.
8. Fazer o commit `git commit -m "First commit"`.
9. Enviar o código com `git push -u origin main` (forçando sobregravação se necessário na primeira execução).

## Casos Extremos (Edge Cases):
- **O executável do git não for encontrado:** O script falha dizendo que não encontrou o git e que o sistema operacional precisa tê-lo instalado.
- **Token Inexistente ou Inválido**: O endpoint `user/repos` retornará um erro 401 Unauthorized e o script informará o usuário para verificar o arquivo `.env`.
