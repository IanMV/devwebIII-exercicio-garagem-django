# API REST de Garagem de Veículos

Exercício de desenvolvimento de uma API REST usando o template do professor Marco André para disciplina de Desenvolvimento Web III.

## Diagrama de Entidades

![Diagrama de Entidades](core.png)

## Endpoints e Execução

Instalar dependências do projeto:

~~~shell
pdm install
~~~

Aplicar migrações do banco de dados:

~~~shell
pdm run migrate
~~~

Carregar dados postiços:

~~~shell
pdm run dumpdata
pdm run loaddata
~~~

Iniciar API:

~~~shell
pdm run dev
~~~

Superusuário no painel de Admin:

- Email: <a@a.com>
- Senha: teste.123

Crie um veículo:

~~~shell
curl -X POST -H "Content-Type: application/json" -d '{"nome":"cor"}' http://127.0.0.1:8000/api/cores/ && curl -X POST -H "Content-Type: application/json" -d '{"nome":"Mustang GT", "marca": "Ford", "categoria": "Esportivo"}' http://127.0.0.1:8000/api/modelos/ &&
curl -X POST -H "Content-Type: application/json" -d '{"descricao":"Spoiler"}' http://127.0.0.1:8000/api/acessorios/ &&
curl -X POST -H "Content-Type: application/json" -d '{"ano": 2026, "preco": 5843, "modelo": 1, "cor": 1, "acessorios": [1], "usuario": "2"}' http://127.0.0.1:8000/api/veiculos/
~~~

Visualize o veículo e seu dono:

~~~shell
curl -X GET http://127.0.0.1:8000/api/veiculos/1/
~~~
