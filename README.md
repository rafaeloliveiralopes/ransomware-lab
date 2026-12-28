# ransomware-lab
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

Durante a inspeção no **GNU nano 9.3**, o conteúdo de `original-file.txt.ransomwaretroll` exibiu uma sequência de caracteres binários e não legíveis (incluindo símbolos como `♦`, `^Z`, `ñ`, `ø`, `^F`, `¥`, `^H`, `^Q`, `^Y`, `Z2s`, `{?-B>`, `^N`, `^P`, `^E`, `^Co` e trechos como `GaU` e `FP‰%cO-eTh`), confirmando visualmente que o texto original foi substituído por dados cifrados. Após a saída do editor, o terminal retornou ao prompt de comando `$` sem mensagens adicionais.

<img width="1232" height="156" alt="image" src="https://github.com/user-attachments/assets/5029c3a2-f233-458f-a3b2-d0989719df70" />

## Resultado obtido

O experimento de criptografia foi realizado no diretório `~/lab-ransomware`, com o ambiente virtual Python `venv-ransomware` ativo.

O arquivo de teste original continha a frase:

> Este projeto é exclusivametne didático para aatividade prática da formação security specialist da DIO!

<img width="1245" height="172" alt="image" src="https://github.com/user-attachments/assets/2dc49119-a8e2-4055-843f-4b12aa470394" />


Após a execução registrada em **28/12/2026**, a listagem do diretório apresentou:

<img width="727" height="204" alt="image" src="https://github.com/user-attachments/assets/0f0ccb82-db62-4719-82df-851a00392259" />

A evidência do terminal indica que:

- O script terminou sem exibir mensagens de erro.
- O arquivo com a extensão `.ransomwaretroll` foi gerado.
- O arquivo original, `original-file.txt`, não apareceu na listagem subsequente.
- O arquivo resultante foi aberto no editor Nano para inspeção.

A extensão do arquivo e sua presença no diretório, isoladamente, não comprovam a integridade da criptografia ou a possibilidade de recuperar os dados. A validação da descriptografia permanece pendente nesta etapa.

**Escopo:** exercício educacional restrito a arquivos fictícios e descartáveis em ambiente controlado.
