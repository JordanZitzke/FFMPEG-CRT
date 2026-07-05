# 📺 PS2 SMS Batch Converter

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![FFmpeg](https://img.shields.io/badge/FFmpeg-enabled-orange)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey)

Uma interface gráfica leve (GUI) construída em Python para automatizar a conversão em lote de vídeos modernos para os padrões estritos do **Simple Media System (SMS)** do PlayStation 2, otimizados para reprodução em TVs CRT.

## 🎯 Objetivo

Fornecer uma ferramenta nativa e de baixo consumo de recursos que abstrai a complexidade da linha de comando do FFmpeg. O software permite selecionar múltiplos arquivos (filmes, episódios de séries), definir um diretório de saída e realizar o transcode em lote para `.avi` com o codec XviD, garantindo compatibilidade total com o hardware legado do PS2.

## 🧠 Motivação

Preservar a experiência autêntica de consumir mídia em hardware retrô e TVs CRT tem seu preço na usabilidade. O processo manual de conversão via CLI para cada arquivo individual quebrava o fluxo de trabalho e tornava a organização da biblioteca morosa e burocrática. 

Este projeto nasceu da necessidade de:
1. **Automatizar tarefas repetitivas** (Batch processing).
2. **Evitar sobrescritas acidentais** mantendo o *naming convention* original, alterando apenas a extensão.
3. **Desacoplar a UI do processamento**, utilizando threads separadas para não congelar a interface durante o alto consumo de CPU exigido pelo transcode.

## 🛠️ Tecnologias e Arquitetura

- **Python 3:** Linguagem base para orquestração.
- **Tkinter:** Biblioteca padrão do Python para uma UI nativa e sem dependências pesadas de terceiros (como Electron ou Qt).
- **Threading:** Utilizado para rodar as chamadas do sistema em *background*, mantendo a interface responsiva.
- **FFmpeg (Subprocess):** Motor de conversão de mídia chamado via subprocessos.

### Especificações do Transcode (Under the Hood)
O script utiliza a seguinte configuração de codificação, homologada para o SMS:
- **Vídeo:** Codec `mpeg4` com tag `xvid`.
- **Resolução:** Redimensionamento forçado para `640x480` (Ideal para aspect ratio 4:3 de CRTs).
- **Bitrate de Vídeo:** Limitado a `1200k` para evitar gargalos de leitura via USB 1.1 ou rede (SMB) no PS2.
- **Áudio:** Codec `libmp3lame` (MP3) a `128k`, em `2` canais (Stereo).

## 🚀 Instalação e Uso

### Pré-requisitos
Certifique-se de ter o Python 3 e o FFmpeg instalados no seu sistema. 

Para usuários de distribuições baseadas em Debian/Ubuntu (como Pop!_OS, Linux Mint ou Ubuntu Budgie), você pode instalar as dependências via terminal:

```bash
sudo apt update
sudo apt install python3 ffmpeg python3-tk
```

### Executando a Aplicação
1. Clone este repositório:
```bash
git clone [https://github.com/SEU_USUARIO/ps2-sms-batch-converter.git](https://github.com/SEU_USUARIO/ps2-sms-batch-converter.git)
cd ps2-sms-batch-converter
```
2. Execute o script principal:
```bash
python3 conversor_ps2.py
```

## ⚙️ Como Customizar

A arquitetura foi pensada para ser facilmente extensível. Se você desejar alterar parâmetros (como aumentar o bitrate ou aplicar *hardcoded subs*), basta editar a constante `FFMPEG_CMD` no topo do arquivo `conversor_ps2.py`:

```python
FFMPEG_CMD = [
    "ffmpeg", "-y", "-i", "{input}",
    # Altere os parâmetros abaixo conforme a sua necessidade
    "-c:v", "mpeg4", "-vtag", "xvid", "-vf", "scale=640:480", "-b:v", "1200k",
    "-c:a", "libmp3lame", "-b:a", "128k", "-ac", "2",
    "{output}"
]
```

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir uma *Issue* relatando bugs ou enviar um *Pull Request* com melhorias (como adição de barra de progresso lendo o *stdout* do FFmpeg, suporte a arrastar-e-soltar, etc).

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
