# Mouse-Free: Plano de Implementação

## Visão Geral

Aplicação Python para Windows que permite navegar o cursor do mouse usando apenas o teclado,
através de um sistema de grid recursivo exibido como overlay na tela.

---

## Arquitetura

```
mouse-free/
├── main.py              # Ponto de entrada, inicializa o app em background
├── app.py               # Controlador principal (hotkeys + estado)
├── grid.py              # Lógica de grid e subdivisão de áreas
├── overlay.py           # Janela de overlay transparente (tkinter)
├── mouse.py             # Controle do mouse (movimento e cliques)
└── requirements.txt     # Dependências
```

---

## Dependências

```
keyboard       # Registro de hotkeys globais (Super + teclas)
tkinter        # Overlay visual (já vem com Python)
pyautogui      # Controle do mouse (mover, clicar)
screeninfo     # Obter resolução da tela
```

---

## Componentes

### 1. `grid.py` — Lógica de Grid

- Mantém uma **pilha de áreas** (stack), onde cada área é `(x, y, width, height)`
- A área inicial é a tela inteira
- Ao selecionar um quadrante (1–4), empurra a sub-área na pilha:
  - `1` → top-left
  - `2` → top-right
  - `3` → bottom-left
  - `4` → bottom-right
- ENTER → retorna o centro da área atual para mover o mouse
- ESC → cancela e fecha o overlay

```python
# Mapeamento de quadrantes
quadrants = {
    1: (x,          y,          w//2, h//2),  # top-left
    2: (x + w//2,   y,          w//2, h//2),  # top-right
    3: (x,          y + h//2,   w//2, h//2),  # bottom-left
    4: (x + w//2,   y + h//2,   w//2, h//2),  # bottom-right
}
```

### 2. `overlay.py` — Janela Visual

- Janela tkinter **fullscreen, transparente, always-on-top**
- Exibe o grid dividindo a área atual em 4 retângulos com bordas visíveis
- Cada retângulo exibe o número do atalho correspondente (1, 2, 3, 4)
- Fundo semi-transparente para não bloquear visibilidade
- Atualiza a cada seleção para mostrar a sub-área escolhida

Técnica de transparência no Windows:
```python
window.attributes('-alpha', 0.4)
window.attributes('-topmost', True)
window.overrideredirect(True)  # Sem borda/barra de título
```

### 3. `mouse.py` — Controle do Mouse

- `move_to(x, y)` — move o cursor via `pyautogui.moveTo()`
- `left_click()` — clique esquerdo na posição atual
- `right_click()` — clique direito na posição atual

### 4. `app.py` — Controlador Principal

Registra os hotkeys globais via `keyboard`:

| Atalho          | Ação                                      |
|-----------------|-------------------------------------------|
| `Super + Space` | Ativa o grid (área = tela inteira)        |
| `Super + 1`     | Seleciona quadrante 1 (subdivide)         |
| `Super + 2`     | Seleciona quadrante 2 (subdivide)         |
| `Super + 3`     | Seleciona quadrante 3 (subdivide)         |
| `Super + 4`     | Seleciona quadrante 4 (subdivide)         |
| `Enter`         | Confirma: move mouse ao centro da área    |
| `Esc`           | Cancela e fecha o overlay                 |
| `Super + F1`    | Clique esquerdo na posição atual do mouse |
| `Super + F2`    | Clique direito na posição atual do mouse  |

> Nota: A tecla `Super` no Windows é a tecla `Win`. A biblioteca `keyboard` pode
> ter limitações com a tecla Win — avaliar uso de `win32con` como alternativa se necessário.

### 5. `main.py` — Ponto de Entrada

- Inicializa o app em background com `keyboard.wait()`
- Mantém o processo vivo enquanto aguarda hotkeys

---

## Fluxo de Execução

```
1. main.py inicia → registra hotkeys → aguarda em background

2. Usuário pressiona Super+Space
   → overlay aparece mostrando a tela dividida em 4

3. Usuário pressiona Super+2
   → pilha: [tela_inteira, quadrante_2]
   → overlay redesenha mostrando quadrante_2 dividido em 4

4. Usuário pressiona Super+1
   → pilha: [tela_inteira, quadrante_2, sub_quadrante_1]
   → overlay redesenha

5. Usuário pressiona Enter
   → mouse move para o centro de sub_quadrante_1
   → overlay fecha
   → pilha limpa

6. Usuário pressiona Esc (a qualquer momento)
   → overlay fecha
   → pilha limpa
```

---

## Ordem de Implementação

1. `grid.py` — lógica pura, testável isoladamente
2. `mouse.py` — funções simples de controle
3. `overlay.py` — janela tkinter com canvas
4. `app.py` — integração dos hotkeys com grid e overlay
5. `main.py` — inicialização
6. `requirements.txt` — dependências

---

## Verificação / Teste

1. Instalar dependências: `pip install keyboard pyautogui screeninfo`
2. Executar: `python main.py` (como Administrador — necessário para hotkeys globais no Windows)
3. Verificar que o overlay aparece ao pressionar o atalho de ativação
4. Navegar por 2-3 níveis de subdivisão e confirmar com Enter
5. Verificar que o mouse se move ao centro correto
6. Verificar que ESC fecha o overlay sem mover o mouse
7. Testar atalhos de clique esquerdo/direito
