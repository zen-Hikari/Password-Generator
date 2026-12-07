import bcrypt
import sys
import os
import hashlib
from argon2 import PasswordHasher

def bcrypt_hash(pw, cost):
    #check if the cost factor exceeds the maximum limit
    if not 4 <= cost <= 20:
        raise ValueError("\nCost must be between 4 and 20")
        
    password_byte = pw.encode('utf-8')
    #check if the password length exceeds 72 bytes
    if len(password_byte) > 72:
        raise ValueError("\nPassword exceeds bcrypt 72-byte limit")
        
    #generate salt
    salt = bcrypt.gensalt(rounds=cost)
    #hash password
    hashed = bcrypt.hashpw(password_byte, salt)
    print("\nYour bcrypt hash: ", hashed.decode())

def argon2_hash(pw):
    #generate hasher
    ph = PasswordHasher()
    #hash password
    hashed = ph.hash(pw)
    print("\nYour Argon2 hash: ", hashed)
    
def scrypt_hash(pw, cost_factor):
    # Change cost_factor to power of 2 (eg input 14 -> n = 16384)
    n = 2 ** cost_factor
    r, p = 8, 1
    # Automatically generate a standard random salt (16 bytes)
    salt = os.urandom(16)
    # Calculate memory usage to avoid hitting the default 32 MB limit
    memori = 128 * n * r * p
    hashed = hashlib.scrypt(pw.encode("utf-8"),salt=salt,n=n,r=r,p=p,maxmem=memori * 2)
    print("\nSalt (hex): ", salt.hex())
    print("Your scrypt hash: ", hashed.hex())
    
def pbkdf2_hmac_hash(pw, iteration):
    salt = os.urandom(16)
    hashed = hashlib.pbkdf2_hmac('sha512', pw.encode('utf-8'), salt, iteration, dklen=None)
    print("\nYour PBKDF2 hash: ", hashed.hex())

try:
    choice_hash = int(input("Enter Your hash algorithm [1]Argon2 [2]bcrypt [3]scrypt [4]PBKDF2: "))
    password = input("Input Your Password: ")
    if not password:
        raise ValueError("cannot hash empty text")

    
    if choice_hash == 1:
        argon2_hash(password)
        
    elif choice_hash == 2:
        cost_input = input("enter cost factor (ensure the cost factor is in the range of 4-20): ")
        if not cost_input.isdigit():
            raise ValueError("Cost factor must be a valid number")
        
        cost_factor = int(cost_input)
        bcrypt_hash(password, cost_factor)
        
    elif choice_hash == 3:
        cost_input = input("enter cost factor (10 - 20): ")
        #validasi input cost
        if not cost_input.isdigit():
                    raise ValueError("Cost factor must be a valid number")
                
        cost_factor = int(cost_input)
        
        if not (10 <= cost_factor <= 20):
            raise ValueError("Cost factor must be between 10 and 20")
        scrypt_hash(password, cost_factor)
    elif choice_hash == 4:
        iteration_input = input("Enter Your iterations(cost factor) 100000 - 600000: ")
        if not iteration_input.isdigit():
            raise ValueError("Cost factor must be a valid number")
        
        iterations_int = int(iteration_input)
        
        if not (100000 <= iterations_int <= 600000):
            raise ValueError("Cost factor must be range 100000 - 600000")
        
        pbkdf2_hmac_hash(password, iterations_int)
        
    else:
        raise ValueError("see the options")
        
except ValueError as e:
    print(f"\n[-]error: {e}")
    sys.exit(1)