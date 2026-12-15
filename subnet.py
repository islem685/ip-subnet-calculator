import ipaddress


def calculate_subnet(ip):

    try:
        network = ipaddress.ip_network(ip, strict=False)

        if network.version != 4:
            raise ValueError("Veuillez saisir une adresse IPv4.")

        if network.prefixlen == 32:
            first_ip = network.network_address
            last_ip = network.network_address
            usable = 1

        elif network.prefixlen == 31:
            first_ip = network.network_address
            last_ip = network.broadcast_address
            usable = 2

        else:
            first_ip = network.network_address + 1
            last_ip = network.broadcast_address - 1
            usable = network.num_addresses - 2

        return {
            "network": str(network.network_address),
            "netmask": str(network.netmask),
            "broadcast": str(network.broadcast_address),
            "first_ip": str(first_ip),
            "last_ip": str(last_ip),
            "total_addresses": network.num_addresses,
            "usable_addresses": usable
        }

    except ValueError:
        raise ValueError("Adresse IP invalide")