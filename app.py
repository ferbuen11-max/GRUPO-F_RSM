from flask import Flask
from config import *

from routes.home import home
from routes.upload import upload
from routes.modelo import modelo 
from routes.design import design  
from routes.results import results  
from routes.surface import surface
from routes.report import report
from routes.predict import predict


app = Flask(__name__)

app.config["SECRET_KEY"] = SECRET_KEY
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

app.register_blueprint(home)
app.register_blueprint(upload)
app.register_blueprint(modelo)
app.register_blueprint(design)
app.register_blueprint(results)
app.register_blueprint(surface)
app.register_blueprint(report)
app.register_blueprint(predict)

if __name__ == "__main__":

    print("\nRUTAS REGISTRADAS:\n")

    for regla in app.url_map.iter_rules():
        print(regla)

    app.run(debug=True)