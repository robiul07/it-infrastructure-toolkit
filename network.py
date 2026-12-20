"""Offline IPv4 subnet and gateway validation for lab configurations."""
import argparse
import ipaddress
import json

def analyze(address, gateway):
    interface = ipaddress.IPv4Interface(address)
    router = ipaddress.IPv4Address(gateway)
    network = interface.network
    # /31 permits point-to-point addresses; /32 has no separate neighbor.
    usable = router in network and router != interface.ip and network.prefixlen != 32
    if network.prefixlen < 31:
        usable = usable and router not in (network.network_address, network.broadcast_address)
    host_usable = network.prefixlen >= 31 or interface.ip not in (
        network.network_address, network.broadcast_address)
    return {
        "host": str(interface.ip),
        "subnet": str(network),
        "mask": str(network.netmask),
        "broadcast": str(network.broadcast_address),
        "gateway": str(router),
        "host_address_valid": host_usable,
        "gateway_in_same_subnet": router in network,
        "gateway_address_valid": bool(usable),
        "recommendation": "Check connectivity next." if usable and host_usable else
                          "Review the host IP, mask, and gateway before testing connectivity."
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("address", help="Host in CIDR notation, e.g. 192.0.2.10/24")
    p.add_argument("gateway")
    args = p.parse_args()
    try:
        result = analyze(args.address, args.gateway)
    except ValueError as error:
        p.error(str(error))
    print(json.dumps(result, indent=2))
    return 0 if result["gateway_address_valid"] and result["host_address_valid"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
