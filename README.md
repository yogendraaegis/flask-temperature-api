# Flask Temperature API

A small JSON API that converts between Celsius, Fahrenheit, and Kelvin. It rejects invalid values and temperatures below absolute zero.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run
curl 'http://127.0.0.1:5000/convert?value=32&from=f&to=c'
```

The response includes the original value, the source and target units, and the converted result. Use `c`, `f`, or `k` for the units. Invalid requests return HTTP 400 and a JSON error message.

Run the tests with `python -m unittest -v`. The project uses the MIT license.
