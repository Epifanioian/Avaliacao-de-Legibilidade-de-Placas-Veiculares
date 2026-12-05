## Objetivo

O trabalho tem como objetivo avaliar automaticamente a legibilidade de placas veiculares utilizando técnicas de processamento digital de imagens, extração de descritores e aprendizado de máquina.

As imagens são classificadas em três categorias:

- Legível;
- Parcialmente legível;
- Ilegível.

## Metodologia

O projeto foi desenvolvido a partir das seguintes etapas:

- Preparação do dataset.
- Localização e recorte das placas veiculares.
- Implementação manual do filtro gaussiano.
- Comparação visual e quantitativa das transformações.
- Construção do dataset de classificação.
- Extração de características das imagens.
- Treinamento dos classificadores KNN e SVM.
- Avaliação dos resultados.
- Desenvolvimento de uma interface interativa.

## Técnicas utilizadas

### Transformações no domínio espacial

Foram utilizadas para modificar a qualidade visual das placas e simular diferentes condições de legibilidade.

### Filtro gaussiano

Foi implementado manualmente para simular diferentes níveis de desfoque, representando situações em que os caracteres das placas apresentam dificuldade de visualização.

### Alterações de intensidade

Foram utilizadas para simular condições desfavoráveis de visualização, reduzindo a distinção entre os caracteres e o fundo da placa.

### Conversão para escala de cinza

Essa técnica foi utilizada para simplificar o processamento e facilitar a extração das características, sem depender das informações de cor.

### Entropia

Foi implementada manualmente para auxiliar na identificação das diferenças entre placas com diferentes níveis de legibilidade.

### Descritores estatísticos

Foram utilizados nove descritores: média, variância, desvio padrão, valor mínimo, valor máximo, amplitude, entropia e diferenças horizontais e verticais entre pixels vizinhos.

Esses descritores permitem representar cada imagem por meio de valores numéricos relacionados à intensidade, ao contraste e à variação dos pixels. Foram utilizados como entrada dos classificadores.

## Aprendizado de máquina e avaliação dos modelos

### KNN (K-Nearest Neighbors)

O KNN é um algoritmo de classificação que considera a proximidade entre as características de uma amostra e as amostras conhecidas. Foi utilizado para classificar as placas com base na semelhança entre seus descritores.

### SVM (Support Vector Machine)

O SVM é um algoritmo de classificação que busca estabelecer fronteiras de separação entre diferentes classes. Foi utilizado como alternativa ao KNN, permitindo comparar o desempenho dos dois classificadores na avaliação da legibilidade.

### Validação cruzada

A validação cruzada consiste em realizar diferentes divisões dos dados de treinamento para avaliar o desempenho dos classificadores. Foi utilizada para obter uma avaliação mais consistente dos modelos.

### Otimização de hiperparâmetros

Consiste em testar diferentes configurações dos classificadores para identificar aquelas que apresentam melhor desempenho. Foi utilizada para melhorar os resultados do KNN e do SVM.

### Matrizes de confusão

As matrizes de confusão permitem visualizar os acertos e erros dos classificadores em cada categoria. Foram utilizadas para identificar quais níveis de legibilidade apresentaram maior dificuldade de classificação.

## Dataset

O conjunto definitivo possui 150 imagens, distribuídas igualmente entre as três classes de legibilidade.

- 50 imagens legíveis;
- 50 imagens parcialmente legíveis;
- 50 imagens ilegíveis.

Foram utilizadas 105 imagens para treinamento, 45 para teste interno e outras 30 imagens para avaliação externa.

Link do dataset: a disponibilizar.

## Resultados

| Avaliação | KNN | SVM |
|---|---:|---:|
| Validação cruzada | 69,52% | 71,43% |
| Teste interno | 53,33% | 62,22% |
| Teste externo | 60,00% | 63,33% |

O SVM apresentou os melhores resultados nas três avaliações, sendo escolhido para utilização na interface interativa.

## Estrutura do repositório

```text
Avaliacao-de-Legibilidade-de-Placas-Veiculares/
│
├── .devcontainer/
│
├── modelo/
│
├── notebook/
│   └── processamento_placas.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```
## Instruções de execução

Instale as dependências:

```bash
pip install -r requirements.txt
```

Para executar o notebook, disponibilize os conjuntos de imagens nas respectivas pastas da raiz do projeto.

Acesse a pasta notebook:

```bash
cd notebook
jupyter notebook
```

Abra o arquivo `processamento_placas.ipynb`.

## Interface interativa

A interface permite enviar uma imagem de placa veicular e obter sua classificação de acordo com o nível de legibilidade.

Link da aplicação:https://legibilidade-placas-uece.streamlit.app/

## Conclusão

