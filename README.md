# Data Webhooks

# How to get started

Install the `venv` virtual environment.
```bash
# Create a virtual environment for development.
python -m venv .venv
```

Install FastAPI.
```bash
# Activate the virtual environment.
source .venv/bin/activate
# Install FastAPI using pip.
pip install "fastapi[standard]"
```

Ready to start the webserver as defined in the file `main.py`.
```bash
# Start the webserver.
fastapi dev main.py
```

## Sending requests

Example of `GET` request:
```bash
curl -X GET "http://127.0.0.1:8000/users/1/items/1?q=Something&short=True"
```

Example of `POST` request:
```bash
curl -X POST -i "http://127.0.0.1:8000/items/" \
-H "Content-Type: application/json" \
-d '{"name": "Foo", "description": "An optional description", "price": 45.2, "tax": 3.5}'
```

Example of `PUT` request:
```bash
curl -X PUT -i "http://127.0.0.1:8000/items/1?q=Something" \
-H "Content-Type: application/json" \
-d '{"name": "Foo", "description": "An optional description", "price": 45.2, "tax": 3.5}'
```

FastAPI automatically generates documentation about the endpoints using Swagger, and can be accessed when it's running using an internet browser and going to:
http://127.0.0.1:8000/docs#/default/create_item_items__post


# Documentation
- [FastAPI](https://fastapi.tiangolo.com/)
- [Python 3](https://docs.python.org/3/)
- 