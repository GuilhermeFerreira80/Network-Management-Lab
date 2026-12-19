#!/usr/bin/env python3
"""
zabbix_api_report.py — Cliente simples da API JSON-RPC do Zabbix 7.0 LTS.

Usa apenas a biblioteca padrão do Python 3 (sem dependências externas).
Lista todos os hosts monitorizados, problemas/alertas ativos e permite exportar
um relatório em JSON ou CSV para documentação/auditoria.

Exemplos de utilização:
  python3 zabbix_api_report.py --url http://192.168.56.10/api_jsonrpc.php --user Admin --password zabbix
  python3 zabbix_api_report.py --url http://192.168.56.10/api_jsonrpc.php --token <API_TOKEN> --json relatorio.json
"""

import argparse
import csv
import datetime
import json
import sys
import urllib.error
import urllib.request

SEVERITY_MAP = {
    "0": "Not classified",
    "1": "Information",
    "2": "Warning",
    "3": "Average",
    "4": "High",
    "5": "Disaster",
}


class ZabbixAPIClient:
    def __init__(self, url: str, token: str | None = None):
        self.url = url
        self.token = token
        self._req_id = 1

    def call(self, method: str, params: dict | list | None = None):
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params if params is not None else {},
            "id": self._req_id,
        }
        self._req_id += 1

        headers = {"Content-Type": "application/json-rpc"}
        if self.token and method != "user.login":
            headers["Authorization"] = f"Bearer {self.token}"

        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(self.url, data=data, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Falha ao contactar a API Zabbix em {self.url}: {exc}") from exc

        if "error" in body:
            err = body["error"]
            raise RuntimeError(f"Erro da API Zabbix ({err.get('code')}): {err.get('message')} — {err.get('data')}")
        return body.get("result")

    def login(self, username: str, password: str) -> None:
        self.token = self.call("user.login", {"username": username, "password": password})

    def logout(self) -> None:
        if self.token:
            try:
                self.call("user.logout", [])
            except RuntimeError:
                pass


def build_report(client: ZabbixAPIClient) -> dict:
    hosts = client.call(
        "host.get",
        {
            "output": ["hostid", "host", "name", "status"],
            "selectInterfaces": ["ip", "port", "type", "available"],
        },
    )
    problems = client.call(
        "problem.get",
        {
            "output": ["eventid", "name", "severity", "clock", "acknowledged"],
            "sortfield": ["eventid"],
            "sortorder": "DESC",
            "limit": 50,
        },
    )

    formatted_hosts = []
    for h in hosts:
        interfaces = [f"{i['ip']}:{i['port']}" for i in h.get("interfaces", [])]
        formatted_hosts.append(
            {
                "hostid": h["hostid"],
                "host": h["host"],
                "name": h["name"],
                "status": "Ativo" if h["status"] == "0" else "Desativado",
                "interfaces": ", ".join(interfaces),
            }
        )

    formatted_problems = []
    for p in problems:
        ts = datetime.datetime.fromtimestamp(int(p["clock"]), tz=datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        formatted_problems.append(
            {
                "eventid": p["eventid"],
                "timestamp": ts,
                "severity": SEVERITY_MAP.get(str(p["severity"]), str(p["severity"])),
                "name": p["name"],
                "acknowledged": "Sim" if p["acknowledged"] == "1" else "Não",
            }
        )

    return {
        "generated_at": datetime.datetime.now(tz=datetime.timezone.utc).isoformat(),
        "hosts_total": len(formatted_hosts),
        "problems_active": len(formatted_problems),
        "hosts": formatted_hosts,
        "problems": formatted_problems,
    }


def print_summary(report: dict) -> None:
    print(f"\n=== Relatório Zabbix API ({report['generated_at']}) ===")
    print(f"Hosts monitorizados: {report['hosts_total']} | Problemas ativos: {report['problems_active']}\n")

    print("--- Hosts ---")
    for h in report["hosts"]:
        print(f"  [{h['hostid']}] {h['host']} ({h['status']}) -> {h['interfaces']}")

    print("\n--- Problemas Ativos ---")
    if not report["problems"]:
        print("  Sem problemas ativos no momento.")
    else:
        for p in report["problems"]:
            print(f"  [{p['severity']}] {p['timestamp']} | {p['name']} (Ack: {p['acknowledged']})")
    print()


def main() -> int:
    parser = argparse.ArgumentParser(description="Exporta estado de hosts e alertas via API do Zabbix 7.0 LTS.")
    parser.add_argument("--url", default="http://192.168.56.10/api_jsonrpc.php", help="URL do endpoint api_jsonrpc.php")
    parser.add_argument("--token", help="API Token do Zabbix (preferencial)")
    parser.add_argument("--user", default="Admin", help="Utilizador Zabbix (se não usar --token)")
    parser.add_argument("--password", help="Password Zabbix (se não usar --token)")
    parser.add_argument("--json", dest="json_out", help="Guardar relatório em ficheiro JSON")
    parser.add_argument("--csv", dest="csv_out", help="Guardar lista de problemas em ficheiro CSV")
    args = parser.parse_args()

    if not args.token and not args.password:
        parser.error("Indique --token ou --password para autenticar na API do Zabbix.")

    client = ZabbixAPIClient(args.url, token=args.token)
    logged_in = False
    try:
        if not args.token:
            client.login(args.user, args.password)
            logged_in = True

        report = build_report(client)
        print_summary(report)

        if args.json_out:
            with open(args.json_out, "w", encoding="utf-8") as fh:
                json.dump(report, fh, indent=2, ensure_ascii=False)
            print(f"[OK] Relatório JSON guardado em: {args.json_out}")

        if args.csv_out:
            with open(args.csv_out, "w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=["eventid", "timestamp", "severity", "name", "acknowledged"])
                writer.writeheader()
                writer.writerows(report["problems"])
            print(f"[OK] Problemas exportados em CSV para: {args.csv_out}")
    except RuntimeError as exc:
        print(f"[ERRO] {exc}", file=sys.stderr)
        return 1
    finally:
        if logged_in:
            client.logout()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
