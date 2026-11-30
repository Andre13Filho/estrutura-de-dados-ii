# Estrutura de Dados II: métodos de ordenação com MySQL

O programa busca 10.000 números em um banco MySQL e compara seis métodos de ordenação em Python:

| Método | Família | Complexidade média |
|---|---|---|
| Bucket Sort | distribuição | O(n + k) |
| Comb Sort | por incrementos (gap) | ≈ O(n log n) na prática |
| Counting Sort | distribuição | O(n + k) |
| Intro Sort | híbrido (Quick + Heap + Insertion) | O(n log n) |
| Radix Sort | distribuição por dígitos | O(d · (n + b)) |
| Tree Sort | árvore binária de busca | O(n log n) |

Cada método recebe uma **cópia da mesma lista**. O tempo é medido em milissegundos e o resultado é comparado com `sorted()` para mostrar **OK** ou **ERRO**.

## Estrutura

```text
main.py              ponto de entrada: busca os números, roda o benchmark e imprime o relatório
database.py          conexão PyMySQL e acesso à tabela numeros
setup_database.py    cria o banco ed2, a tabela numeros e insere 10.000 números aleatórios
benchmark.py         mede o tempo de cada método e confere o resultado
report.py            formata a tabela exibida no terminal
sorting/             um módulo por algoritmo (+ insertion_sort e heap_sort como auxiliares)
sql/ed2.sql          script para criar o banco e a tabela pelo phpMyAdmin
tests/               testes de unidade (unittest)
```

## Ajustes para aceitar os dados

- **Counting Sort:** o vetor de contagem é deslocado pelo menor valor, então aceita negativos e não desperdiça posições abaixo do mínimo.
- **Radix Sort:** os negativos são ordenados à parte pelo valor absoluto e invertidos.
- **Bucket Sort:** usa n baldes com cálculo inteiro do índice, o que evita divisão por zero quando todos os valores são iguais.
- **Tree Sort:** inserção e percurso em ordem são iterativos, para não estourar o limite de recursão do Python com 10.000 valores.
- **Intro Sort:** pivô pela mediana de três, Heap Sort quando a profundidade passa de 2·log₂ n e Insertion Sort em trechos de até 16 elementos.

## Como rodar

1. Instale e inicie o **Vertrigo** (ele traz o MySQL e o phpMyAdmin).
2. Crie o banco e a tabela de uma destas formas:
   - no **phpMyAdmin**, abra a aba SQL e execute `sql/ed2.sql`; ou
   - rode `python setup_database.py`, que também insere os 10.000 números.
3. Se criou pelo phpMyAdmin, preencha a tabela `numeros` (ou rode `python setup_database.py`).
4. Instale a dependência:

   ```bash
   pip install -r requirements.txt
   ```

5. Execute a comparação:

   ```bash
   python main.py
   ```

### Configuração da conexão

Por padrão o programa usa o MySQL do Vertrigo: `localhost:3306`, usuário `root`, banco `ed2`. A senha **não fica no código**: ela vem da variável `MYSQL_PASSWORD` ou, se ela não estiver definida, é pedida no terminal ao rodar o programa.

Para usar outros valores, defina as variáveis `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD` e `MYSQL_DATABASE`. Exemplo no PowerShell:

```powershell
$env:MYSQL_PASSWORD = "sua_senha"
python main.py
```

## Exemplo de saída

```text
Comparação de métodos de ordenação (10000 números do MySQL)
============================================================================================================
Método          Resultado                                                                Status   Tempo (ms)
------------------------------------------------------------------------------------------------------------
Bucket Sort     14, 290, 364, 404, 544 ... 999730, 999773, 999794, 999888, 999977        OK            7.218
Comb Sort       14, 290, 364, 404, 544 ... 999730, 999773, 999794, 999888, 999977        OK           18.276
Counting Sort   14, 290, 364, 404, 544 ... 999730, 999773, 999794, 999888, 999977        OK           94.614
Intro Sort      14, 290, 364, 404, 544 ... 999730, 999773, 999794, 999888, 999977        OK           12.622
Radix Sort      14, 290, 364, 404, 544 ... 999730, 999773, 999794, 999888, 999977        OK            4.215
Tree Sort       14, 290, 364, 404, 544 ... 999730, 999773, 999794, 999888, 999977        OK           12.675
============================================================================================================
```

Os tempos variam com a máquina. O Counting Sort fica mais lento aqui porque o intervalo de valores (k = 1.000.000) é 100 vezes maior que a quantidade de números.

## Testes

```bash
python -m unittest discover -s tests -t .
```
