from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad
import os

key = b"1234567890123456"
block = 16

def encrypt(msg):
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.encrypt(pad(msg, block))

def decrypt(ct):
    cipher = AES.new(key, AES.MODE_ECB)
    return unpad(cipher.decrypt(ct), block)


