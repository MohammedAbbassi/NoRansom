# 🔐 Cryptography Educational Tool

A command-line tool to learn and demonstrate how **hashing**, **symmetric encryption**, and **asymmetric encryption** work.

## Features

- **Hashing** - Generate hashes using MD5, SHA1, SHA256, SHA512, BLAKE2
- **Symmetric Encryption** - Demo of AES-like encryption with shared keys
- **Asymmetric Encryption** - Demo of RSA with hybrid encryption concepts
- **Lock/Unlock Files** - Encrypt and decrypt files with a generated key

## Installation

```bash
# Install rich for beautiful output (optional but recommended)
pip install rich

# Install cryptography for real AES/RSA encryption (optional)
pip install cryptography
```

> **Note**: The tool works without any dependencies! It will use fallback methods (XOR for encryption) to demonstrate concepts.

## Usage

### Interactive Menu
```bash
python crypto_demo.py
```

### Command Line

#### Hashing
```bash
# Hash a string
python crypto_demo.py hash -s "Hello World"

# Hash a file
python crypto_demo.py hash -f input.txt

# Hash with specific algorithm
python crypto_demo.py hash -s "Hello" -a md5
python crypto_demo.py hash -s "Hello" -a sha512
python crypto_demo.py hash -s "Hello" -a blake2b

# Verify a hash
python crypto_demo.py hash -s "Hello" -v --hash <expected_hash>
```

#### Symmetric Encryption Demo
```bash
python crypto_demo.py symm
python crypto_demo.py symm -i "Your secret message"
```

#### Asymmetric Encryption Demo
```bash
python crypto_demo.py asymm
python crypto_demo.py asymm -i "Your secret message"
```

#### Lock/Unlock Files
```bash
# Lock (encrypt) a file - creates .noransom file
python crypto_demo.py lock -f input.txt
# Output: input.txt.noransom
# Key: <hex_key> (SAVE THIS!)

# Unlock (decrypt) using the key
python crypto_demo.py unlock -f input.txt.noransom -k <hex_key>

# With custom output
python crypto_demo.py lock -f file.txt -o secret.noransom
python crypto_demo.py unlock -f secret.noransom -k <key> -o recovered.txt
```

#### Run All Demos
```bash
python crypto_demo.py --all
```

## How It Works

### 1. Hashing
Converts data into a fixed-size string of characters. Used for:
- Password storage
- File integrity verification
- Digital signatures

### 2. Symmetric Encryption
Same key encrypts and decrypts. Like a safe where one key opens and locks it.
- **Algorithm**: AES-256-GCM (or XOR fallback)
- **Use case**: Fast encryption of large data

### 3. Asymmetric Encryption
Public key encrypts, private key decrypts. Like a mailbox:
- Anyone can drop mail (encrypt with public key)
- Only the owner can open it (decrypt with private key)
- **Algorithm**: RSA-2048

### 4. Hybrid Encryption (Real-world)
1. Generate random **AES key** for data encryption
2. Encrypt the **AES key** with recipient's **RSA public key**
3. Send encrypted data + encrypted AES key
4. Recipient uses **RSA private key** to decrypt AES key
5. Recipient uses **AES key** to decrypt data

## File Format

### Locked Files (.noransom)
```
[12 bytes: Nonce/IV][16 bytes: Auth Tag][Rest: Ciphertext]
```

## Requirements

- Python 3.6+
- Optional: `rich` (for beautiful output)
- Optional: `cryptography` (for real AES/RSA)

## License

MIT
