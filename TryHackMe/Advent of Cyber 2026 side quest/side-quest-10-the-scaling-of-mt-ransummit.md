# TryHackMe Advent of Cyber 2026 -- Side Quest 10

## The Scaling of Mt. Ransummit

> **Write-up note:** This document intentionally excludes flags, flag
> values, flag locations, and flag-specific hints. It focuses on the
> investigation process, tools, observations, and lessons learned.

**Solved by:** Shankar Adhikary (`Hacker_anna`)

## Challenge overview

**Room:** [The Scaling of Mt.
Ransummit](https://tryhackme.com/room/sq10-the-scaling-of-mt-ransummit-3d4r)\
**Event:** TryHackMe Advent of Cyber 2026 -- Side Quests\
**Difficulty:** Insane\
**Focus areas:** Network enumeration, web application analysis,
proxying, SMB, Active Directory, domain trusts, lateral movement, and
privilege escalation.

This side quest involved investigating a multi-host enterprise
environment rather than solving a single isolated machine. The
environment included several infrastructure systems and multiple Active
Directory domain controllers, including `DC-CREEK`, `DC-CYPHER`, and
`SUMMIT-DC`.

The challenge required careful enumeration and correlation of
information across services and systems. I spent **15+ hours**
completing this side quest.

## 1. VPN connection and initial network mapping

After connecting to the TryHackMe network, I checked the local
interfaces and routing table.

``` bash
ip -br addr
ip route
```

The target subnet used during the investigation was:

``` text
192.168.140.0/24
```

I began with host discovery instead of immediately running service scans
against every possible address.

``` bash
sudo nmap -sn -n -PE -PS80,443,445,3389 \
192.168.140.0/24 \
-oN ~/subnet-discovery.txt
```

**Troubleshooting note:** My shell environment did not always include
`/usr/bin` in `PATH`. In that situation, commands such as `sudo` or
`grep` could return `command not found` even when the binaries were
installed. Using their absolute paths resolved the issue.

``` bash
/usr/bin/sudo /usr/bin/nmap -sn -n -PE -PS80,443,445,3389 \
192.168.140.0/24 \
-oN ~/subnet-discovery.txt
```

## 2. Initial service enumeration

I used targeted scans to identify exposed services and understand how
the systems might be connected.

``` bash
sudo nmap -Pn -n -sV -sC <TARGET_IP> -oN ~/service-enumeration.txt
```

For UDP services, I used a targeted scan rather than assuming that a
lack of TCP results meant the host had no other relevant services.

``` bash
sudo nmap -Pn -n -sU \
-p 53,67,68,69,88,123,137,161,162,500,514,1900,4500 \
--reason -T3 <TARGET_IP> \
-oN ~/udp-targeted.txt
```

The important lesson was to treat scan results as evidence, not
conclusions. Filtered ports, timeouts, and missing responses need to be
interpreted in the context of routing, firewall rules, and the service
being tested.

## 3. Investigating the web application through the proxy

One of the discovered systems exposed a Squid proxy service. I tested
whether it could reach the internal web server and used it to inspect
the web application from the perspective allowed by the lab.

``` bash
curl -i -x http://<PROXY_IP>:8080 http://<WEB_SERVER>/
```

I also checked the proxy's response headers and error messages:

``` bash
curl -s -i -x http://<PROXY_IP>:8080 \
--max-time 10 http://<WEB_SERVER>/ \
| grep -iE 'HTTP/|X-Squid-Error|Unable to|Connection to|DNS server'
```

The proxy did not permit every destination or protocol. Some requests
returned access-denied responses, while others timed out. These results
helped distinguish proxy policy restrictions from application-level
failures.

## 4. Web application and ASP.NET analysis

The internal web service presented an IIS-hosted ASP.NET application
named **Cypher Creek Stream**.

I inspected the available pages and tested the application's download
functionality. The following files were returned by the application:

-   `channels.csv`
-   `logo.txt`

The CSV listed channel names such as Creek Valley News, Summit Weather
Cam, Town Hall Sessions, and Cypher FM. I also inspected `Streams.aspx`
and its ASP.NET form fields. The application used state-related hidden
fields, including ViewState and EventValidation.

Replaying a form request with stale or placeholder state values did not
work reliably. The form needed fresh state values and the associated
session cookies from the current page response.

**Lesson:** When testing ASP.NET Web Forms applications, inspect the
complete request and response cycle. Hidden fields and cookies can be
part of request validation, so a manually reconstructed request may fail
even when the visible form parameters look correct.

## 5. SMB and RPC enumeration

I checked the SMB service for accessible shares and basic server
information.

``` bash
smbclient -L //<TARGET_IP> -N
```

RPC enumeration:

``` bash
rpcclient -U "" -N <TARGET_IP> \
-c "srvinfo; enumdomains; enumdomusers; netshareenumall"
```

These checks are useful for identifying exposed share names, domain
information, and whether anonymous access is permitted. A successful
connection does not automatically mean that useful data is available, so
each result must be validated.

## 6. DNS and name-resolution checks

I tested DNS directly against the lab DNS service and compared the
results with local name resolution.

``` bash
dig @<DNS_IP> <HOSTNAME> A
dig @<DNS_IP> <HOSTNAME> NS
dig @<DNS_IP> <HOSTNAME> SOA
getent hosts <HOSTNAME>
```

Some direct DNS requests timed out or returned no useful answer. I
treated those outcomes as inconclusive rather than assuming that the
names or services did not exist.

## 7. Active Directory investigation

The wider challenge involved multiple Active Directory environments and
domain controllers, including:

-   `DC-CREEK`
-   `DC-CYPHER`
-   `SUMMIT-DC`

The investigation expanded beyond individual services into understanding
relationships between systems and domains. This included examining
domain information, trust relationships, available access, and how
identity and permissions affected access across the environment.

The important methodology was to build an evidence-based picture of the
environment before attempting further access. Hostnames, DNS results,
service information, domain details, and authentication context needed
to be correlated rather than treated as unrelated findings.

## 8. Lateral movement and privilege escalation

The later stages involved following relationships between systems and
domains, validating access, and investigating privilege boundaries. The
challenge demonstrated how access in one part of an enterprise
environment can become relevant to other systems when trust
relationships and permissions are involved.

This section is intentionally limited to the methodology level. It does
not document flag-specific paths, values, or locations.

## 9. Key lessons learned

-   Start with routing and host discovery before performing broad
    service enumeration.
-   Enumerate TCP and relevant UDP services separately.
-   Use proxy response codes and error headers to understand access
    restrictions.
-   Inspect complete web requests, including cookies and ASP.NET hidden
    state fields.
-   Do not treat an SMB connection as proof that useful shares or data
    are accessible.
-   A DNS timeout is not the same as an authoritative negative DNS
    response.
-   Correlate hostnames, services, DNS, and domain information when
    investigating an enterprise network.
-   Validate every finding before using it as the basis for the next
    step.
-   Keep notes of commands, outputs, and hypotheses. In a large
    environment, disciplined documentation saves substantial time.

## Conclusion

**The Scaling of Mt. Ransummit** was a demanding enterprise-style
investigation that brought together network enumeration, web application
analysis, proxy behavior, SMB/RPC, DNS, Active Directory, trust
relationships, lateral movement, and privilege escalation.

It took me **15+ hours** to complete SQ10. The biggest takeaway was that
progress depended less on running more tools and more on understanding
how the discovered systems and services related to one another.

------------------------------------------------------------------------

*This write-up is intentionally flag-free. No flags, flag values, flag
locations, or flag-specific hints are included.*
