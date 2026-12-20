# Restauração de imagens e morfologia matemática

![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-SciPy-013243?logo=numpy&logoColor=white)
![scikit-image](https://img.shields.io/badge/scikit--image-0.26%2B-F7931E)

Experimentos de processamento digital de imagens aplicados a fotos tiradas por mim: filtros adaptativos contra ruído, filtragem no domínio da frequência e segmentação por morfologia matemática. Cada técnica é comparada com uma alternativa mais simples usando PSNR, SSIM e tempo de execução.

Atividade prática 02 de **Processamento Digital de Imagens** (Ciência da Computação, UFPI, 2026.2). A metodologia e a discussão completa estão no relatório entregue na disciplina.

## Destaques

### Mediana adaptativa contra ruído sal e pimenta

![Foto com ruído, mediana fixa 7×7, mediana adaptativa e referência, em três densidades de ruído](docs/a2_comparacao.jpg)

| Densidade do ruído | Mediana 3×3 | Mediana fixa 7×7 | Mediana adaptativa (S<sub>max</sub> = 7) |
| :---: | :---: | :---: | :---: |
| 10 % | 32,65 dB | 28,93 dB | **36,87 dB** |
| 25 % | 26,77 dB | 28,69 dB | **34,47 dB** |
| 40 % | 19,15 dB | 28,30 dB | **32,26 dB** |

PSNR em relação à foto sem ruído. A mediana adaptativa só aumenta a janela onde o ruído exige, e por isso preserva bordas que a 7×7 borra. O custo é tempo: cerca de 2× o da 7×7 nesta máquina.

### Notch ótimo contra ruído periódico

![Padrão de ruído extraído, fator de ponderação e comparação entre notch simples e notch ótimo](docs/a4_otimo.jpg)

Com ruído periódico de amplitude constante, os dois filtros empatam (45,0 dB). Quando a amplitude varia pela imagem, o notch ótimo, que pondera localmente quanto do padrão subtrair, chega a **43,1 dB**, contra 39,4 dB do notch simples.

### Segmentação morfológica

![Etapas do pipeline de segmentação das peças no tabuleiro](docs/c_pipeline.jpg)

Pipeline sobre uma foto com fundo difícil (tabuleiro de xadrez): canal a\* do CIELab, redução de ruído local, *top-hat*, binarização multi-Otsu, remoção de objetos da borda, preenchimento de cavidades e esqueletização. O script também mede como a **ordem das operações** muda o resultado. Por exemplo, abrir antes de remover a borda muda 874 pixels e o índice de Jaccard cai para 0,85.

## O que tem aqui

| Arquivo | Experimento |
|---|---|
| `a1_rrl.py` | A1: filtro adaptativo de redução de ruído local (RRL) contra o filtro de média |
| `a2_mediana.py` | A2: mediana adaptativa contra mediana fixa (ruído sal e pimenta) |
| `a3_a4_frequencia.py` | A3 e A4: espectro de Fourier, rejeita-banda, notch simples e notch ótimo |
| `b_morfologia.py` | B: erosão, dilatação, abertura, fechamento, reconstrução geodésica e granulometria |
| `c_pipeline.py` | C: pipeline de segmentação e estudo da ordem das operações |
| `figuras_a.py` | Figuras das partes 0 e A |
| `gerar_sal_pimenta.py` | Gera as imagens com ruído sal e pimenta |
| `common.py`, `pipeline.py` | Funções compartilhadas (leitura, métricas, figuras) |
| `rodar_tudo.py` | Roda tudo na ordem certa |

```text
.
├── fotos/   fotografias originais
├── res/     imagens com ruído e resultados numéricos (.json)
├── figs/    figuras geradas (criada ao rodar)
└── docs/    figuras usadas neste README
```

## Como rodar

Requisitos: Python 3.11 ou mais novo. As bibliotecas estão no `requirements.txt`: NumPy, SciPy, scikit-image 0.26+, OpenCV, Matplotlib e Pillow.

```bash
git clone https://github.com/hanrri/image-restoration-morphology.git
cd image-restoration-morphology
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python rodar_tudo.py
```

Leva cerca de um minuto. O terminal mostra PSNR, SSIM, tempos e contagens. As 15 figuras vão para `figs/` e os números para `res/*.json`. Os arquivos `.npz` intermediários (cerca de 190 MB) podem ser apagados depois.

As sementes aleatórias são fixas, então os números se repetem. Só os tempos variam conforme a máquina.

Para gerar de novo as imagens com ruído sal e pimenta (densidades 0,10, 0,25 e 0,40):

```bash
python gerar_sal_pimenta.py fotos/20261105_134410.jpg 1024
```

### Problemas comuns

- `ModuleNotFoundError`: o ambiente virtual não está ativo ou faltou o `pip install -r requirements.txt`.
- `FileNotFoundError` em `res/...`: algum script foi rodado fora de ordem. Use o `rodar_tudo.py`.
- Erro com `max_size` em `remove_small_objects`: o scikit-image está desatualizado. Rode `pip install -U scikit-image`.
