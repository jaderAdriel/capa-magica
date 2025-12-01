# Capa da Invisibilidade – OpenCV (Python)

Efeito de *capa da invisibilidade* usando processamento de imagem.
A aplicação detecta a cor vermelha na imagem da webcam e substitui essas regiões pelo fundo capturado previamente.

## 📂 Estrutura do Projeto

```
.
├── main.py           # Código principal
├── pyproject.toml    # Configuração do projeto (uv)
├── uv.lock           # Lockfile do uv
└── README.md
```

## 🛠 Requisitos

* Python 3.10+
* uv (gerenciador de ambiente e dependências)
* Webcam

Instale o uv caso ainda não tenha:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 📦 Instalando dependências

O `pyproject.toml` já lista tudo o que você precisa.
Basta rodar:

```bash
uv sync
```

Isso cria o ambiente virtual e instala OpenCV + NumPy.

## ▶️ Executando

```bash
uv run main.py
```

### Controles

* O programa aguarda **5 segundos** para capturar o fundo (fique fora da câmera).
* Pressione **ESC** para encerrar.

## 🪄 Como funciona

1. Captura uma imagem do fundo sem você.
2. Converte cada frame para HSV.
3. Detecta faixas de vermelho usando duas máscaras.
4. Remove a parte vermelha do frame atual e substitui pelo fundo.
5. Exibe o efeito em tempo real.

## 🎯 Ajustes

* Quer trocar a cor da capa?
  Altere os ranges HSV em `main.py`.
* Quer reduzir ruído?
  Ajuste os kernels de `morphologyEx`.

---
