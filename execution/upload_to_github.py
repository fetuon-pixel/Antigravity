import os
import sys
import subprocess
import requests
from pathlib import Path
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do .env
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    print("Erro: GITHUB_TOKEN não encontrado no arquivo .env")
    sys.exit(1)

def run_command(command, fail_on_error=True):
    """Executa um comando no shell e retorna o output."""
    print(f"Executando: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0 and fail_on_error:
        print(f"Erro ao executar '{command}':\\n{result.stderr}")
        sys.exit(result.returncode)
    return result.stdout.strip()

def get_github_user():
    """Obtém o nome de usuário do GitHub validando o token."""
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    response = requests.get("https://api.github.com/user", headers=headers)
    if response.status_code == 200:
        return response.json().get("login")
    else:
        print(f"Erro ao validar token do GitHub: {response.status_code}")
        print(response.text)
        sys.exit(1)

def create_github_repo(repo_name):
    """Cria um repositório no GitHub para o usuário autenticado."""
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    data = {
        "name": repo_name,
        "private": False,
        "description": "Repositório criado automaticamente pelo Antigravity"
    }
    response = requests.post("https://api.github.com/user/repos", headers=headers, json=data)
    
    if response.status_code == 201:
        print(f"Repositório '{repo_name}' criado com sucesso no GitHub.")
    elif response.status_code == 422: # Unprocessable Entity, geralmente se já existe
        print(f"O repositório '{repo_name}' já existe ou houve um problema de validação. Assumindo que já existe.")
    else:
        print(f"Erro ao criar repositório '{repo_name}': {response.status_code}")
        print(response.text)
        sys.exit(1)

def main():
    # Pega o nome do repositório, por padrão o nome da pasta local
    if len(sys.argv) > 1:
        repo_name = sys.argv[1]
    else:
        repo_name = Path(os.getcwd()).name

    print(f"Iniciando processo para o repositório: {repo_name}")
    
    # 1. Obter o usuário
    username = get_github_user()
    print(f"Autenticado como: {username}")
    
    # 2. Criar repositório no GitHub
    create_github_repo(repo_name)
    
    # URL do repositório incluindo o token para autenticação limpa via CLI
    remote_url = f"https://{GITHUB_TOKEN}@github.com/{username}/{repo_name}.git"

    # 3. Processo Local do Git
    
    # Garante que é um repo git
    if not os.path.isdir(".git"):
        run_command("git init")
    
    # Ignora erro de git remoto se já existir (pode acontecer se o script rodar de novo)
    run_command("git config --global user.name 'Tuon'", fail_on_error=False)
    run_command("git config --global user.email 'tuon@example.com'", fail_on_error=False)
    
    print("Configurando origem...")
    # Tenta remover a origin caso exista
    run_command("git remote remove origin", fail_on_error=False)
    # Adiciona a origin correta
    # Oculta o token caso seja impresso: (substituímos na string enviada para o subprocess)
    print(f"Executando: git remote add origin https://***@github.com/{username}/{repo_name}.git")
    res = subprocess.run(f"git remote add origin {remote_url}", shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Erro ao adicionar o remote: {res.stderr}")
        sys.exit(res.returncode)
        
    # Adicionar tudo e commitar
    run_command("git add .")
    
    # Commit pode falhar se não houver modificações, não dar erro
    print("Criando commit...")
    # Tenta commitar. Se não houver nada, não tem problema
    subprocess.run('git commit -m "First commit"', shell=True, capture_output=True, text=True)
    
    run_command("git branch -M main")
    
    # Push
    print("Enviando código para o GitHub...")
    run_command("git push -u origin main")
    
    print(f"\\n✅ Sucesso! O código foi enviado para https://github.com/{username}/{repo_name}")

if __name__ == "__main__":
    main()
