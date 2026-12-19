# Configuração da Rede e Máquinas Virtuais (Sprint 1)

Este diretório contém os ficheiros Netplan das 4 VMs e o script de configuração do router (`router-gw`).

## 1. Criar as 4 VMs no VirtualBox
1. Instalar 1 VM base com **Ubuntu Server 24.04 LTS** (utilizador `labadmin`, OpenSSH Server instalado).
2. Desligar a VM base e fazer **3 clones completos** (marcar **"Gerar novos endereços MAC para todas as placas de rede"**):
   - `router-gw` (1 vCPU, 512 MB RAM, 10 GB)
   - `nms-server` (2 vCPU, 2048 MB RAM, 20 GB)
   - `srv-web` (1 vCPU, 1024 MB RAM, 12 GB)
   - `srv-db` (1 vCPU, 1024 MB RAM, 12 GB)
3. Configurar os adaptadores de rede de cada VM no VirtualBox conforme a tabela em [GUIAO.md](../GUIAO.md#especificação-das-máquinas-virtuais-total-45-gb-ram).

> **Nota:** Confirmar os nomes das interfaces com `ip -br link` em cada VM. Se os nomes diferirem de `enp0s3`/`enp0s8`/`enp0s9`, ajustar no respetivo ficheiro Netplan.

## 2. Definir Hostname e Aplicar Netplan em cada VM

```bash
# Exemplo para nms-server (repetir com o respetivo nome/ficheiro em cada VM)
sudo hostnamectl set-hostname nms-server
sudo cp network/netplan/nms-server.yaml /etc/netplan/00-installer-config.yaml
sudo chmod 600 /etc/netplan/00-installer-config.yaml
sudo netplan apply
ip -br addr
```

## 3. Ativar Routing e NAT no `router-gw`

```bash
sudo bash network/router-setup.sh enp0s3
```

## 4. Validar Conectividade e Configurar SSH para Ansible

A partir de `nms-server`:

```bash
# Testar conectividade às duas sub-redes e à Internet
ping -c 2 10.10.10.1
ping -c 2 10.10.20.10
ping -c 2 10.10.20.20
ping -c 2 1.1.1.1

# Gerar chave SSH e copiar para todas as VMs
ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519
for host in 10.10.10.1 10.10.10.10 10.10.20.10 10.10.20.20; do
  ssh-copy-id labadmin@$host
done
```

Em cada VM, configurar `sudo` sem password para `labadmin` (necessário para o Ansible):

```bash
echo "labadmin ALL=(ALL) NOPASSWD:ALL" | sudo tee /etc/sudoers.d/labadmin
sudo chmod 440 /etc/sudoers.d/labadmin
```

## 5. Guardar Snapshot Base
Desligar (ou pausar) as 4 VMs e criar o Snapshot **`01-base-rede`** em todas elas antes de correr o Ansible!
