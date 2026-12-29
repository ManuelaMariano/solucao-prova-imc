# Calculadora de IMC

Aplicação em Flask que recebe nome, peso e altura, calcula o índice de massa corporal e o classifica em uma faixa. Exercício de prova do curso de Gestão da Tecnologia da Informação da FATEC Jaú.

![Formulário da calculadora](docs/formulario.png)

## Funcionalidades

- Formulário com limites para peso e altura.
- Cálculo do IMC no servidor.
- Classificação em quatro faixas, cada uma com sua cor.

| IMC | Faixa |
| --- | --- |
| Menor que 18,5 | Abaixo do peso |
| 18,5 a 24,9 | Peso normal |
| 25 a 29,9 | Sobrepeso |
| 30 ou mais | Obesidade |

## Tecnologias

Python, Flask, Jinja, Bootstrap 5.

## Como executar

```bash
git clone https://github.com/ManuelaMariano/solucao-prova-imc.git
cd solucao-prova-imc
python -m venv venv
venv\Scripts\activate        # Linux e macOS: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abra <http://127.0.0.1:5000>.

## Próximos passos

- [ ] Mostrar o resultado na tela: o cálculo é feito, mas o template ainda não recebe a variável `resultado`.
- [ ] Validar os dados também no servidor.
- [ ] Preencher a página da equipe.

A primeira tentativa está em [calculadora_imc](https://github.com/ManuelaMariano/calculadora_imc).
