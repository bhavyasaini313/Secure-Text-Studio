# 🔒 SecureText Studio: Cryptographic Analysis Dashboard

**SecureText Studio** is a full-stack cybersecurity toolkit designed to demonstrate the core principles of the CIA Triad (Confidentiality, Integrity, and Availability). This application provides a high-end interface for data encryption, integrity verification, and statistical cryptanalysis.

## 🚀 Features

### 1. Confidentiality (Encryption Engines)
* **Caesar Cipher:** Classic symmetric encryption for basic character shifting.
* **Vigenère Cipher:** Polyalphabetic substitution to protect against simple frequency analysis.
* **Brute Force Solver:** Automated logic to attempt all 25 shifts of a Caesar cipher.

### 2. Integrity (Hashing & Verification)
* **SHA-256 Hashing:** Generates unique digital fingerprints for any input data.
* **Integrity Checker:** A real-time comparison tool to verify if data has been tampered with or altered.

### 3. Cryptanalysis (Data Visualization)
* **Frequency Analysis:** Integrated Chart.js dashboard that visualizes letter distribution percentages. 
* **Pattern Recognition:** Helps identifies the "fingerprint" of the English language within encrypted text.

### 4. Utility & Encoding
* **Base64 Engine:** Standardized encoding and decoding for web-safe data representation.
* **Secure Password Generator:** High-entropy authentication key generation using cryptographically secure randoms.

## 🛠️ Tech Stack
* **Backend:** Python (Flask)
* **Frontend:** HTML5, CSS3 (Neon-Dark UI), JavaScript
* **Data Visualization:** Chart.js
* **Libraries:** Hashlib, Collections, Secrets, Base64

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)[Your-Username]/SecureText-Studio.git