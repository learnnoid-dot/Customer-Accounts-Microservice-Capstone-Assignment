# Task 22: Talisman Security Headers (`service/__init__.py`)

## Public GitHub Repository URL

```text
https://github.com/<your-username>/<your-repo-name>/blob/main/service/__init__.py
```

## Complete `service/__init__.py` Configuration

```python
"""
Package: service
Package for the application models and service routes
This module creates and configures the Flask app and sets up the logging
and SQL database
"""
import sys
from flask import Flask
from flask_talisman import Talisman
from flask_cors import CORS
from service import config
from service.common import log_handlers

# Create Flask application
app = Flask(__name__)
app.config.from_object(config)

# Configure Talisman security headers and CORS policies
talisman = Talisman(app)
CORS(app)

# Import the routes After the Flask app is created
# pylint: disable=wrong-import-position, cyclic-import, wrong-import-order
from service import routes, models  # noqa: F401 E402
from service.common import error_handlers, cli_commands  # noqa: F401 E402

# Set up logging for production
log_handlers.init_logging(app, "gunicorn.error")

app.logger.info(70 * "*")
app.logger.info("  A C C O U N T   S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info(70 * "*")

try:
    models.init_db(app)  # make our sqlalchemy tables
except Exception as error:  # pylint: disable=broad-except
    app.logger.critical("%s: Cannot continue", error)
    # gunicorn requires exit code 4 to stop spawning workers when they die
    sys.exit(4)

app.logger.info("Service initialized!")
```

## Verification Checklist

- [x] Repository is **Public** and accessible without authentication
- [x] URL points directly to `service/__init__.py` using `/blob/main/service/__init__.py`
- [x] `Talisman` is imported from `flask_talisman` and initialized with `talisman = Talisman(app)`
- [x] Unit tests (`nosetests`) verify security headers (`X-Frame-Options`, `X-Content-Type-Options`, `Content-Security-Policy`)