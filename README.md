# Password Hash Generator

A simple command-line interface (CLI) tool written in Python to generate secure cryptographic password hashes using industry-standard hashing algorithms.

## Supported Algorithms

1. **Argon2** (`argon2id`) – Modern memory-hard password hashing algorithm.
2. **bcrypt** – Adaptive password hashing function with configurable cost factor (`4` - `20`).
3. **scrypt** – Memory-hard key derivation function with configurable cost factor (`10` - `20` as `2^n`) and automatic 16-byte random salt.
4. **PBKDF2-HMAC-SHA512** – Key derivation function with configurable iteration count (`100000` - `600000`) and automatic 16-byte random salt.

## Prerequisites

- Python 3.8 or higher
- `pip` (Python package installer)

## Installation Step-by-Step

1. **Clone the repository**
   ```bash
   git clone https://github.com/zen-Hikari/Password-Generator.git
   cd Password-Generator
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the script from your terminal:
   ```bash
   python main.py
   ```

2. Choose a hashing algorithm by entering the corresponding number (`1`, `2`, `3`, or `4`).

3. Enter the password you want to hash.

4. If prompted, enter the cost factor or iteration count within the allowed range:
   - **Argon2:** Uses recommended default parameters automatically.
   - **bcrypt:** Enter a cost factor between `4` and `20` (recommended: `12`).
   - **scrypt:** Enter a cost factor between `10` and `20` (recommended: `14` - `17`).
   - **PBKDF2:** Enter an iteration count between `100000` and `600000` (recommended: `600000`).

## Example Output

```text
Enter Your hash algorithm [1]Argon2 [2]bcrypt [3]scrypt [4]PBKDF2: 2
Input Your Password: mysecretpassword
enter cost factor (ensure the cost factor is in the range of 4-20): 12

Your bcrypt hash:  $2b$12$SmJxLgaj9aAqxdFOKhlBeeeYdBS/fRXaAo5ayg36DDBTQ0TfacYky
```

## Security Notes

- Every hash generated uses a cryptographically secure random salt (`os.urandom(16)` or library built-in salt generation).
- For **scrypt** and **PBKDF2**, make sure to store both the generated salt and the hash if you plan to verify passwords later.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
