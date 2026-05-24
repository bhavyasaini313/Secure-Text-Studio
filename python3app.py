from flask import Flask, render_template, request
# Import all engines from your logic file
from cipher_logic import (
    caesar_engine, 
    brute_force, 
    vigenere_engine, 
    generate_hash, 
    generate_secure_password,
    get_frequency,
    base64_encode,
    base64_decode
)

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Initialize default values for the UI
    result = ""
    brute_results = None 
    chart_data = [0] * 26 # Empty chart (A-Z)
    
    if request.method == 'POST':
        # 1. Capture User Input
        text = request.form.get('message', '').strip()
        mode = request.form.get('mode')
        user_key = request.form.get('shift', '')
        
        # 2. Generate Chart Data (Frequency Analysis)
        # This allows the dashboard to visualize patterns in the text
        chart_data = get_frequency(text)
        
        # 3. Logic Router
        if mode == 'brute':
            brute_results = brute_force(text)
            
        elif mode == 'hash':
            result = generate_hash(text)
            
        elif mode == 'password_gen':
            # Use the 'shift' box for password length, default to 16
            length = int(user_key) if user_key.isdigit() else 16
            result = generate_secure_password(length)

        elif mode == 'base64_enc':
            result = base64_encode(text)

        elif mode == 'base64_dec':
            result = base64_decode(text)
            
        elif mode == 'vigenere_enc':
            result = vigenere_engine(text, user_key, mode='encrypt')
            
        elif mode == 'vigenere_dec':
            result = vigenere_engine(text, user_key, mode='decrypt')
            
        else:
            # Standard Caesar logic
            shift = int(user_key) if user_key.isdigit() else 0
            result = caesar_engine(text, shift, mode)
            
    # 4. Return everything to the Neon Dashboard
    return render_template(
        'index.html', 
        result=result, 
        brute_results=brute_results, 
        chart_data=chart_data
    )

if __name__ == '__main__':
    app.run(debug=True)