# Networking Basics
- **IP Address:** Unique address for a device on a network (e.g., `192.168.1.1`).
- **DNS:** Translates domain names (like `github.com`) into IP addresses.
- **Ports:** 80 (HTTP), 443 (HTTPS), 22 (SSH).
  # CCNA 1: Switches, Routers, LAN & WAN

## 1. LAN vs. WAN

| Feature | LAN (Local Area Network) | WAN (Wide Area Network) |
| :--- | :--- | :--- |
| **Coverage Area** | Small geographic area (home, office, campus) | Large geographic area (cities, countries, global) |
| **Ownership** | Owned and managed by a single organization or person | Managed by service providers (ISPs) |
| **Speed** | Very high speed (100 Mbps – 10 Gbps+) | Lower speed compared to LANs |
| **Key Devices** | Switches, Wireless Access Points (APs) | Routers, Modems, ISP infrastructure |

---

## 2. Switches vs. Routers

### Switch (Layer 2 – Data Link)
* **Role:** Connects end devices (PCs, printers, servers) **inside the same LAN**.
* **How it forwards traffic:** Uses **MAC addresses** stored in its MAC address table to send frames only to the intended port.
* **Broadcast Domain:** Does not break up broadcast domains by default (all ports belong to one broadcast domain unless VLANs are configured).

### Router (Layer 3 – Network)
* **Role:** Connects **different networks together** (such as connecting a LAN to a WAN / the Internet).
* **How it forwards traffic:** Uses **IP addresses** and its **Routing Table** to determine the best path for packets.
* **Broadcast Domain:** Separates broadcast domains (each router interface belongs to a different network).

---

## 3. Commands Used in Cisco Packet Tracer

### Switch & Router Setup
```ios
enable                                ! Enter Privileged EXEC mode
configure terminal                    ! Enter Global Configuration mode
hostname SW1                          ! Change device name (e.g., SW1 or R1)
enable secret class                   ! Set encrypted privileged password
service password-encryption           ! Encrypt all plain-text passwords
```

### Configuring Interfaces (LAN / WAN)
```ios
interface gigabitEthernet 0/0         ! Select a router interface
ip address 192.168.10.1 255.255.255.0 ! Assign IPv4 address and subnet mask
no shutdown                           ! Turn the interface ON
exit                                  ! Return to Global Configuration mode
```

### Verification & Saving
```ios
show ip interface brief               ! Check interface IP addresses and status (up/up)
show mac address-table                ! View learned MAC addresses on a switch
show ip route                         ! View the routing table on a router
ping 192.168.10.10                    ! Test network connectivity
copy running-config startup-config    ! Save configuration
```

