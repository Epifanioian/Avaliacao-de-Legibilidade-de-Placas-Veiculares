# Trabalho Final - Processamento de Imagens

## Avaliação Automática da Legibilidade de Placas Veiculares Utilizando Descritores e Classificadores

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

<div align="center">
  <img src="https://github.com/user-attachments/assets/7e70e687-1d14-4f11-ad77-d2f1abd77a7a" width="500" alt="Localização da placa veicular">
  <p><em>Localização da placa veicular utilizando as coordenadas do arquivo XML.</em></p>
</div>

<div align="center">
  <img src="https://github.com/user-attachments/assets/cba5facf-98c0-4678-962a-1c51a5cca3eb" width="500" alt="Placa veicular recortada">
  <p><em>Recorte da região de interesse para o processamento da placa veicular.</em></p>
</div>



## Técnicas utilizadas

Durante o desenvolvimento do projeto, foram utilizadas técnicas de processamento digital de imagens para auxiliar na avaliação da legibilidade das placas veiculares. Inicialmente, foram utilizadas as coordenadas presentes nos arquivos XML do dataset para localizar e recortar as placas, permitindo trabalhar apenas com a região de interesse da imagem.

Para simular diferentes condições de legibilidade, foram aplicadas transformações no domínio espacial, utilizando o filtro gaussiano implementado manualmente por meio da convolução, com máscaras de tamanho 5×5 e 15×15 e preenchimento reflexivo nas bordas. Essas máscaras foram utilizadas para gerar diferentes níveis de desfoque. Também foram realizadas transformações pontuais nos valores de intensidade dos pixels, reduzindo o contraste entre os caracteres e o fundo das placas.

Na etapa de extração de características, as imagens foram convertidas para escala de cinza, simplificando o processamento. A partir disso, foram calculados nove descritores: média, variância, desvio padrão, valor mínimo, valor máximo, amplitude, entropia e diferenças médias horizontais e verticais entre pixels vizinhos. A entropia foi calculada a partir do histograma de intensidades, utilizando uma implementação própria. Essas características permitiram representar numericamente aspectos como intensidade, contraste e variação dos pixels, sendo utilizadas posteriormente como entrada dos classificadores.

Também foi realizada uma comparação visual e quantitativa entre as imagens geradas pelo filtro gaussiano manual e as imagens existentes no dataset, utilizando a diferença média absoluta entre os pixels para avaliar a proximidade dos resultados obtidos.

<div align="center">
  <img src="https://github.com/user-attachments/assets/4aed2ee8-f6d4-4b25-ba6e-56453b9b39a6" width="500" alt="Comparação do filtro gaussiano">
  <p><em>Comparação visual entre as imagens do dataset e os resultados obtidos com a aplicação do filtro gaussiano manual.</em></p>
</div>


## Aprendizado de máquina e avaliação dos modelos

Após a extração dos descritores das imagens, foram utilizados dois algoritmos de aprendizado de máquina, KNN (K-Nearest Neighbors) e SVM (Support Vector Machine), com o objetivo de classificar as placas veiculares de acordo com seus níveis de legibilidade.

O KNN realiza a classificação com base na semelhança entre as características das imagens, considerando as amostras mais próximas. Já o SVM busca estabelecer fronteiras de separação entre as diferentes classes. A utilização desses dois algoritmos permitiu comparar diferentes abordagens de classificação aplicadas ao mesmo conjunto de dados.

Durante o treinamento, foi utilizada a validação cruzada para avaliar o desempenho dos modelos em diferentes divisões dos dados. Também foi realizada a otimização dos hiperparâmetros, testando diferentes configurações dos classificadores para identificar aquelas que apresentavam os melhores resultados.

Para avaliar o desempenho dos modelos, foram utilizadas as acurácias e as matrizes de confusão, permitindo analisar os acertos, os erros e as dificuldades de classificação em cada categoria de legibilidade. Além dos testes internos, foi utilizado um conjunto de imagens externas para avaliar o comportamento dos classificadores diante de imagens que não participaram do treinamento.

## Dataset

O conjunto definitivo possui 150 imagens, distribuídas igualmente entre as três classes de legibilidade.

- 50 imagens legíveis;
- 50 imagens parcialmente legíveis;
- 50 imagens ilegíveis.

Foram utilizadas 105 imagens para treinamento, 45 para teste interno e outras 30 imagens para avaliação externa.

Link do dataset: 

- [Download do dataset utilizado no projeto](https://drive.google.com/file/d/1DQ18mNAI09zGMnB4BoQ46EdCN5tyLLEf/view?usp=sharing)

## Requisitos

A tabela abaixo apresenta os requisitos técnicos do trabalho e como foram atendidos durante o desenvolvimento do projeto.

<div align="center">

| Requisito | Como foi cumprido |
|:---|:---|
| Dataset relacionado ao tema escolhido | Construção de um conjunto de 150 imagens de placas veiculares, utilizando imagens de diferentes fontes e imagens submetidas a transformações para representar diferentes níveis de legibilidade. |
| Pelo menos uma técnica de transformação de imagem | Aplicação do filtro gaussiano no domínio espacial e de transformações pontuais nos valores de intensidade dos pixels. |
| Implementação manual das principais técnicas | Implementação própria do filtro gaussiano por convolução, utilizando máscaras 5×5 e 15×15 e preenchimento reflexivo nas bordas. |
| Técnica de compressão ou análise descritiva da informação | Cálculo manual da entropia e extração de descritores estatísticos das imagens. |
| Pipeline de aprendizado visual | Utilização dos classificadores KNN e SVM para avaliar os níveis de legibilidade das placas veiculares. |
| Processamento das imagens do dataset | Extração dos nove descritores das 150 imagens do conjunto definitivo e das 30 imagens de teste externo. |
| Utilização das características em modelos de aprendizado de máquina | Os nove descritores extraídos das imagens foram utilizados como entrada dos classificadores KNN e SVM. |
| Apresentação de resultados visuais e quantitativos | Apresentação de imagens processadas, comparações visuais, acurácias e matrizes de confusão. |
| Estudo da variação dos hiperparâmetros | Utilização do GridSearchCV para testar diferentes configurações do KNN e do SVM, com validação cruzada em cinco divisões agrupadas. |
| Análise e interpretação dos resultados | Comparação do desempenho dos classificadores nos testes internos e externos, identificando o modelo com melhor desempenho. |

</div>

## Requisitos adicionais (Bônus)

<div align="center">

| Requisito | Como foi atendido |
|:---|:---|
| Interface interativa hospedada | Desenvolvimento de uma aplicação utilizando Streamlit, disponibilizada para acesso online. |
| Comparação entre múltiplas técnicas | Comparação entre os classificadores KNN e SVM por meio de acurácias e matrizes de confusão. |
| Aplicação funcional | Desenvolvimento de um sistema que permite o envio de imagens de placas veiculares e a classificação automática de sua legibilidade. |

</div>

## Resultados

| Avaliação | KNN | SVM |
|---|---:|---:|
| Validação cruzada | 69,52% | 71,43% |
| Teste interno | 53,33% | 62,22% |
| Teste externo | 60,00% | 63,33% |

O SVM apresentou os melhores resultados nas três avaliações, sendo escolhido para utilização na interface interativa.

<div align="center">
  <img src="https://github.com/user-attachments/assets/f11d75fa-90fe-460f-bc44-5fff4bb3a108" width="700" alt="Matrizes de confusão">
  <p><em>Matrizes de confusão dos classificadores KNN e SVM nos testes internos e externos.</em></p>
</div>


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

<div align="center">
  <img src="https://github.com/user-attachments/assets/6c155ddb-85c9-4875-9081-3d72bdb04147" width="900" alt="Interface interativa do sistema">
  <p><em>Interface interativa para avaliação automática da legibilidade de placas veiculares.</em></p>
</div>


## Conclusão

Durante o desenvolvimento deste trabalho, foram utilizadas diferentes técnicas de processamento digital de imagens, integradas a métodos de aprendizado de máquina para a avaliação automática da legibilidade de placas veiculares.

A comparação entre os classificadores KNN e SVM mostrou que o SVM apresentou melhor desempenho nas avaliações realizadas, sendo escolhido para a implementação da interface interativa. Apesar de os resultados não apresentarem uma acurácia elevada, foi possível identificar padrões que auxiliam na diferenciação das classes de legibilidade.

Como possibilidade de melhoria, o projeto pode ser ampliado com uma maior quantidade e diversidade de imagens, além da utilização de novos descritores e configurações dos classificadores. Dessa forma, o trabalho demonstra o potencial da integração entre processamento digital de imagens e aprendizado de máquina na solução de problemas reais relacionados à identificação veicular.

## Artigo e apresentação

Além da implementação do sistema, o projeto conta com um artigo científico no formato SBC e uma apresentação de slides, abordando a metodologia, as técnicas utilizadas, os experimentos realizados e a análise dos resultados.

- [Acessar o artigo científico](https://drive.google.com/file/d/1HXX1ZCKywu_LfSU19Fay7zzT9l6Pr8NE/view?usp=sharing)
- [Acessar os slides da apresentação](https://drive.google.com/file/d/1oOn1VjWnd-8dMs8Qi_4LtME3nCDq0dEj/view?usp=sharing)

## Notebook em PDF

Para facilitar a consulta ao código-fonte, também foi disponibilizada uma versão do notebook em formato PDF.

- [Acessar o notebook completo em PDF]([https://drive.google.com/file/d/12RjVkZ7_GrGodOaOU4LxjzQiBbl3N-Wa/view?usp=sharing](https://drive.google.com/file/d/12RjVkZ7_GrGodOaOU4LxjzQiBbl3N-Wa/view?usp=sharing))

## Voltar ao Início
<p align="center"><a href="#top">Voltar ao topo</a></p>
