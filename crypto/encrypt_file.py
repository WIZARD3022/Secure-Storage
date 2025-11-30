
import hashlib, sys, os
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def encrypt_file(path):
    key = os.environ.get("AES_KEY", "1234567890123456").encode()
    cipher = AES.new(key, AES.MODE_EAX)
    data = open(path,'rb').read()
    ciphertext, tag = cipher.encrypt_and_digest(data)
    open(path+'.enc','wb').write(cipher.nonce + tag + ciphertext)
    print(hashlib.sha256(data).hexdigest())

if __name__ == "__main__":
    encrypt_file(sys.argv[1])
