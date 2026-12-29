
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def pagina_inicial():

    resultado = False

    if request.method == 'POST':

        nome = request.form.get('nome', '').strip()

        # Os mesmos limites do formulário, conferidos também no servidor
        try:
            altura = float(request.form.get('altura', ''))
            peso = float(request.form.get('peso', ''))
            valido = nome != '' and 0.5 <= altura <= 2.5 and 1 <= peso <= 300
        except ValueError:
            valido = False

        if not valido:
            erro = 'Informe o nome, um peso de 1 a 300 kg e uma altura de 0,5 a 2,5 m.'
            return render_template('index.html', resultado=False, erro=erro)

        imc = peso / (altura * altura)

        if imc < 18.5 :
            mensagem = 'Abaixo do Peso'
            cor = 'alert-info'

        elif imc < 25:
            mensagem = 'Peso Normal'
            cor = 'alert-success'

        elif imc < 30:
            mensagem = 'Sobrepeso'
            cor = 'alert-warning'

        else:
            mensagem = 'Obesidade'
            cor = 'alert-danger'

        return render_template(
            'index.html',
            resultado=True,
            nome=nome,
            altura=altura,
            peso=peso,
            imc=round(imc, 2),
            mensagem=mensagem,
            cor=cor
        )

    return render_template('index.html', resultado=resultado)




@app.route('/equipe')
def equipe():
     return render_template('equipe.html')


























## --------------------------------------------------

if __name__ == '__main__':
        app.run(debug=True)
