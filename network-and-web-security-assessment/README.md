# Network and Web Application Security Assessment

I assessed network exposure, suspicious traffic and web application access controls in an authorised lab for VIT1233 Assessment 3, Part 2 at Victoria University. I documented five findings, explained their potential impact and recommended remediation.

| Area | Tools | What I found |
| --- | --- | --- |
| Reconnaissance | WHOIS, Nmap, Zenmap, Unicornscan | Reviewed publicly available domain information and identified seven active lab hosts. The lab host at `192.168.10.18` exposed TCP port `5555`, and its service fingerprint was consistent with Android Debug Bridge (ADB). |
| Vulnerability assessment | Greenbone/OpenVAS | Reviewed a medium-severity Windows RPC enumeration finding with a reported CVSS score of 5.0. |
| Network traffic analysis | Wireshark | Identified repeated ARP replies in a supplied packet capture. I flagged possible ARP spoofing for further investigation. |
| Web application security | Burp Suite | Identified an insecure direct object reference (IDOR) in the MovieScope training app. The application exposed profile data across account boundaries. |

## Selected evidence

### Reconnaissance and service discovery

![WHOIS domain registration lookup](images/whois-domain-lookup.png)

*WHOIS record used to review registrar and domain registration metadata.*

![Zenmap host discovery output](images/zenmap-host-discovery.png)

*Zenmap host discovery in the lab subnet. The assessment identified seven active hosts.*

![Nmap service fingerprint in Zenmap](images/nmap-service-fingerprint.png)

*Nmap service fingerprint displayed in Zenmap. The response contained indicators consistent with Android Debug Bridge.*

![Unicornscan output showing open TCP ports](images/unicornscan-open-ports.png)

*Unicornscan independently showed TCP port `5555` open on `192.168.10.18`, matching the Nmap evidence.*

### Vulnerability assessment and traffic analysis

![Greenbone report list showing a medium-severity result scored 5.0](images/greenbone-scan-summary.png)

*Greenbone reported a medium-severity score of 5.0 for the Windows RPC enumeration finding. The saved evidence shows the scanner result. The CVSS vector and calculator output were unavailable for independent verification.*

![Wireshark packet list showing repeated ARP replies](images/wireshark-arp-traffic.png)

*In the displayed excerpt, frames 61–62 and 65–70 repeat the ARP reply for `172.30.20.10`. Frame 63 is an ARP request for `192.168.10.9`, and frame 64 is the reply. I flagged the pattern for investigation. Confirming spoofing or disruption would require corroboration from switch or endpoint records.*

### Web application security

![Burp Suite Proxy and interception toolbar from the lab](images/burp-suite-proxy.png)

*Burp Suite Proxy during the MovieScope access control assessment. The screenshot is cropped to the toolbar.*

**CVSS v3.1 base score:** 4.3 (Medium)  
**Vector:** `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N`

I scored the observed disclosure as Low confidentiality impact. The test required a standard account and demonstrated access to another user's profile. I observed no changes to records or interruption of service.

![FIRST CVSS v3.1 calculator showing a 4.3 Medium base score and the full vector](images/idor-cvss-calculator.webp)

## Recommended remediation

- Enforce server-side authorisation for each profile request and verify that users can only access records they are permitted to view.
- Disable unnecessary debugging services and restrict RPC access to systems that require it.
- Correlate the ARP traffic with switch and endpoint records, then review whether Dynamic ARP Inspection is appropriate for the network.

## References

- [Microsoft Learn — RPC troubleshooting guidance](https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/rpc-errors-troubleshooting) explains the RPC Endpoint Mapper and dynamic ports relevant to the firewall recommendation.
- [FIRST — CVSS v3.1 calculator](https://www.first.org/cvss/calculator/3-1) documents the metrics needed to reproduce a CVSS v3.1 score.
