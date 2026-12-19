# PassShield — Password Strength Analyzer & Generator

**Milestone 8 Capstone Project** | Lenovo LEAP 120-Hour AICTE Cybersecurity & Ethical Hacking Internship  
**Author:** Shravani Mane (Vani)  
**GitHub:** https://github.com/Vani691/PassShield

## 1. Problem Statement
Many users are unaware of how to create strong, unpredictable passwords—frequently relying on short lengths, dictionary words, or simple keyboard patterns. This leaves personal, academic, and enterprise accounts vulnerable to brute-force and credential-stuffing attacks.

## 2. Project Objective
To build a privacy-first web application that evaluates password strength in real time, quantifies brute-force resistance using information entropy, flags weak patterns, and generates cryptographically secure passwords locally without storing or logging user input.

## 3. Solution Description
PassShield combines a **Python Flask** backend with a responsive dark-mode web interface:
- **Entropy & Crack-Time Estimator:** Calculates Shannon-style character-pool entropy (`L * log2(N)`) and estimates offline GPU brute-force crack time.
- **Pattern & Hygiene Checks:** Flags common breached/dictionary substrings (`password`, `123456`, `qwerty`) and repeated character triples.
- **CSPRNG Generator:** Uses Python's built-in `secrets` module to generate unpredictable 12–32 character passwords.
- **Zero-Storage Privacy:** All analysis runs locally; no passwords are saved, logged, or sent to third parties.

## 4. Tech Stack
- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)
- **Security Primitives:** `secrets` (CSPRNG), `math` (entropy), `re` (pattern validation)

## 5. Run Locally
```bash
git clone https://github.com/Vani691/PassShield.git
cd PassShield
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` in your browser.

## 6. Future Scope
- Offline k-anonymity breach check against Have I Been Pwned (HIBP) API
- Passphrase (diceware) generator mode
- Browser extension integration for signup forms
- Exportable anonymized security audit report
