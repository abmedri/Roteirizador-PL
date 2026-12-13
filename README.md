# 📦 Roteirizador Pro Entregas

Aplicativo web completo para roteirização multimarca (Mercado Livre, Shopee, Loggi, Amazon, Total Express, Jadlog, Correios, 99, Uber Flash), com leitura por IA (Câmera, Prints, PDF e Excel), mapa interativo sem limite de paradas e exportação KML/GPX.

## 🔐 Segurança e Privacidade
- **Chave API Gemini:** Fica salva **apenas localmente no navegador do seu celular** (`localStorage`) através do botão **⚙️ Config**. Nunca fica exposta no código do GitHub.
- **Proteção por Senha:**
  - **No GitHub Pages (`index.html`):** Na primeira abertura no navegador, a senha que você digitar fica gravada em hash SHA-256 no aparelho. (Senha mestre reserva padrão: `123456`).
  - **No Streamlit Cloud (`app.py`):** Bloqueio no servidor antes mesmo de carregar a página. Configure a sua senha em **Settings -> Secrets** no Streamlit Cloud adicionando:
    ```toml
    APP_PASSWORD = "sua_senha_secreta_aqui"
    ```

## 🚀 Como publicar no GitHub Pages (Recomendado para celular)
1. Crie um repositório no GitHub (pode ser **Privado** ou **Público**).
2. Envie os arquivos deste pacote (`index.html`, `app.py`, `requirements.txt`, `README.md`).
3. No repositório, vá em **Settings -> Pages**.
4. Em **Build and deployment > Branch**, selecione `main` e `/ (root)` e clique em **Save**.
5. Em 1 minuto seu link `https://seu-usuario.github.io/seu-repositorio/` estará no ar!

## ☁️ Como publicar no Streamlit Cloud (Opcional)
1. Acesse [share.streamlit.io](https://share.streamlit.io) e conecte o mesmo repositório do GitHub.
2. Selecione o arquivo principal `app.py`.
3. Em **Advanced settings -> Secrets**, defina `APP_PASSWORD = "sua_senha"`.
4. Clique em **Deploy**.
