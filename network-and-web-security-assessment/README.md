# Network and Web Application Security Assessment

I assessed network exposure, suspicious traffic and web application access controls in an authorised lab for VIT1233 Assessment 3, Part 2 at Victoria University. I documented five findings, explained their potential impact and recommended remediation.

| Area | Tools | What I found |
| --- | --- | --- |
| Reconnaissance | WHOIS, Nmap, Zenmap, Unicornscan | Reviewed publicly available domain information and identified seven active lab hosts. One exposed a service whose fingerprint was consistent with Android Debug Bridge (ADB). |
| Vulnerability assessment | Greenbone/OpenVAS | Reviewed a medium-severity Windows RPC enumeration finding with a reported CVSS score of 5.0. |
| Network traffic analysis | Wireshark | Identified repeated ARP replies in a supplied packet capture. I flagged possible ARP spoofing for further investigation. |
| Web application security | Burp Suite | Identified an insecure direct object reference (IDOR) in the MovieScope training app. The application exposed profile data across account boundaries. |

## Selected evidence

![Greenbone report list showing a medium-severity result scored 5.0](images/greenbone-scan-summary.png)

*Greenbone scan summary for the Windows lab host.*

![Wireshark packet list showing repeated ARP replies](images/wireshark-arp-traffic.png)

*Repeated ARP replies in the supplied capture. Switch logs and endpoint records would help establish whether address mappings changed or connectivity was disrupted.*

## Recommended remediation

- Enforce server-side authorisation for each profile request and verify that users can only access records they are permitted to view.
- Disable unnecessary debugging services and restrict RPC access to systems that require it.
- Correlate the ARP traffic with switch and endpoint records, then review whether Dynamic ARP Inspection is appropriate for the network.
