#!/usr/bin/env python3
"""
Cryptography Educational Tool
Learn Symmetric, Asymmetric & Hashing
"""

import os
import sys

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import hashlib
import binascii
import argparse
import time
from pathlib import Path

# Try to use rich, but fall back gracefully on Windows if it fails
RICH_AVAILABLE = False
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.table import Table
    from rich import box
    console = Console()
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

try:
    import cryptography
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False

if CRYPTO_AVAILABLE:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import rsa, padding
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.backends import default_backend


def print_banner():
    if RICH_AVAILABLE:
        try:
            console.print("[bold cyan]  ███▄    █  ▒█████   ██▀███   ▄▄▄       ███▄    █   ██████  ▒█████   ███▄ ▄███▓[/bold cyan]")
            console.print("[bold cyan]  ██ ▀█   █ ▒██▒  ██▒▓██ ▒ ██▒▒████▄     ██ ▀█   █ ▒██    ▒ ▒██▒  ██▒▓██▒▀█▀ ██▒[/bold cyan]")
            console.print("[bold cyan] ▓██  ▀█ ██▒▒██░  ██▒▓██ ░▄█ ▒▒██  ▀█▄  ▓██  ▀█ ██▒░ ▓██▄   ▒██░  ██▒▓██    ▓██░[/bold cyan]")
            console.print("[bold cyan] ▓██▒  ▐▌██▒▒██   ██░▒██▀▀█▄  ░██▄▄▄▄██ ▓██▒  ▐▌██▒  ▒   ██▒▒██   ██░▒██    ▒██ [/bold cyan]")
            console.print("[bold cyan] ▒██░   ▓██░░ ████▓▒░░██▓ ▒██▒ ▓█   ▓██▒▒██░   ▓██░▒██████▒▒░ ████▓▒░▒██▒   ░██▒[/bold cyan]")
            console.print("[bold cyan]░ ▒░   ▒ ▒ ░ ▒░▒░▒░ ░ ▒▓ ░▒▓░ ▒▒   ▓▒█░░ ▒░   ▒ ▒ ▒ ▒▓▒ ▒ ░░ ▒░▒░▒░ ░ ▒░   ░  ░[/bold cyan]")
            console.print("[bold cyan]░ ░░   ░ ▒░  ░ ▒ ▒░   ░▒ ░ ▒░  ▒   ▒▒ ░░ ░░   ░ ▒░░ ░▒  ░ ░  ░ ▒ ▒░ ░  ░      ░[/bold cyan]")
            console.print("[bold cyan]   ░   ░ ░ ░ ░ ░ ▒    ░░   ░   ░   ▒      ░   ░ ░ ░  ░  ░  ░ ░ ░ ▒  ░      ░   [/bold cyan]")
            console.print("[bold cyan]         ░     ░ ░     ░           ░  ░         ░       ░      ░ ░         ░   [/bold cyan]")
        except:
            console.print("[bold cyan]CRYPTOGRAPHY EDUCATIONAL TOOL[/bold cyan]")
        console.print("[dim]  • Symmetric Encryption  •  Asymmetric Encryption  •  Hashing  •[/dim]\n")
    else:
        print("=" * 60)
        print("CRYPTOGRAPHY EDUCATIONAL TOOL")
        print("Learn Symmetric, Asymmetric & Hashing")
        print("=" * 60)


def print_step(step_num, title, status="running"):
    if RICH_AVAILABLE:
        icons = {"running": "⟳", "success": "✓", "error": "✗", "info": "ℹ"}
        colors = {"running": "yellow", "success": "green", "error": "red", "info": "blue"}
        console.print(f"  [{colors.get(status, 'white')}]{icons.get(status, '')}[/] [bold]Step {step_num}:[/] {title}")
    else:
        print(f"  Step {step_num}: {title}")


def print_key_value(key, value):
    if RICH_AVAILABLE:
        console.print(f"  [cyan]▸[/] [bold]{key}:[/] [white]{value}[/]")
    else:
        print(f"  {key}: {value}")


def print_data_block(label, data):
    if RICH_AVAILABLE:
        console.print(f"  [magenta]▸[/] [bold]{label}:[/]")
        for i in range(0, len(data), 64):
            console.print(f"    [yellow]{data[i:i+64]}[/]")
    else:
        print(f"  {label}: {data}")


def print_separator():
    if RICH_AVAILABLE:
        console.print("[dim]" + "─" * 60 + "[/]")
    else:
        print("-" * 60)


def print_success_box(message):
    if RICH_AVAILABLE:
        console.print(Panel(f"[green bold]{message}[/]", box=box.ROUNDED, style="green"))
    else:
        print(f"SUCCESS: {message}")


class HashTool:
    ALGORITHMS = {
        'md5': hashlib.md5,
        'sha1': hashlib.sha1,
        'sha256': hashlib.sha256,
        'sha512': hashlib.sha512,
        'blake2b': hashlib.blake2b,
        'blake2s': hashlib.blake2s
    }
    
    @staticmethod
    def hash_data(data: bytes, algorithm: str = 'sha256') -> str:
        if algorithm.lower() not in HashTool.ALGORITHMS:
            raise ValueError(f"Unsupported: {algorithm}")
        
        if algorithm.lower() == 'md5':
            hasher = hashlib.new('md5')
        else:
            hasher = HashTool.ALGORITHMS[algorithm.lower()]()
        
        hasher.update(data)
        return hasher.hexdigest()
    
    @classmethod
    def verify_hash(cls, data: bytes, expected_hash: str, algorithm: str = 'sha256') -> bool:
        return cls.hash_data(data, algorithm).lower() == expected_hash.lower()


class SymmetricTool:
    @staticmethod
    def generate_key(key_size: int = 256) -> bytes:
        if not CRYPTO_AVAILABLE:
            return os.urandom(32)
        return os.urandom(key_size // 8)
    
    @staticmethod
    def encrypt(key: bytes, plaintext: bytes):
        if not CRYPTO_AVAILABLE:
            return SymmetricTool._xor_encrypt(key, plaintext)
        
        nonce = os.urandom(12)
        cipher = Cipher(algorithms.AES(key), modes.GCM(nonce), backend=default_backend())
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(plaintext) + encryptor.finalize()
        return nonce, ciphertext, encryptor.tag
    
    @staticmethod
    def decrypt(key: bytes, nonce, ciphertext, tag) -> bytes:
        if not CRYPTO_AVAILABLE:
            return SymmetricTool._xor_decrypt(key, ciphertext)
        
        cipher = Cipher(algorithms.AES(key), modes.GCM(nonce, tag), backend=default_backend())
        decryptor = cipher.decryptor()
        return decryptor.update(ciphertext) + decryptor.finalize()
    
    @staticmethod
    def _xor_encrypt(key: bytes, data: bytes):
        key_len = len(key)
        ciphertext = bytes([data[i] ^ key[i % key_len] for i in range(len(data))])
        return b'nonce_fallback', ciphertext, b'tag_fallback'
    
    @staticmethod
    def _xor_decrypt(key: bytes, ciphertext: bytes) -> bytes:
        key_len = len(key)
        return bytes([ciphertext[i] ^ key[i % key_len] for i in range(len(ciphertext))])
    
    @staticmethod
    def encrypt_file(key: bytes, input_file: str, output_file: str = None) -> str:
        """Encrypt a file and save with .noransom extension"""
        with open(input_file, 'rb') as f:
            plaintext = f.read()
        
        nonce, ciphertext, tag = SymmetricTool.encrypt(key, plaintext)
        
        if output_file is None:
            output_file = input_file + ".noransom"
        
        # Format: nonce(12) + tag(16) + ciphertext
        with open(output_file, 'wb') as f:
            f.write(nonce + tag + ciphertext)
        
        return output_file
    
    @staticmethod
    def decrypt_file(key: bytes, input_file: str, output_file: str = None) -> str:
        """Decrypt a .noransom file"""
        with open(input_file, 'rb') as f:
            data = f.read()
        
        nonce = data[:12]
        tag = data[12:28]
        ciphertext = data[28:]
        
        plaintext = SymmetricTool.decrypt(key, nonce, ciphertext, tag)
        
        if output_file is None:
            # Generate output filename: filename.noransom -> filename_unlocked.txt
            if input_file.endswith('.noransom'):
                # Remove .noransom (9 chars) and add _unlocked
                base_name = input_file[:-9]  # Remove .noransom -> "file.txt" or "filename"
                # Find the last dot to split name and extension
                if '.' in base_name:
                    # has extension: file.txt -> file_unlocked.txt
                    last_dot = base_name.rfind('.')
                    name = base_name[:last_dot]  # "file"
                    ext = base_name[last_dot:]   # ".txt"
                    output_file = name + "_unlocked" + ext  # "file_unlocked.txt"
                else:
                    # no extension: filename -> filename_unlocked
                    output_file = base_name + "_unlocked"
            else:
                output_file = input_file + ".decrypted"
        
        with open(output_file, 'wb') as f:
            f.write(plaintext)
        
        return output_file


class AsymmetricTool:
    @staticmethod
    def generate_keypair(key_size: int = 2048):
        if not CRYPTO_AVAILABLE:
            return None, None
        
        private_key = rsa.generate_private_key(
            public_exponent=65537, key_size=key_size, backend=default_backend()
        )
        return private_key, private_key.public_key()
    
    @staticmethod
    def encrypt(public_key, data: bytes) -> bytes:
        return public_key.encrypt(
            data,
            padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
        )
    
    @staticmethod
    def decrypt(private_key, ciphertext: bytes) -> bytes:
        return private_key.decrypt(
            ciphertext,
            padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
        )


def demo_hashing(args, show_banner=True):
    if show_banner:
        print_banner()
    
    if RICH_AVAILABLE:
        console.print("\n[bold cyan]▓▓▓ HASHING DEMONSTRATION ▓▓▓[/]\n")
    else:
        print("\n=== HASHING DEMONSTRATION ===\n")
    
    if args.string:
        data = args.string.encode('utf-8')
    elif args.file:
        if not os.path.exists(args.file):
            console.print(f"[red]✗ File not found: {args.file}[/red]")
            return
        with open(args.file, 'rb') as f:
            data = f.read()
    else:
        data = b"Hello World!"
    
    print_key_value("Input Data", repr(data)[:50] + "...")
    print_separator()
    
    algorithms = args.algorithm.split(',') if ',' in args.algorithm else [args.algorithm]
    
    for algo in algorithms:
        algo = algo.strip().lower()
        if algo not in HashTool.ALGORITHMS and algo != 'md5':
            continue
        
        hash_result = HashTool.hash_data(data, algo)
        print_key_value(f"{algo.upper()} Hash", hash_result)
        
        if getattr(args, 'verify', False) and getattr(args, 'hash', None):
            is_valid = HashTool.verify_hash(data, args.hash, algo)
            if is_valid:
                print_success_box(f"✓ {algo.upper()} Hash Matches Expected!")
            else:
                if RICH_AVAILABLE:
                    console.print(f"  [red]✗ {algo.upper()} Hash does NOT match expected[/red]")
                else:
                    print(f"  ✗ {algo.upper()} Hash does NOT match expected")
    
    print_separator()
    if RICH_AVAILABLE:
        console.print("\n[green]✓ Hashing complete![/green]")
    else:
        print("\n✓ Hashing complete!")


def demo_symmetric(args, show_banner=True):
    if show_banner:
        print_banner()
    
    if RICH_AVAILABLE:
        console.print("\n[bold cyan]▓▓▓ SYMMETRIC ENCRYPTION DEMONSTRATION ▓▓▓[/]\n")
    else:
        print("\n=== SYMMETRIC ENCRYPTION DEMONSTRATION ===\n")
    
    print_step(1, "Generating Key")
    key = SymmetricTool.generate_key(args.key_size if hasattr(args, 'key_size') else 256)
    print_key_value("Algorithm", "AES-256-GCM" if CRYPTO_AVAILABLE else "XOR Cipher (Educational)")
    print_key_value("Key (Hex)", binascii.hexlify(key).decode())
    print_separator()
    
    print_step(2, "Encryption")
    plaintext = args.input.encode('utf-8') if getattr(args, 'input', None) else b"Hello World!"
    print_key_value("Plaintext", repr(plaintext))
    
    nonce, ciphertext, tag = SymmetricTool.encrypt(key, plaintext)
    
    print_key_value("Nonce", binascii.hexlify(nonce).decode())
    print_data_block("Ciphertext", binascii.hexlify(ciphertext).decode())
    print_key_value("Auth Tag", binascii.hexlify(tag).decode())
    print_separator()
    
    print_step(3, "Decryption")
    decrypted = SymmetricTool.decrypt(key, nonce, ciphertext, tag)
    print_key_value("Decrypted", repr(decrypted))
    print_separator()
    
    if plaintext == decrypted:
        print_success_box("✓ VERIFICATION SUCCESSFUL")
        if not CRYPTO_AVAILABLE:
            if RICH_AVAILABLE:
                console.print("\n[yellow]⚠ Note: Using XOR cipher fallback (not secure)[/yellow]")
            else:
                print("\n⚠ Note: Using XOR cipher fallback (not secure)")
    else:
        if RICH_AVAILABLE:
            console.print("\n[red]✗ Decryption failed![/red]")
        else:
            print("\n✗ Decryption failed!")


def demo_asymmetric(args, show_banner=True):
    if show_banner:
        print_banner()
    
    if RICH_AVAILABLE:
        console.print("\n[bold cyan]▓▓▓ ASYMMETRIC ENCRYPTION DEMONSTRATION ▓▓▓[/]\n")
    else:
        print("\n=== ASYMMETRIC ENCRYPTION DEMONSTRATION ===\n")
    
    if not CRYPTO_AVAILABLE:
        if RICH_AVAILABLE:
            console.print("[yellow]⚠ cryptography library not installed[/yellow]")
            console.print("[dim]   Run: pip install cryptography[/dim]\n")
        else:
            print("⚠ cryptography library not installed")
            print("   Run: pip install cryptography\n")
        print_separator()
        
        if RICH_AVAILABLE:
            console.print("[bold]How Hybrid Encryption Works:[/bold]\n")
        else:
            print("How Hybrid Encryption Works:\n")
        
        steps = [
            ("1. Key Generation", "Generate RSA-2048 key pair (public & private)"),
            ("2. Session Key", "Generate random AES-256 session key"),
            ("3. Encrypt Key", "Encrypt AES key with RSA public key"),
            ("4. Encrypt Data", "Encrypt data with AES session key"),
            ("5. Decrypt Key", "Decrypt AES key with RSA private key"),
            ("6. Decrypt Data", "Decrypt data with recovered AES key")
        ]
        
        for title, desc in steps:
            if RICH_AVAILABLE:
                console.print(f"  [cyan]▸[/] [bold]{title}[/]")
                console.print(f"    [dim]{desc}[/]\n")
            else:
                print(f"  {title}")
                print(f"    {desc}\n")
        
        print_separator()
        
        print_step(1, "Simulated Key Exchange", "running")
        aes_key = os.urandom(32)
        print_key_value("Session Key", binascii.hexlify(aes_key).decode())
        
        simulated_encrypted = bytes([aes_key[i] ^ 0xFF for i in range(len(aes_key))])
        print_key_value("Encrypted Key", binascii.hexlify(simulated_encrypted).decode())
        
        decrypted_aes_key = bytes([simulated_encrypted[i] ^ 0xFF for i in range(len(simulated_encrypted))])
        print_key_value("Decrypted Key", binascii.hexlify(decrypted_aes_key).decode())
        
        print_separator()
        if RICH_AVAILABLE:
            console.print("\n[green]✓ Key exchange concept verified![/green]")
        else:
            print("\n✓ Key exchange concept verified!")
        return
    
    print_step(1, "Generating RSA Key Pair", "running")
    priv_key, pub_key = AsymmetricTool.generate_keypair(2048)
    print_key_value("Algorithm", "RSA-2048 with OAEP padding")
    print_key_value("Status", "Generated")
    print_separator()
    
    print_step(2, "Generating Session Key", "running")
    aes_key = SymmetricTool.generate_key(256)
    print_key_value("Algorithm", "AES-256")
    print_key_value("Key", binascii.hexlify(aes_key).decode())
    print_separator()
    
    print_step(3, "Encrypting Session Key with RSA", "running")
    encrypted_aes_key = AsymmetricTool.encrypt(pub_key, aes_key)
    print_data_block("Encrypted Key", binascii.hexlify(encrypted_aes_key).decode())
    print_separator()
    
    print_step(4, "Decrypting Session Key with RSA", "running")
    decrypted_aes_key = AsymmetricTool.decrypt(priv_key, encrypted_aes_key)
    print_key_value("Decrypted Key", binascii.hexlify(decrypted_aes_key).decode())
    print_separator()
    
    print_step(5, "Encrypting Data with AES", "running")
    plaintext = args.input.encode('utf-8') if getattr(args, 'input', None) else b"Secret Message!"
    print_key_value("Plaintext", repr(plaintext))
    
    nonce, ciphertext, tag = SymmetricTool.encrypt(aes_key, plaintext)
    print_data_block("Ciphertext", binascii.hexlify(ciphertext).decode())
    print_separator()
    
    print_step(6, "Decrypting Data with AES", "running")
    decrypted_data = SymmetricTool.decrypt(decrypted_aes_key, nonce, ciphertext, tag)
    print_key_value("Decrypted", repr(decrypted_data))
    print_separator()
    
    if plaintext == decrypted_data:
        print_success_box("✓ HYBRID ENCRYPTION VERIFICATION SUCCESSFUL!")
    else:
        if RICH_AVAILABLE:
            console.print("\n[red]✗ Decryption failed![/red]")
        else:
            print("\n✗ Decryption failed!")


def interactive_menu():
    while True:
        print_banner()
        
        if RICH_AVAILABLE:
            table = Table(box=box.ROUNDED, show_header=False)
            table.add_column("Option", style="cyan", width=4)
            table.add_column("Description", style="white")
            
            table.add_row("1", "Hashing Demo")
            table.add_row("2", "Symmetric Encryption Demo")
            table.add_row("3", "Asymmetric Encryption Demo")
            table.add_row("4", "Lock a File")
            table.add_row("5", "Unlock a File")
            table.add_row("6", "Run All Demos")
            table.add_row("7", "Exit")
            
            console.print(table)
            console.print()
            choice = console.input("[cyan]>>> Select an option (1-7): [/cyan]")
        else:
            print("1. Hashing Demo")
            print("2. Symmetric Encryption Demo")
            print("3. Asymmetric Encryption Demo")
            print("4. Lock a File")
            print("5. Unlock a File")
            print("6. Run All Demos")
            print("7. Exit")
            print()
            choice = input(">>> Select an option (1-7): ").strip()
        
        if choice == '1':
            print()
            demo_hashing(argparse.Namespace(string='Hello World!', file=None, algorithm='sha256', verify=False, hash=None))
            input("\nPress Enter to continue...")
        elif choice == '2':
            print()
            demo_symmetric(argparse.Namespace(key_size=256, input='Hello World!', encrypt=False, decrypt=False, file=None, key=None, output=None))
            input("\nPress Enter to continue...")
        elif choice == '3':
            print()
            demo_asymmetric(argparse.Namespace(key_size=2048, input='Hello World!', generate_keys=False, encrypt=False, decrypt=False, file=None, public_key=None, private_key=None, output=None))
            input("\nPress Enter to continue...")
        elif choice == '4':
            print()
            print("Available files:")
            print("-" * 40)
            files = [f for f in os.listdir('.') if os.path.isfile(f)]
            for f in files:
                print(f"  {f}")
            print("-" * 40)
            file_to_lock = input("Enter file to lock: ").strip().strip('"')
            do_lock(argparse.Namespace(file=file_to_lock, output=None, key=None))
            input("\nPress Enter to continue...")
        elif choice == '5':
            print()
            print("Available .noransom files:")
            print("-" * 40)
            noransom_files = [f for f in os.listdir('.') if f.endswith('.noransom')]
            for f in noransom_files:
                print(f"  {f}")
            if not noransom_files:
                print("  (No .noransom files found)")
            print("-" * 40)
            file_to_unlock = input("Enter file to unlock: ").strip().strip('"')
            key_input = input("Enter decryption key: ").strip()
            do_unlock(argparse.Namespace(file=file_to_unlock, output=None, key=key_input))
            input("\nPress Enter to continue...")
        elif choice == '6':
            print()
            demo_hashing(argparse.Namespace(string='Hello World!', file=None, algorithm='sha256', verify=False, hash=None), show_banner=False)
            print()
            demo_symmetric(argparse.Namespace(key_size=256, input='Hello World!', encrypt=False, decrypt=False, file=None, key=None, output=None), show_banner=False)
            print()
            demo_asymmetric(argparse.Namespace(key_size=2048, input='Hello World!', generate_keys=False, encrypt=False, decrypt=False, file=None, public_key=None, private_key=None, output=None), show_banner=False)
            input("\nPress Enter to continue...")
        elif choice == '7':
            if RICH_AVAILABLE:
                console.print("\n[cyan bold]Thank you for using Crypto Tool![/cyan bold]\n")
            else:
                print("\nThank you for using Crypto Tool!\n")
            break
        else:
            if RICH_AVAILABLE:
                console.print("\n[red]Invalid option. Please try again.[/red]")
            else:
                print("\nInvalid option. Please try again.")
            time.sleep(1)


def do_lock(args):
    print_banner()
    
    if RICH_AVAILABLE:
        console.print("\n[bold cyan]▓▓▓ LOCK FILE (ENCRYPT) ▓▓▓[/]\n")
    else:
        print("\n=== LOCK FILE (ENCRYPT) ===\n")
    
    # Check if file exists
    if not os.path.exists(args.file):
        if RICH_AVAILABLE:
            console.print(f"[red]✗ File not found: {args.file}[/red]")
        else:
            print(f"✗ File not found: {args.file}")
        return
    
    # Generate or use provided key
    if args.key:
        try:
            key = binascii.unhexlify(args.key)
        except:
            if RICH_AVAILABLE:
                console.print("[red]✗ Invalid key format. Must be hex.[/red]")
            else:
                print("✗ Invalid key format. Must be hex.")
            return
    else:
        key = SymmetricTool.generate_key(256)
    
    # Encrypt the file
    try:
        output_file = SymmetricTool.encrypt_file(key, args.file, args.output)
        
        if RICH_AVAILABLE:
            console.print(f"[green]✓ File locked successfully![/green]")
            print_key_value("Input", args.file)
            print_key_value("Output", output_file)
            print_key_value("Key (SAVE THIS!)", binascii.hexlify(key).decode())
            console.print("\n[yellow]⚠ IMPORTANT: Save this key! You need it to unlock the file.[/yellow]")
        else:
            print(f"✓ File locked successfully!")
            print(f"Input: {args.file}")
            print(f"Output: {output_file}")
            print(f"Key (SAVE THIS!): {binascii.hexlify(key).decode()}")
    except Exception as e:
        if RICH_AVAILABLE:
            console.print(f"[red]✗ Error: {e}[/red]")
        else:
            print(f"✗ Error: {e}")


def do_unlock(args):
    print_banner()
    
    if RICH_AVAILABLE:
        console.print("\n[bold cyan]▓▓▓ UNLOCK FILE (DECRYPT) ▓▓▓[/]\n")
    else:
        print("\n=== UNLOCK FILE (DECRYPT) ===\n")
    
    # Check if file exists
    if not os.path.exists(args.file):
        if RICH_AVAILABLE:
            console.print(f"[red]✗ File not found: {args.file}[/red]")
        else:
            print(f"✗ File not found: {args.file}")
        return
    
    # Validate key
    try:
        key = binascii.unhexlify(args.key)
    except:
        if RICH_AVAILABLE:
            console.print("[red]✗ Invalid key format. Must be hex.[/red]")
        else:
            print("✗ Invalid key format. Must be hex.")
        return
    
    # Decrypt the file
    try:
        output_file = SymmetricTool.decrypt_file(key, args.file, args.output)
        
        if RICH_AVAILABLE:
            console.print(f"[green]✓ File unlocked successfully![/green]")
            print_key_value("Input", args.file)
            print_key_value("Output", output_file)
            print_separator()
            console.print("[bold]Decrypted Content:[/bold]")
            # Try to read as text, otherwise show hex
            try:
                with open(output_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                console.print(f"[white]{content}[/white]")
            except:
                with open(output_file, 'rb') as f:
                    content = f.read()
                console.print(f"[yellow]{binascii.hexlify(content).decode()}[/yellow]")
        else:
            print(f"✓ File unlocked successfully!")
            print(f"Input: {args.file}")
            print(f"Output: {output_file}")
            print("-" * 40)
            print("Decrypted Content:")
            try:
                with open(output_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                print(content)
            except:
                with open(output_file, 'rb') as f:
                    content = f.read()
                print(binascii.hexlify(content).decode())
    except Exception as e:
        if RICH_AVAILABLE:
            console.print(f"[red]✗ Decryption failed! Wrong key or corrupted file.[/red]")
        else:
            print(f"✗ Decryption failed! Wrong key or corrupted file.")


def main():
    parser = argparse.ArgumentParser(
        description='Cryptography Educational Tool - Learn encryption concepts',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('--all', action='store_true', help='Run all demos')
    parser.add_argument('--menu', '-m', action='store_true', help='Show interactive menu')
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    hash_parser = subparsers.add_parser('hash', help='Hashing demonstration')
    hash_parser.add_argument('-s', '--string', help='String to hash')
    hash_parser.add_argument('-f', '--file', help='File to hash')
    hash_parser.add_argument('-a', '--algorithm', default='sha256', help='Hash algorithm')
    hash_parser.add_argument('-v', '--verify', action='store_true', help='Verify hash')
    hash_parser.add_argument('--hash', help='Expected hash for verification')
    
    symm_parser = subparsers.add_parser('symm', help='Symmetric encryption demo')
    symm_parser.add_argument('--key-size', type=int, default=256, choices=[128, 192, 256])
    symm_parser.add_argument('-i', '--input', help='Input string')
    
    asymm_parser = subparsers.add_parser('asymm', help='Asymmetric encryption demo')
    asymm_parser.add_argument('--key-size', type=int, default=2048)
    asymm_parser.add_argument('-i', '--input', help='Input string')
    
    # Lock command - encrypt a file
    lock_parser = subparsers.add_parser('lock', help='Lock/encrypt a file')
    lock_parser.add_argument('-f', '--file', required=True, help='File to lock')
    lock_parser.add_argument('-o', '--output', help='Output file (default: file.noransom)')
    lock_parser.add_argument('-k', '--key', help='Encryption key (hex). If not provided, a new key will be generated')
    
    # Unlock command - decrypt a file
    unlock_parser = subparsers.add_parser('unlock', help='Unlock/decrypt a file')
    unlock_parser.add_argument('-f', '--file', required=True, help='File to unlock (.noransom)')
    unlock_parser.add_argument('-o', '--output', help='Output file (default: original filename)')
    unlock_parser.add_argument('-k', '--key', required=True, help='Decryption key (hex)')
    
    args = parser.parse_args()
    
    if '-h' in sys.argv or '--help' in sys.argv:
        print_banner()
        parser.print_help()
        return
    
    if args.all:
        print_banner()
        if RICH_AVAILABLE:
            console.print("\n[bold cyan]▓▓▓ RUNNING ALL DEMOS ▓▓▓[/]\n")
        else:
            print("\n=== RUNNING ALL DEMOS ===\n")
        demo_hashing(argparse.Namespace(string='Hello World!', file=None, algorithm='sha256', verify=False, hash=None), show_banner=False)
        print()
        demo_symmetric(argparse.Namespace(key_size=256, input='Hello World!', encrypt=False, decrypt=False, file=None, key=None, output=None), show_banner=False)
        print()
        demo_asymmetric(argparse.Namespace(key_size=2048, input='Hello World!', generate_keys=False, encrypt=False, decrypt=False, file=None, public_key=None, private_key=None, output=None), show_banner=False)
        return
    
    if not args.command:
        interactive_menu()
        return
    
    if args.menu:
        interactive_menu()
        return
    
    if args.command == 'hash':
        demo_hashing(args)
    elif args.command == 'symm':
        demo_symmetric(args)
    elif args.command == 'asymm':
        demo_asymmetric(args)
    elif args.command == 'lock':
        do_lock(args)
    elif args.command == 'unlock':
        do_unlock(args)


if __name__ == "__main__":
    main()
