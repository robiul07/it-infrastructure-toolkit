# Practice lab: IPv4, DNS and DHCP

This is a proposed home-lab exercise, not a record of production experience.

```mermaid
flowchart LR
    C[Client VM: 192.0.2.10/24] --- S[Isolated virtual switch]
    S --- D[DNS/DHCP VM: 192.0.2.2]
    S --- G[Lab gateway: 192.0.2.1]
```

Use a host-only network, with an unused private subnet such as 192.168.56.0/24 in a real VM setup. The diagram uses reserved documentation addresses.

1. Create two VMs on an isolated virtual switch.
2. Set the service VM's static IPv4 address and mask. Configure a DHCP scope that excludes static addresses; specify the local DNS server.
3. Obtain a client lease and inspect its address, mask, gateway and DNS configuration.
4. Configure a local test DNS record, then query it from the client.
5. Intentionally use an incorrect mask in the isolated lab. Run `python network.py 192.0.2.10/28 192.0.2.33` to see how configuration errors are identified.
6. Restore the correct mask and verify local connectivity.

## Evidence to capture when you complete the lab

- A redacted diagram with IP plan.
- Client lease and local DNS lookup outputs.
- Before/after troubleshooting notes explaining the root cause.

Do not connect an experimental DHCP service to a production or shared network.
