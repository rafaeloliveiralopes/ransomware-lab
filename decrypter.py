import os
import pyaes

## Abrir o arquivo criptografado
file_name = "original-file.txt.ransomwaretroll"
file = open(file_name, "rb")
file_data = file.read()
file.close()

## Chave para descriptografia
key = b"Aop#Ajk12Rg8QFXn"
aes = pyaes.AESModeOfOperationCTR(key)
decrypt_data = aes.decrypt(file_data)

## Criar o arquivo descriptografado
new_file = "decrypted-file.txt"
new_file = open(f'{new_file}', "wb")
new_file.write(decrypt_data)
new_file.close()
