import logging

from flask import Flask, render_template

from config import Config
from services.art_api import get_art

logging.basicConfig(level=logging.INFO,
                    # filename='app.log',
                    # filemode='a',
                    format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)
app.config.from_object(Config)


@app.route('/')
def index():
    logging.info('User requested a random artwork')
    art = get_art()
    return render_template('index.html', art=art)


if __name__ == "__main__":
    app.run()
