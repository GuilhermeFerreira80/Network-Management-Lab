# Configuração da Rede no GNS3 Server (Sprint 1)

O laboratório está alojado no **GNS3 Server** (`http://100.76.165.109:3080/`) no projeto **`TP-GR-Network-Management-Lab`**.

## 1. Topologia Montada no GNS3
- **`NAT-Internet`** — Saída para a Internet ligada a `R1-Core` (`Ethernet0/0`).
- **`R1-Core`** (Cisco IOU L3 15.4.1T) — Routing entre sub-redes, NAT overload e **SNMPv3 (`authPriv`)**:
  - `e0/0`: DHCP (NAT)
  - `e0/1`: `10.10.10.1/24` (Sub-rede Gestão)
  - `e0/2`: `10.10.20.1/24` (Sub-rede Serviços)
- **`SW1-Mgmt`** (Cisco IOU L2 Iron) — Switch de gestão com SVI `Vlan1` em `10.10.10.2/24` + **SNMPv3**.
- **`SW2-Serv`** (Cisco IOU L2 Iron) — Switch de serviços com SVI `Vlan1` em `10.10.20.2/24` + **SNMPv3**.
- **`nms-server`** (Ubuntu QEMU, 2 vCPU, 2048 MB RAM) — `10.10.10.10/24` (Zabbix 7.0 LTS + Ansible Control Node).
- **`srv-web`** (Ubuntu QEMU, 1 vCPU, 1024 MB RAM) — `10.10.20.10/24` (Nginx + Zabbix Agent 2 + SNMPv3).
- **`srv-db`** (Ubuntu QEMU, 1 vCPU, 1024 MB RAM) — `10.10.20.20/24` (MariaDB + Zabbix Agent 2 + SNMPv3).

As configurações Cisco aplicadas encontram-se guardadas em [network/cisco/](cisco/).

## 2. Configurar as 3 VMs Ubuntu (`nms-server`, `srv-web`, `srv-db`)

1. Arrancar `nms-server`, `srv-web` e `srv-db` no GNS3 e abrir a consola.
2. Verificar o nome da interface (`ip -br link`, tipicamente `ens3` ou `enp0s3` em QEMU) e aplicar o Netplan respetivo em [netplan/](netplan/):

```bash
# Exemplo para nms-server (repetir com srv-web e srv-db)
sudo hostnamectl set-hostname nms-server
sudo ip addr add 10.10.10.10/24 dev ens3   # ou configurar /etc/netplan/00-installer-config.yaml
sudo ip route add default via 10.10.10.1
```

3. Configurar chaves SSH a partir de `nms-server`:

```bash
ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519
ssh-copy-id labadmin@10.10.20.10
ssh-copy-id labadmin@10.10.20.20
```

4. Em `srv-web` e `srv-db`, garantir `sudo` sem password para o utilizador Ansible:

```bash
echo "labadmin ALL=(ALL) NOPASSWD:ALL" | sudo tee /etc/sudoers.d/labadmin
sudo chmod 440 /etc/sudoers.d/labadmin
```

## 3. Snapshot / Cópia de Segurança no GNS3
Antes de correr o Ansible pela primeira vez, usar **Duplicate Project** no GNS3 (ex.: `TP-GR-Network-Management-Lab-BASE`) para manter um ponto de restauro limpo para testar idempotência e para a apresentação final.
