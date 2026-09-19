# Configuração do MySQL

Este guia explica como configurar o MySQL para executar este projeto.

## Requisitos

- MySQL Server instalado e em execução
- Python 3.10 ou superior
- Um banco de dados MySQL disponível

Se você estiver usando Windows com WSL, o MySQL pode ser instalado no Windows e acessado pelo projeto através do WSL.

## Instalação do MySQL no Windows

Baixe o instalador oficial do MySQL:

[MySQL Installer para Windows](https://dev.mysql.com/doc/mysql-installer/en/)

Durante a instalação:

- mantenha a porta padrão `3306`;
- defina uma senha para o usuário `root`;
- configure o MySQL como um serviço do Windows;
- instale o MySQL Workbench se quiser administrar o banco por uma interface gráfica.

Depois da instalação, confirme que o serviço do MySQL está em execução. No Windows, abra o aplicativo **Serviços** e procure por um serviço como `MySQL80`.

## Acesso ao MySQL

No terminal, conecte-se ao servidor com:

```bash
mysql -h 127.0.0.1 -P 3306 -u root -p
```

Digite a senha definida durante a instalação.

Se o comando `mysql` não for encontrado no Windows, execute o cliente usando o caminho completo, por exemplo:

```powershell
& "C:\Program Files\MySQL\MySQL Server 8.4\bin\mysql.exe" -u root -p
```

O caminho pode variar de acordo com a versão instalada.

## Criação do banco e do usuário

Depois de entrar no cliente MySQL, execute os comandos abaixo:

```sql
CREATE DATABASE estrutura_dados;

CREATE USER 'estrutura_user'@'localhost'
IDENTIFIED BY 'SenhaForte123!';

GRANT ALL PRIVILEGES
ON estrutura_dados.*
TO 'estrutura_user'@'localhost';

FLUSH PRIVILEGES;
```

O banco `estrutura_dados` precisa existir antes da execução do projeto. O programa Python criará automaticamente a tabela `random_numbers`.

A documentação oficial do MySQL explica os comandos [`CREATE DATABASE`](https://dev.mysql.com/doc/refman/8.4/en/create-database.html), [`CREATE USER`](https://dev.mysql.com/doc/refman/8.4/en/create-user.html) e `GRANT`.

## Configuração do projeto

Na raiz do repositório, copie o arquivo de exemplo:

```bash
cp .env.example .env
```

Abra o arquivo `.env` e preencha os dados da sua instalação:

```text
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_USER=estrutura_user
MYSQL_PASSWORD=SenhaForte123!
MYSQL_DATABASE=estrutura_dados
```

O projeto carrega automaticamente as variáveis do arquivo `.env`.

## Instalação das dependências Python

No terminal, dentro da pasta do projeto, execute:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

No Windows PowerShell, a ativação do ambiente virtual é feita com:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Execução do projeto

Primeiro, crie a tabela e insira 10.000 números aleatórios:

```bash
python3 setup_database.py
```

Depois, leia os valores do banco e execute os seis algoritmos de ordenação:

```bash
python3 main.py
```

O programa exibirá o tempo de execução de:

- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Heap Sort

## Problemas comuns

### `Can't connect to MySQL server`

Verifique se o serviço do MySQL está em execução e se a porta configurada no `.env` é `3306`.

### `Access denied for user`

Confira `MYSQL_USER`, `MYSQL_PASSWORD` e `MYSQL_DATABASE`. Se o usuário ainda não tiver sido criado, execute novamente os comandos de criação e permissão.

### `Unknown database 'estrutura_dados'`

Crie o banco executando:

```sql
CREATE DATABASE estrutura_dados;
```

### `No module named mysql`

Ative o ambiente virtual e instale as dependências:

```bash
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### Acesso pelo WSL

Se o MySQL estiver instalado no Windows e o projeto estiver sendo executado no WSL, use `127.0.0.1` em `MYSQL_HOST`. Se houver erro de permissão para o usuário, será necessário criar uma conta MySQL que aceite conexões originadas pelo WSL.
