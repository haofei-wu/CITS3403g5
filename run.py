from app import create_app
from app import db
from app import models
from app.config import Config

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = create_app(Config)

if __name__ == '__main__':
    app.run(debug=True)
