# Trabalho Final - Processamento de Imagens

## Objetivo

A legibilidade das placas veiculares é um fator importante em sistemas de identificação de veículos, monitoramento de trânsito e fiscalização. Entretanto, condições como desfoque, baixa qualidade da imagem e variações de contraste podem dificultar a identificação dos caracteres presentes nas placas.

Diante desse problema, o projeto tem como objetivo desenvolver um sistema capaz de avaliar automaticamente a legibilidade de placas veiculares, utilizando técnicas de processamento digital de imagens, extração de descritores e aprendizado de máquina.

A proposta busca analisar as características das imagens e identificar padrões que permitam diferenciar os níveis de legibilidade, além de comparar o desempenho dos classificadores KNN e SVM nessa tarefa. O sistema também conta com uma interface interativa que permite aplicar o modelo desenvolvido em novas imagens.

Ao final do processamento, as imagens são classificadas em três categorias:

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

Durante o desenvolvimento do projeto, foram utilizadas técnicas de processamento digital de imagens para auxiliar na avaliação da legibilidade das placas veiculares. Inicialmente, foram utilizadas as coordenadas presentes nos arquivos XML do dataset para localizar e recortar as placas, permitindo trabalhar apenas com a região de interesse da imagem.

Para simular diferentes condições de legibilidade, foram aplicadas transformações no domínio espacial, utilizando o filtro gaussiano implementado manualmente por meio da convolução, com máscaras de tamanho 5×5 e 15×15 e preenchimento reflexivo nas bordas. Essas máscaras foram utilizadas para gerar diferentes níveis de desfoque. Também foram realizadas transformações pontuais nos valores de intensidade dos pixels, reduzindo o contraste entre os caracteres e o fundo das placas.

Na etapa de extração de características, as imagens foram convertidas para escala de cinza, simplificando o processamento. A partir disso, foram calculados nove descritores: média, variância, desvio padrão, valor mínimo, valor máximo, amplitude, entropia e diferenças médias horizontais e verticais entre pixels vizinhos. A entropia foi calculada a partir do histograma de intensidades, utilizando uma implementação própria. Essas características permitiram representar numericamente aspectos como intensidade, contraste e variação dos pixels, sendo utilizadas posteriormente como entrada dos classificadores.

Também foi realizada uma comparação visual e quantitativa entre as imagens geradas pelo filtro gaussiano manual e as imagens existentes no dataset, utilizando a diferença média absoluta entre os pixels para avaliar a proximidade dos resultados obtidos.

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

Link do dataset: 

- [Download do dataset utilizado no projeto](https://drive.google.com/file/d/1DQ18mNAI09zGMnB4BoQ46EdCN5tyLLEf/view?usp=sharing)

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

A aplicação está hospedada e pode ser acessada pelo seguinte link:

- [Acessar a interface interativa](https://legibilidade-placas-uece.streamlit.app/)

## Conclusão

Durante o desenvolvimento deste trabalho, foram utilizadas diferentes técnicas de processamento digital de imagens, integradas a métodos de aprendizado de máquina para a avaliação automática da legibilidade de placas veiculares.

A comparação entre os classificadores KNN e SVM mostrou que o SVM apresentou melhor desempenho nas avaliações realizadas, sendo escolhido para a implementação da interface interativa. Apesar de os resultados não apresentarem uma acurácia elevada, foi possível identificar padrões que auxiliam na diferenciação das classes de legibilidade.

Como possibilidade de melhoria, o projeto pode ser ampliado com uma maior quantidade e diversidade de imagens, além da utilização de novos descritores e configurações dos classificadores. Dessa forma, o trabalho demonstra o potencial da integração entre processamento digital de imagens e aprendizado de máquina na solução de problemas reais relacionados à identificação veicular.

