# backend/osint/modules/dns_infrastructure.py

import dns.resolver
import socket

class DNSInfrastructureModule:
    name = "dns_infrastructure"

    def run(self, domain: str) -> dict:
        result = {
            "records_present": [],
            "provider": None,
            "asn": None,
            "hosting_country": None,
            "ttl_pattern": None,
            "infrastructure_notes": []
        }

        try:
            answers = dns.resolver.resolve(domain, "A")
            result["records_present"].append("A")

            ttl_values = [r.ttl for r in answers]
            avg_ttl = sum(ttl_values) / len(ttl_values)
            result["ttl_pattern"] = "low" if avg_ttl < 300 else "normal"

            ip = answers[0].address
            socket.inet_aton(ip)  # validate IP

        except Exception:
            pass

        for record in ["MX", "NS", "SOA", "AAAA"]:
            try:
                dns.resolver.resolve(domain, record)
                result["records_present"].append(record)
            except Exception:
                continue

        if "MX" in result["records_present"]:
            result["infrastructure_notes"].append("Email configured")

        if result["ttl_pattern"] == "low":
            result["infrastructure_notes"].append("Low TTL values")

        return result
