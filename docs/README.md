# Teste - Desenvolvedor Back-end

Segue a descrição dos desafios e de como rodar a aplicação:

## Instruções para rodar a aplicação

Deve-se copiar os arquivos exemplo de variáveis de ambiente e modificar o valor das variáveis conforme necessário:

```sh
$ cp beeteller/example.env beeteller/.env
$ cp beeteller/example.db.env beeteller/.db.env
```

Em seguida, deve-se iniciar os serviços via docker:

```sh
$ docker compose up -d --build
```

Após executar esse comando, o app estará acessível através de `http://localhost:8001`. Para executar os testes automatizados, é necessário alterar os variáveis `DB_HOST` e `REDIS_HOST` do arquivo `.env` para `"localhost"` e seguir a criação do ambiente:

```sh
$ python3 -m venv env
$ source env/bin/activate
$ cd beeteller
$ pip install -r requirements.txt
$ python manage.py test core
```

Para realizar chamadas manuais para o app, utilizar algum dos seguintes valores como `ispb`: 32074986, 60701190, 31872495, 18236120, 60746948 ou 58160789.

## Desafios

O maior desafio foi implementar o Long Polling. A estratégia utilizada foi a seguinte:
- Quando é iniciado algum stream ou é feita alguma interação, e o retorno do banco de dados é vazio, a view vai se inscrever no canal PUBSUB do ISPB (`ispb:00000000`) no servidor Redis;
- Do outro lado do canal PUBSUB está a view que cria mensagens PIX aleatoriamente. Quando este endpoint é chamado (`POST /api/util/msgs/00000000/1`) e as mensagens são salvas con sucesso, é publicada uma mensagem no canal do ISPB no Redis (`ispb:00000000`);
- Caso haja alguma inscrição ativa neste canal, a view inscrita, ao receber a mensagem, fará uma nova query ao banco de dados e seguirá o fluxo normal da interação/stream;
- Caso nenhuma mensagem seja recebida do canal dentro dos 8 segundos, a interação retornará uma resposta vazia (204);

Outro desafio foi garantir que nenhuma mensagem PIX fosse listada em leituras simultâneas. Para resolver isso, as queries foram feitas dentro de `transaction.atomic()` e foi utilizado o método `.select_for_update(skip_locked=True)`. Dessa forma, as linhas selecionadas permanecem travadas para outras transações de leitura e as linhas já travadas em outras transações são ignoradas pela transação atual.

Finalmente, pensando na integridade das interações, toda vez que uma leitura é feita, fezemos uma vinculação no banco de dados entre a interação e as mensagens PIX que foram retornadas na leitura e da interação atual com a próxima interação. Dessa forma, caso a interação seja buscada mais de uma vez, ela retornará as mesmas mensagens.

***ACTG*** - Geraldo Eloi