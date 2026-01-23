import paramiko
import time
import os
from datetime import datetime

# --- Global parameters ---

# Credential (user and password)
USERNAME = "your user name"
PASSWORD = "password"
PASSWORD2 ="password"

# Way to the folder
BACKUP_BASE_PATH = r"\\repository\folder"

# Timeout for command and connection
SSH_TIMEOUT = 30
COMMAND_TIMEOUT = 60  # Aumentado para 60s para evitar o timeout reportado anteriormente

# List of Switches
SWITCH_LIST_N2048 = [
    {"ip": "10.0.0.1", "name": "Switch name"},
    {"ip": "10.0.0.1", "name": "Switch name"},
    {"ip": "10.1.1.1", "name": "Switch name"},
    {"ip": "10.1.0.20", "name": "Switch name"}
]

SWITCH_LIST_PCT = [
    {"ip": "10.0.40.9", "name": "Switch name"},
    {"ip": "10.0.15.8", "name": "Switch name"}
  
]

SWITCH_LIST_HW = [
    {"ip": "10.1.70.19", "name": "Switch name"},
    {"ip": "10.1.80.6", "name": "Switch name"},
]

# Create a backup folder case don't exist
if not os.path.exists(BACKUP_BASE_PATH):
    print(f"Criando pasta base de backup: {BACKUP_BASE_PATH}")
    os.makedirs(BACKUP_BASE_PATH)

# ---  Main Loop for Process the lists ---

for switch in SWITCH_LIST_N2048:
    switch_ip = switch['ip']
    switch_name = switch['name']

    print(f"--- Processing Switch: {switch_name} ({switch_ip}) ---")

    date_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file_name = f"Config_{switch_ip}_{switch_name}_{date_stamp}.txt"
    full_backup_file_path = os.path.join(BACKUP_BASE_PATH, backup_file_name)

    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        print(f"Tentando conectar a {switch_ip}...")

        # Conection SSH
        ssh_client.connect(
            hostname=switch_ip,
            username=USERNAME,
            password=PASSWORD,
            timeout=SSH_TIMEOUT,
            allow_agent=False,
            look_for_keys=False
        )

        print(f"Conetion SSH successful.")

        # Open Shell in Intecractive mode
        shell = ssh_client.invoke_shell()
        shell.settimeout(COMMAND_TIMEOUT)  # Define o timeout para a leitura de comandos

        # Wait the banner and prompt of login
        time.sleep(2)
        shell.send("enable\n")
        shell.send("terminal length 0\n")
        shell.recv(10000)  # Clean buffer

        print("capture the config")

        # Send a command and wait response
        shell.send("show running-config\n")
        time.sleep(20)  # wait 20 for the configuration load

        # Read all in the buffer ("sleep-based reading")
        config_output = shell.recv(65535).decode('utf-8')

        # save the output in file
        with open(full_backup_file_path, 'w', encoding='utf-8') as f:
            f.write(config_output)

        print(f"Backup of {switch_name} save in: {full_backup_file_path}")
        ssh_client.close()
        print(f"Session SSH with {switch_ip} ended.")

    except paramiko.AuthenticationException:
        print(f"occurred a error when process the switch {switch_ip}: Authentication Denided")
    except paramiko.SSHException as e:
        print(f"occurred a error when process the switch {switch_ip}: Error SSH: {e}")
    except Exception as e:
        print(f"occurred a error when process the switch {switch_ip}: {e}")

    print("----------------------------------")
    print("")

for switch in SWITCH_LIST_PCT:
    switch_ip = switch['ip']
    switch_name = switch['name']

    print(f"--- Processing Switch: {switch_name} ({switch_ip}) ---")

    date_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file_name = f"Config_{switch_ip}_{switch_name}_{date_stamp}.txt"
    full_backup_file_path = os.path.join(BACKUP_BASE_PATH, backup_file_name)

    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        print(f"Tryng to connect {switch_ip}...")

        # SSH Conection
        ssh_client.connect(
            hostname=switch_ip,
            username=USERNAME,
            password=PASSWORD2,
            timeout=SSH_TIMEOUT,
            allow_agent=False,
            look_for_keys=False
        )

        print(f"Connection estabilish")

        # Abrindo uma sessão de shell interativa para melhor controle do prompt
        shell = ssh_client.invoke_shell()
        shell.settimeout(COMMAND_TIMEOUT)  # Define o timeout para a leitura de comandos

        # Espera inicial para o banner e prompt de login
        time.sleep(2)
        shell.send("enable\n")
        time.sleep(1)
        shell.send(PASSWORD2 + "\n")
        shell.send("\n")
        shell.send("terminal length 0\n")
        shell.recv(10000)  # Limpa o buffer inicial
        print("Capturando a configuração...")

        # Envia o comando e espera a resposta
        shell.send("show running-config\n")
        time.sleep(20)  # Espera 10 segundos para a configuração ser descarregada

        # Lê tudo que está no buffer (abordagem "sleep-based reading")
        config_output = shell.recv(65535).decode('utf-8')

        # Salva o output no arquivo
        with open(full_backup_file_path, 'w', encoding='utf-8') as f:
            f.write(config_output)

        print(f"Backup de {switch_name} salvo em: {full_backup_file_path}")
        ssh_client.close()
        print(f"Sessão SSH com {switch_ip} encerrada.")

    except paramiko.AuthenticationException:
        print(f"Ocorreu um erro ao processar o switch {switch_ip}: Falha de autenticação (usuário/senha incorretos?)")
    except paramiko.SSHException as e:
        print(f"Ocorreu um erro ao processar o switch {switch_ip}: Erro SSH: {e}")
    except Exception as e:
        print(f"Ocorreu um erro ao processar o switch {switch_ip}: {e}")

    print("----------------------------------")
    print("")

for switch in SWITCH_LIST_HW:
    switch_ip = switch['ip']
    switch_name = switch['name']

    print(f"--- Processando Switch: {switch_name} ({switch_ip}) ---")

    date_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file_name = f"Config_{switch_ip}_{switch_name}_{date_stamp}.txt"
    full_backup_file_path = os.path.join(BACKUP_BASE_PATH, backup_file_name)

    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        print(f"Tentando conectar a {switch_ip}...")

        # Conexão SSH
        ssh_client.connect(
            hostname=switch_ip,
            username=USERNAME,
            password=PASSWORD,
            timeout=SSH_TIMEOUT,
            allow_agent=False,
            look_for_keys=False
        )

        print(f"Conexão SSH estabelecida.")

        # Abrindo uma sessão de shell interativa para melhor controle do prompt
        shell = ssh_client.invoke_shell()
        shell.settimeout(COMMAND_TIMEOUT)  # Define o timeout para a leitura de comandos

        # Espera inicial para o banner e prompt de login
        time.sleep(2)
        shell.send("system-view\n")
        time.sleep(1)
        shell.recv(10000)  # Limpa o buffer inicial
        print("Capturando a configuração...")

        # Envia o comando e espera a resposta
        shell.send("display current-configuration | no-more\n")
        time.sleep(20)  # Espera 10 segundos para a configuração ser descarregada

        # Lê tudo que está no buffer (abordagem "sleep-based reading")
        config_output = shell.recv(65535).decode('utf-8')

        # Salva o output no arquivo
        with open(full_backup_file_path, 'w', encoding='utf-8') as f:
            f.write(config_output)

        print(f"Backup de {switch_name} salvo em: {full_backup_file_path}")
        ssh_client.close()
        print(f"Sessão SSH com {switch_ip} encerrada.")

    except paramiko.AuthenticationException:
        print(f"Ocorreu um erro ao processar o switch {switch_ip}: Falha de autenticação (usuário/senha incorretos?)")
    except paramiko.SSHException as e:
        print(f"Ocorreu um erro ao processar o switch {switch_ip}: Erro SSH: {e}")
    except Exception as e:
        print(f"Ocorreu um erro ao processar o switch {switch_ip}: {e}")

    print("----------------------------------")
    print("")
print("Processo de backup concluído para todos os switches.")
