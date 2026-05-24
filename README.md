# KScan 🔍

**Developer CLI toolkit** — Analiza tu código y genera `.gitignore` en segundos.

By [@javifriasj](https://github.com/javifriasj) · same author as [KLogLib](https://github.com/javifriasj/KLog)

---

## Instalación

```bash
pip install kscan
```

---

## Comandos

### `kscan scan` — Analiza líneas de código por lenguaje

```bash
# Analizar directorio actual
kscan scan .

# Analizar otro directorio
kscan scan ./mi-proyecto

# Ordenar por archivos, mostrar solo top 5
kscan scan . --sort files --top 5
```

**Output:**

```
╭──────────────────────────────────────────────────────────╮
│ Language           │ Files │  Lines │ Share               │
├──────────────────────────────────────────────────────────┤
│ Python             │    12 │  1,842 │  62.3% ████████████ │
│ JavaScript         │     5 │    603 │  20.4% ████         │
│ CSS                │     3 │    301 │  10.2% ██           │
│ Markdown           │     2 │    218 │   7.1% █            │
╰──────────────────────────────────────────────────────────╯
  📁 22 files  •  📝 2,964 lines  •  🌐 4 languages
```

### `kscan gitignore` — Genera `.gitignore` para tu proyecto

```bash
# Generar para Python
kscan gitignore python

# Generar para React en otra carpeta
kscan gitignore react --output ./mi-app

# Sobreescribir sin preguntar
kscan gitignore node --force

# Ver todos los tipos disponibles
kscan gitignore list
```

**Tipos soportados:**

| Tipo     | Descripción         |
|----------|---------------------|
| `python` | 🐍 Python           |
| `node`   | 📦 Node.js          |
| `react`  | ⚛️ React            |
| `java`   | ☕ Java             |
| `go`     | 🐹 Go               |
| `rust`   | 🦀 Rust             |

---

## Desarrollo local

```bash
git clone https://github.com/javifriasj/kscan
cd kscan
pip install -e .
```

---

## Licencia

MIT © [Javier Frías Jiménez](https://github.com/javifriasj)
