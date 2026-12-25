def show_ports():
    service_port = {
        1   : "TCPMUX",
        7   : "ECHO",
        9   : "DISCARD",
        13  : "DAYTIME",
        21  : "FTP",
        22  : "SSH",
        23  : "TELNET",
        25  : "SMTP",
        42  : "NAMESERVER",
        67  : "DHCPS",
        43  : "WHOIS",
        70  : "GOPHER",
        53  : "DNS",
        80  : "HTTP",
        68  : "DHCPC",
        110 : "POP3",
        79  : "FINGER",
        123 : "NTP",
        109 : "POP2",
        137 : "NETBIOS-NS",
        113 : "IDENT",
        139 : "NETBIOS-SSN",
        135 : "RPC",
        161 : "SNMP",
        138 : "NETBIOS-DGM",
        179 : "BGP",
        143 : "IMAP",
        443 : "HTTPS",
        162 : "SNMPTRAP",
        465 : "SMTPS",
        389 : "LDAP",
        636 : "LDAPS",
        445 : "SMB",
        995 : "POP3S",
        587 : "SMTP-SUBMISSION",
        993 :  "IMAPS"
    }
    ports_list = [
    1, 7, 9, 13, 21, 22, 23, 25, 42, 67, 43, 70, 53, 80, 68, 110, 79, 123,
    109, 137, 113, 139, 135, 161, 138, 179, 143, 443, 162, 465, 389, 636,
    445, 995, 587, 993
     ]

    return service_port, ports_list