# Sobre

O **IntelIF** é um sistema desenvolvido para auxiliar estudantes na organização da sua rotina acadêmica pessoal. A proposta da plataforma é reunir, em um único ambiente, recursos como matérias, arquivos, anotações, tarefas, calendário e quadros de organização, facilitando o acompanhamento das atividades do meio acadêmico de forma prática e centralizada.

Este projeto foi idealizado como parte de um trabalho acadêmico, com foco em criar uma ferramenta funcional e voltada às necessidades reais dos estudantes, permitindo maior controle sobre estudos, prazos e conteúdos, focado no Instituto Federal do Rio Grande do Norte.

## Funcionalidades principais

- Cadastro e organização de matérias
- Separação entre matérias institucionais e pessoais
- Upload e acesso de arquivos e documentos
- Criação de tópicos e anotações por matéria
- Filtros por data, bimestre e tipo de conteúdo
- Calendário com provas, trabalhos e eventos
- Criação de listas e tarefas de forma dinâmica
- Personalização de perfil do usuário
- Visualização de desempenho das matérias
- Integração com perfis de aluno, professor e gestor

## Tecnologias Utilizadas

- HTML5
- CSS3
- JavaScript
- Bootstrap

## Documentação

- [Página de documentação](https://matheusfabsouza.github.io/IntelIF/) - página inicial da documentação do projeto.
- [Manual do Usuário](https://matheusfabsouza.github.io/IntelIF/manual_usuario.html) - orientações para utilizar o sistema.
- [Manual Técnico](https://matheusfabsouza.github.io/IntelIF/manual_tecnico.html) - orientações para instalação, configuração e informações sobre a estrutura do projeto.

## Como Executar o Projeto
Siga as instruções abaixo para configurar o ambiente do projeto após clonar o repositório.

### 1. Criando e Ativando o Ambiente Virtual
```bash
python -m venv venv  
venv\Scripts\Activate.ps1
```

### 2. Instalando as Dependências
```bash
pip install -r requirements.txt  
```

### 3. Aplicando as Migrações
```bash
python manage.py migrate  
```

### 4. Executando o Servidor

```bash
python manage.py runserver  
```

### 5. Acessando o Sistema

Abra o navegador e acesse:

```
http://127.0.0.1:8000

```
Login com a conta do suap.

## Integrantes

- Lucas Thierry
- Matheus Fabricio
