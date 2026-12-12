from flask import Flask

app = Flask(__name__) # переменная которая хранит экземпляр приложения


@app.route('/') # декоратор, который связывает URL с функцией
def home():
    return 'Система мониторинга погоды'

if __name__ == '__main__':
    app.run(debug=True) # запуск приложения в режиме отладки