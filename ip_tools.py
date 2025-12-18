import ipaddress

class IPTools:
    @staticmethod
    def analyze_private_ipv4(ip_str: str):
        """Analysiert eine IP-Adresse basierend auf Standard-Netzklassen."""
        try:
            ip = ipaddress.IPv4Address(ip_str.strip())
        except ValueError:
            raise ValueError(f"'{ip_str}' ist keine gültige IPv4-Adresse.")

        first_octet = int(str(ip).split('.')[0])
        
        if first_octet < 128:
            prefix = 8   # Klasse A
        elif first_octet < 192:
            prefix = 16  # Klasse B
        else:
            prefix = 24  # Klasse C

        network = ipaddress.IPv4Network(f"{ip}/{prefix}", strict=False)
        
        return {
            "network": str(network.network_address),
            "cidr": network.prefixlen,
            "subnet_mask": str(network.netmask),
            "gateway": str(next(network.hosts())),
            "is_private": ip.is_private,
            "is_global": ip.is_global
        }