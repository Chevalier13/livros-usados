# Literatus - Sistema de Gestão de Sebo de Livros 

##  Sobre o Projeto
O Literatus é uma API REST desenvolvida em Django para gerenciar o acervo de um sebo de livros usados, permitindo o controle de estoque e catalogação de obras.

##  Funcionalidades Esperadas
- Cadastro de livros com título, autor e descrição.
- Controle de estado de conservação do livro.
- Listagem geral do acervo via API.
- Filtragem de livros disponíveis para troca/venda via API.

##  Dados Armazenados
Para cada livro, armazenaremos:
- Título (Texto)
- Autor (Texto)
- Descrição/Sinopse (Texto longo)
- Estado de Conservação (Novo, Semi-novo, Usado, Danificado)
- Data de Cadastro