from decimal import Decimal, InvalidOperation

from flask import Flask, request

app = Flask(__name__)


@app.get('/convert')
def convert():
    source = request.args.get('from', '').lower()
    target = request.args.get('to', '').lower()
    units = {'c', 'f', 'k'}
    if source not in units or target not in units:
        return {'error': 'Use c, f, or k for the from and to units.'}, 400

    try:
        value = Decimal(request.args.get('value', ''))
    except InvalidOperation:
        return {'error': 'Supply a numeric value.'}, 400
    if not value.is_finite() or abs(value) > Decimal('1e12'):
        return {'error': 'Use a finite value between -1e12 and 1e12.'}, 400

    if source == 'f':
        celsius = (value - 32) * 5 / 9
    elif source == 'k':
        celsius = value - Decimal('273.15')
    else:
        celsius = value
    if celsius < Decimal('-273.15'):
        return {'error': 'Temperature cannot be below absolute zero.'}, 400

    if source == target:
        result = value
    elif target == 'f':
        result = celsius * 9 / 5 + 32
    elif target == 'k':
        result = celsius + Decimal('273.15')
    else:
        result = celsius
    return {'value': float(value), 'from': source, 'to': target, 'result': float(round(result, 8))}
