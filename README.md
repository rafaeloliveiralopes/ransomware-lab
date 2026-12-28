# ransomware-analysis-lab
Projeto educacional desenvolvido em Python para compreender, na prática, os processos de criptografia e descriptografia de arquivos, simulando o funcionamento de um ransomware em ambiente controlado.

## Comandos utilizados

Os comandos abaixo registram as atividades realizadas durante o exercício didático em uma máquina virtual Kali Linux isolada, com arquivos descartáveis.

| Comando | Finalidade |
| --- | --- |
| `python3 --version` | Identificar a versão do interpretador Python. |
| `python3 -m pip --version` | Verificar a disponibilidade do gerenciador de pacotes. |
| `python3 -m pip show pyaes` | Verificar a disponibilidade da dependência no ambiente Python. |
| `python3 -m py_compile encrypter.py` | Verificar a sintaxe do script sem executar suas instruções. |
| `python3 encrypter.py` | Execução registrada do script de criptografia no laboratório. |
| `ls` | Listar os arquivos presentes no diretório após o experimento. |
| `nano original-file.txt.ransomwaretroll` | Abrir o arquivo resultante para inspeção. |

## Resultado obtido

O experimento de criptografia foi realizado no diretório `~/lab-ransomware`, com o ambiente virtual Python `venv-ransomware` ativo.

O arquivo de teste original continha a frase:

> Este arquivo pode ser lido por qualquer pessoa.

Após a execução registrada em **28/12/2026**, a listagem do diretório apresentou:

```text
encrypter.py
original-file.txt.ransomwaretroll
```

A evidência do terminal indica que:

- O script terminou sem exibir mensagens de erro.
- O arquivo com a extensão `.ransomwaretroll` foi gerado.
- O arquivo original, `original-file.txt`, não apareceu na listagem subsequente.
- O arquivo resultante foi aberto no editor Nano para inspeção.

A extensão do arquivo e sua presença no diretório, isoladamente, não comprovam a integridade da criptografia ou a possibilidade de recuperar os dados. A validação da descriptografia permanece pendente nesta etapa.

**Escopo:** exercício educacional restrito a arquivos fictícios e descartáveis em ambiente controlado.
