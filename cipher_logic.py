import hashlib
import secrets
import string
import collections
import base64

# 1. Caesar Cipher Engine
def caesar_engine(text, shift, mode='encrypt'):
    if mode == 'decrypt':
        shift = -shift
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

# 2. Brute Force Attack Engine
def brute_force(text):
    results = {}
    for shift in range(1, 26):
        results[shift] = caesar_engine(text, shift, mode='decrypt')
    return results

# 3. Vigenère Cipher Engine
def vigenere_engine(text, key, mode='encrypt'):
    result = ""
    key = key.upper().replace(" ", "")
    if not key: return text
    
    key_index = 0
    for char in text:
        if char.isalpha():
            # IMPORTANT: 'A' must be subtracted to get a 0-based shift
            shift = ord(key[key_index % len(key)]) - ord('A')
            
            if mode == 'decrypt': 
                shift = -shift
            
            start = ord('A') if char.isupper() else ord('a')
            # Perform the rotation
            new_pos = (ord(char) - start + shift) % 26
            result += chr(new_pos + start)
            
            key_index += 1  # Only increment for letters
        else:
            result += char
    return result

# 4. Data Integrity Engine (Hashing)
def generate_hash(text):
    # SHA-256 creates a unique 64-character fingerprint
    return hashlib.sha256(text.encode()).hexdigest()

# 5. Authentication Engine (Password Generation)
def generate_secure_password(length=16):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for i in range(length))

# 6. Frequency Analysis Engine (For Dashboard Charts)
def get_frequency(text):
    text = "".join(filter(str.isalpha, text.upper()))
    total = len(text)
    freq_list = []
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    if total == 0:
        return [0] * 26
        
    counts = collections.Counter(text)
    for char in alphabet:
        percentage = round((counts[char] / total) * 100, 2)
        freq_list.append(percentage)
    return freq_list

# 7. Data Representation Engine (Base64)
def base64_encode(text):
    return base64.b64encode(text.encode()).decode()

def base64_decode(text):
    try:
        return base64.b64decode(text.encode()).decode()
    except Exception:
        return "Error: Invalid Base64 Data"

def get_standard_freq():
    # Comparison data for English language patterns
    return [
        12.7, 9.1, 8.2, 7.5, 7.0, 6.7, 6.3, 6.1, 6.0, 4.3, 
        4.0, 2.8, 2.8, 2.4, 2.4, 2.2, 2.0, 2.0, 1.9, 1.5, 
        1.0, 0.8, 0.2, 0.1, 0.1, 0.1
    ]