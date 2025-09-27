from flask import Flask, render_template
import pandas as pd

app = Flask(__name__,template_folder='templates')

@app.route('/')
def index():
    # Carregar os dados do arquivo CSV
    df = pd.read_csv('cotacoes.csv')
    # Converter o DataFrame em HTML
    tabela_html = df.to_html(index=False)
    return render_template('index.html', tabela_html=tabela_html)


if __name__ == '__main__':
    app.run(debug=True)
