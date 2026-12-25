import dns.resolver


def show_dns(domain_name):
    type_list = ["A", "AAAA", "MX", "NS", "TXT", "CNAME"]
    resolver = dns.resolver.Resolver(configure=False)
    resolver.nameservers = ["8.8.8.8", "1.1.1.1"]
    resolver.lifetime = 5.0
    Dns_resolve_list = {}

    for type in type_list:
        Dns_resolve_list[type] = [ ]
        try:
            reslove_dm = resolver.resolve(domain_name, type)
            for answers in reslove_dm:
                Dns_resolve_list[type].append(str(answers))
        except Exception as e:
            pass

    # for lists in type_list:
    #     ans = Dns_resolve_list.get(lists)        
    #     print(lists,":",ans)
    print("completed dns")
    return Dns_resolve_list