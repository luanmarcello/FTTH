# FTTH Automation Toolkit

Versão 0.1.0 — projeto open source.

Biblioteca Python local para operações de campo em redes de fibra óptica, sem dependências de execução externas. Calcula produtividade com pesos configuráveis, disponibilidade da equipe e uma sugestão de sequência de visitas.

## Como executar

Instale Python 3.10 ou superior. Abra o terminal na pasta extraída:

```sh
python -m ftth_toolkit.cli examples/demo.json
python -m unittest discover -s tests -v
```

O exemplo usa exclusivamente identificadores e coordenadas fictícios. Resultado: três ordens concluídas, 2,00 pontos, média 1,00, dois de três técnicos ativos (66,67%) e uma sequência de três visitas.

## Módulos

- Produtividade: pesos e meta informados no JSON.
- Escala: disponibilidades genéricas, sem nomes ou dados médicos.
- Rotas: prioridade, proximidade em plano cartesiano e limite de paradas.
- CLI: lê JSON e devolve relatório JSON.

A distância é geométrica e não representa quilômetros, tempo de viagem ou trânsito. O plano é uma sugestão; não substitui a validação do supervisor.

Veja o contrato de dados em [architecture.md](docs/architecture.md).

## Privacidade e licença

Não há conexão a sistemas corporativos nem inclusão de informações reais. A licença é MIT. Não publique dados, credenciais ou código de terceiros. A publicação foi autorizada pelo responsável.
