# mtxt - Modern Text

A lightweight text renderer that converts custom markup tags into ASCII art emoticons and formatting codes.

## Usage

```bash
python renderer.py <filename>
```

## Supported Tags

| Tag | Output |
|-----|--------|
| `:sad:` | `:(` |
| `:confused:` | `o_O?` |
| `:angry:` | `>:(` |
| `:dead:` | `X_X` |
| `:b:` | Bold text (ANSI code) |
| `:/b:` | End bold (ANSI code) |
| `:pineapple:` | 🍍 |

## Example

Input file `t.mtxt`:
```
Aughhh! I am feeling :dead: today!
```

Run:
```bash
python renderer.py t.mtxt
```

Output:
```
Aughhh! I am feeling X_X today!
```
