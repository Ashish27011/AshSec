import ipaddress
import dns.resolver
import socket

def show_ipaddr(domain_name, ip_addr):

    try:
        network_IPv4_list = { }
        ip = ipaddress.ip_address(ip_addr)
        # print("Version :", ip.version)
        # print("Private :", ip.is_private)
        # print("Loopback :", ip.is_loopback)
        # print("Global :", ip.is_global)
        network_IPv4_list.update({
             "IPv4 Address" : ip_addr,
             "Version" : ip.version,
             "Private" : ip.is_private,
             "Lookpback" : ip.is_loopback,
             "Global" : ip.is_global
        })

    except Exception as e:
        pass

    try:
        network_IPv6_list = [ ]
        ipv6_valid = dns.resolver.resolve(domain_name, "AAAA")
        for answers in ipv6_valid:
                network_IPv6_list.append(f"{ipaddress.IPv6Address(answers)}")
        # print("IPv6 :",", ".join(IPv6_list))        

    except Exception as e:
         pass       


    try:        
         netwok_reverse_dns = []
         domain_valid = socket.gethostbyaddr(ip_addr)[0]
         netwok_reverse_dns = domain_valid
        #  print(domain_valid)
    except Exception as e:
         pass     

    print("completed network intelligence")
    return network_IPv4_list, network_IPv6_list, netwok_reverse_dns   