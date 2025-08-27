# TUTORIAL: Como subir o projeto no GitHub (passo a passo detalhado)

Abaixo seguem duas formas: **A) Usando o site do GitHub (upload pelo navegador)** e **B) Usando Git (linha de comando)**.
Escolha a que for mais confortável. Em cada passo eu descrevo **o que clicar/aperar**.

---
## A) Subir usando o site do GitHub (upload direto do arquivo ZIP ou pastas)

### 1) Criar repositório no GitHub
1. Acesse https://github.com e faça login.
2. No canto superior direito, clique no botão **+** (símbolo de mais).
3. No menu que abrir, clique em **New repository**.
4. Em "Repository name" digite: `SaborExpress-RotasIA`
5. Em "Description" (opcional) cole: "Projeto de otimização de rotas para Sabor Express - IA."
6. Selecione **Public**.
7. Clique no botão **Create repository** (embaixo à direita).

### 2) Fazer upload dos arquivos (opção direta sem usar Git local)
> OBS: Se você baixou o ZIP e quer apenas enviar todos os arquivos pelo navegador:
1. Abra o repositório que acabou de criar (você verá uma página vazia com instruções).
2. Clique em **Add file** (botão verde/cinza à direita).
3. No menu, clique em **Upload files**.
4. Na área "Drag files here to add them to your repository", você pode arrastar o conteúdo da pasta descompactada ou o próprio arquivo `.zip`.
   - Se enviar o `.zip`, o GitHub vai armazená-lo como um arquivo (não descompacta automaticamente). Se você quer que os arquivos fiquem no repositório (melhor), **descompacte localmente** e arraste as pastas/arquivos.
5. Após arrastar os arquivos, role para baixo e em "Commit changes" escreva uma mensagem como `Adiciona projeto inicial` e clique em **Commit changes**.
6. Pronto — os arquivos estarão no repositório.

### 3) Upload da pasta inteira (recomendado: descompactar primeiro)
1. No seu computador, localize o ZIP baixado e clique com botão direito → **Extrair aqui** (ou "Extrair para...").
2. Entre na pasta extraída `SaborExpress-RotasIA` e selecione todos os arquivos (CTRL+A).
3. Arraste tudo para a área de upload do GitHub (passo 2 acima).
4. Clique em **Commit changes**.

---
## B) Subir usando Git (linha de comando) — método profissional (MUITO recomendado)
> Pré-requisitos: Git instalado (https://git-scm.com/) e conta no GitHub.

### 1) Preparar o repositório local
1. No Windows: abra o **Git Bash** ou o **Prompt de Comando**. No Mac/Linux: abra o **Terminal**.
2. Navegue até a pasta onde está o projeto (ex.: `Downloads`):
   - Comando: `cd ~/Downloads`  (ou onde o ZIP foi extraído)
3. Entre na pasta do projeto:
   - `cd SaborExpress-RotasIA`

### 2) Inicializar o repositório e fazer o primeiro commit
Execute os comandos (um por um, pressionando Enter em cada linha):

```bash
git init
git add .
git commit -m "Projeto inicial Sabor Express - IA"
```

### 3) Conectar ao repositório remoto (GitHub)
1. No GitHub (site), dentro do repositório vazio, você verá instruções com uma URL. Copie a URL HTTPS (algo como `https://github.com/seuusuario/SaborExpress-RotasIA.git`).
2. No terminal cole (substitua pela sua URL):
```bash
git branch -M main
git remote add origin https://github.com/seuusuario/SaborExpress-RotasIA.git
git push -u origin main
```

> Pode ser solicitado seu usuário e senha do GitHub (ou token). Use suas credenciais ou configure um Personal Access Token conforme as instruções do GitHub.

### 4) Verificar (no navegador)
1. Volte ao navegador e atualize a página do repositório. Você verá os arquivos enviados.

---
## Dicas finais e "o que apertar" resumido:
- **Botão + → New repository** (criar repositório)
- **Add file → Upload files** (enviar via navegador)
- Se usar terminal: `git init` → `git add .` → `git commit -m "msg"` → `git remote add origin ...` → `git push -u origin main`

Se quiser, eu te mando as linhas prontas com sua conta (substitua apenas `seuusuario`) — cole o texto no terminal e execute.
