from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__, template_folder='template')

def convert_length(value, from_unit, to_unit):
    units_in_meters = {
        'meter': 1,
        'kilometer': 1000,
        'centimeter': 0.01,
        'millimeter': 0.001,
        'mile': 1609.34,
        'yard': 0.9144,
        'foot': 0.3048,
        'inch': 0.0254
    }
    
    if from_unit not in units_in_meters or to_unit not in units_in_meters:
        return None
    
    return value * units_in_meters[from_unit] / units_in_meters[to_unit]

def convert_weight(value, from_unit, to_unit):
    units_in_kg = {
        'kilogram': 1,
        'gram': 0.001,
        'milligram': 0.000001,
        'pound': 0.453592,
        'ounce': 0.0283495
    }
    
    if from_unit not in units_in_kg or to_unit not in units_in_kg:
        return None
    
    return value * units_in_kg[from_unit] / units_in_kg[to_unit]

def convert_temperature(value, from_unit, to_unit):
    valid_units = ['celsius', 'fahrenheit', 'kelvin']
    if from_unit not in valid_units or to_unit not in valid_units:
        return None
        
    if from_unit == to_unit:
        return value
    elif from_unit == 'celsius':
        return (value * 9/5 + 32) if to_unit == 'fahrenheit' else (value + 273.15)
    elif from_unit == 'fahrenheit':
        return (value - 32) * 5/9 if to_unit == 'celsius' else ((value - 32) * 5/9 + 273.15)
    elif from_unit == 'kelvin':
        return (value - 273.15) if to_unit == 'celsius' else ((value - 273.15) * 9/5 + 32)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    try:
        data = request.get_json()
        conversion_type = data.get('type')
        value = float(data.get('value'))
        from_unit = data.get('from_unit').lower()
        to_unit = data.get('to_unit').lower()
        
        if conversion_type == 'length':
            result = convert_length(value, from_unit, to_unit)
        elif conversion_type == 'weight':
            result = convert_weight(value, from_unit, to_unit)
        elif conversion_type == 'temperature':
            result = convert_temperature(value, from_unit, to_unit)
        else:
            return jsonify({'error': 'Invalid conversion type'}), 400
        
        if result is None:
            return jsonify({'error': 'Invalid units'}), 400
            
        return jsonify({
            'result': round(result, 6),
            'formatted_result': f"{result:.2f}"
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == "__main__":
    import os
    port = int(os.environ.get('PORT', 8080))
    app.run(debug=True, host='0.0.0.0', port=port)
