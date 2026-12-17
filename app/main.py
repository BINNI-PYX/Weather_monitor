from flask import Flask,render_template # функцию render_template импортируем из модуля flask

app = Flask(__name__) # переменная которая хранит экземпляр приложения


@app.route('/') # декоратор, который связывает URL с функцией
def home():
    city = 'Moscow'
    temperature = 20
    return render_template(
        'index.html',
        city=city,
        temperature=temperature
    ) # возвращаем HTML-шаблон и данные которые будут переданы в 
    # шаблон для отображения на веб-странице

@app.route("/history")
def history():
    return render_template("history.html") # возвращаем HTML-шаблон для страницы истории

if __name__ == '__main__':
    app.run(debug=True) # запуск приложения в режиме отладки