# TCR (Terminal Clock Renderer)

## 🕒 Introdução  
O **TCR** nasceu de uma ideia simples: eu estava sem nada para fazer e decidi criar um relógio totalmente via **terminal Linux**.  
O objetivo principal é **educacional**, mostrando como é possível brincar com `Python` e `curses` para manipular o terminal de forma criativa.  
Este projeto prova um ponto importante: **simplicidade que funciona é melhor do que complexidade que falha**.  
O código é direto, fácil de entender, e ainda assim entrega uma experiência funcional e divertida.  

---

## ⚙️ Como funciona  
O TCR exibe um relógio digital feito com caracteres especiais em **ASCII-art**.  
A tela é dividida em **três partes principais**:

1. **Display do Relógio**  
   - Mostra a hora atual em formato de dígitos grandes (12h ou 24h).  
   - Os números são construídos com blocos de caracteres especiais.  

2. **Área de Comandos**  
   - Na parte inferior há um quadradinho onde o usuário pode digitar **comandos entre colchetes `[]`**.  
   - O comando só é executado **após pressionar ENTER**, evitando conflito com os atalhos de teclado.  

3. **Atalhos do Teclado**  
   - O programa também responde a teclas rápidas para modificar o comportamento do relógio.  
   - Esses atalhos funcionam em paralelo com o sistema de comandos de texto.  

---

## 🖥️ Comandos disponíveis  

Os comandos devem ser digitados **entre colchetes** e confirmados com ENTER, por exemplo:  
`[help]`  

- `[help]` → Mostra a lista de comandos.  
- `[quit]` → Fecha o programa.  
- `[mod]` → Alterna o modo de exibição da hora (12h / 24h).  
- `[color]` → Troca o esquema de cores do relógio.  
- `[date]` → Exibe a data atual junto com o relógio.  
- `[clear]` → Limpa a tela de comandos.  

---

## ⌨️ Atalhos do teclado  

- `q` → Sair do programa rapidamente.  
- `h` → Alternar entre 12h e 24h.  
- `c` → Mudar esquema de cor.  
- `d` → Mostrar/ocultar data.  

*(Obs.: os atalhos não entram em conflito com os comandos, já que estes só são ativados quando digitados dentro de `[]` e confirmados com ENTER.)*  

---

## 🔧 Detalhe técnico  
O programa foi feito em **Python 3** utilizando a biblioteca **curses** para controlar o terminal.  
A estética minimalista foi proposital: quanto menos dependências, mais leve e confiável.  
Esse projeto mostra como o terminal pode ser poderoso e divertido para criar interfaces visuais sem precisar de frameworks pesados.  

---

### 📜 Licença  
Livre para estudo e modificação. Use como quiser, só não esqueça de dar uma estrelinha ⭐ no meu repositório e me seguir.
