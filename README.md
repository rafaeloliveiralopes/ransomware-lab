# Ransomware Lab

Laboratório educacional desenvolvido durante a formação **Security Specialist da DIO** para estudar o impacto da criptografia de arquivos na disponibilidade dos dados e o processo de recuperação por descriptografia.

## Ambiente e escopo

- Python 3 e biblioteca `pyaes`.
- Máquina virtual Kali Linux isolada, com ambiente virtual Python (`venv-ransomware`).
- Experimento restrito a arquivos de texto fictícios e descartáveis.

## Comandos utilizados

| Comando | Finalidade |
| --- | --- |
| `python3 --version` | Verificar a versão do Python. |
| `python3 -m pip --version` | Verificar o gerenciador de pacotes. |
| `python3 -m pip show pyaes` | Verificar a dependência. |
| `python3 -m py_compile encrypter.py` | Validar a sintaxe do script local. |
| `ls` | Inspecionar os arquivos do laboratório. |
| `nano original-file.txt.ransomwaretroll` | Inspecionar o conteúdo cifrado. |
| `python3 decrypter.py` | Recuperar o arquivo de teste. |

## Resultados

### 1. Criptografia

O experimento gerou o arquivo `original-file.txt.ransomwaretroll`, cujo conteúdo deixou de ser legível como texto.
<img width="1232" height="156" alt="Evidência da primeira etapa do experimento" src="https://github.com/user-attachments/assets/5029c3a2-f233-458f-a3b2-d0989719df70" />

<img width="1245" height="172" alt="Registro do conteúdo original do arquivo de teste" src="https://github.com/user-attachments/assets/2dc49119-a8e2-4055-843f-4b12aa470394" />

<img width="727" height="204" alt="Listagem do laboratório após a criptografia" src="https://github.com/user-attachments/assets/0f0ccb82-db62-4719-82df-851a00392259" />

### 2. Descriptografia

A recuperação gerou o arquivo [`decrypted-file.txt`](decrypted-file.txt), cujo texto corresponde ao conteúdo original registrado. O arquivo cifrado foi preservado.

![Evidência da descriptografia e dos arquivos resultantes](docs/evidencias/descriptografia.webp)

**Validação:** a recuperação textual foi confirmada; não foi realizada comparação de integridade por hash.

## Conclusão

O exercício demonstra como a criptografia pode comprometer a disponibilidade da informação e reforça a importância de backups, isolamento de ambientes e testes de recuperação.

## Boas práticas de segurança

O script de criptografia foi mantido fora do repositório público para evitar a distribuição de código com potencial de uso indevido, preservando o caráter educacional do laboratório e o foco na recuperação de dados.

A chave de descriptografia foi definida diretamente no código (*hardcoded*) exclusivamente para fins didáticos. Em projetos profissionais, chaves não devem ser versionadas: em desenvolvimento local, podem ser mantidas em um arquivo `.env` excluído pelo `.gitignore`; em produção, recomenda-se um gerenciador de segredos ou serviço de gerenciamento de chaves (KMS).

**Referência de segurança:** [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

**Referência:** [Desafio de cibersegurança da DIO](https://github.com/cassiano-dio/cibersecurity-desafio-ransomware).

**Licença:** [MIT](LICENSE).
