from flask import Flask,render_template # функцию render_template импортируем из модуля flask

app = Flask(__name__) # переменная которая хранит экземпляр приложения


@app.route('/') # декоратор, который связывает URL с функцией
def home():
    return render_template('index.html') # возвращает HTML-шаблон 

if __name__ == '__main__':
    app.run(debug=True) # запуск приложения в режиме отладки