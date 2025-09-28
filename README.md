# 🎢 Sistema de Controle de Acesso a um Parque de Diversões

Este é um simples sistema em Python que verifica se uma pessoa pode acessar um brinquedo em um parque de diversões, com base na sua altura e na quantidade de créditos disponíveis.

## 🎯 Objetivo

Praticar o uso de estruturas condicionais (`if`, `elif`, `else`) e entrada de dados (`input`) em Python, aplicando lógica para simular regras de acesso em ambientes de diversão.

---

## 🚀 Como usar

1. Certifique-se de ter o **Python 3** instalado no seu computador.
2. Baixe ou clone este repositório:

```bash
git clone https://github.com/LeonardoSantosmog/seu-repositorio.git
```

3. Execute o script no terminal:

```bash
python controle_parque.py
```

4. Insira sua **altura** (em metros) e **créditos** (número inteiro) quando solicitado.

---

## 🔐 Regras de Acesso

- Altura mínima: **1.37 metros**
- Créditos mínimos: **10**

### Mensagens exibidas:

- ✅ **Altura suficiente** e **créditos suficientes** → "Aproveite o passeio!"
- ❌ **Altura insuficiente**, mas **créditos suficientes** → "Você não é alto o suficiente para andar"
- ❌ **Altura suficiente**, mas **créditos insuficientes** → "Você não tem créditos suficientes"
- ❌ **Altura e créditos insuficientes** → "Você não tem nenhum dos requisitos"

---

## 🧾 Código-fonte

```python
# Sistema de Controle de Acesso a um Parque de Diversões

altura = float(input("qual sua altura: "))
creditos = int(input("Digite seus creditos: "))

if altura > 1.37 and creditos > 10:
  print("Aproveite o passeio!")

elif altura < 1.37 and creditos > 10:
  print("Voce nao e alto o suficiente para andar")

elif altura > 1.37 and creditos < 10:
  print("Voce nao tem creditos suficientes")

else:
  print("Voce nao tem nenhum dos requisitos")
```

---

## 💡 Exemplo de uso

```bash
qual sua altura: 1.40
Digite seus creditos: 15
Aproveite o passeio!
```

---

## 📄 Licença

Este projeto é livre para uso educacional e não possui restrições de licença.

---

## 👨‍💻 Autor

Desenvolvido por [Leonardo Santos](https://github.com/LeonardoSantosmog) ✨
