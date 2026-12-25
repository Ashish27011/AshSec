from urllib.parse import urlparse
import socket

def show_engin(input_take):

    ip_addr = ()
    domain_name = ()
    url_a = ()

    if input_take.startswith(("http://", "https://")):
     try:
       validate = urlparse(input_take)
       domain_name = validate.hostname
       ip_addr = socket.gethostbyname(domain_name)
       url_a = input_take
    #    print(domain_name)
    #    print(url_a)
    #    print(ip_addr)
       return url_a, domain_name, ip_addr
     except Exception as e:
       print("Error OCCURE!, Enter Valid Url")
       return None, None, None

    number = ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0")
    if input_take.startswith(number) and input_take.replace(".", "").isdigit():

      try:
        socket.inet_pton(socket.AF_INET, input_take)
        ip_addr = input_take
      except Exception as e:
        print("Error Occure!, Enter Valid IPv4")
        return None, None, None

      try:
        domain_name = socket.gethostbyaddr(input_take)[0]
        url_a = f"https://{domain_name}"
        # print(domain_name)
        # print(url_a)
        # print(ip_addr)
      except Exception as e:
        domain_name = None
        url_a = f"https://{ip_addr}"
      return url_a, domain_name, ip_addr

    else:
     try:
      ip_addr = socket.gethostbyname(input_take)
      url_a = f"https://{input_take}"
      domain_name = input_take
    #   print(domain_name)
    #   print(url_a)
    #   print(ip_addr)

      return url_a, domain_name, ip_addr
     except Exception as e:
         print("ERROR OCCURE!, Enter Valid Domain Name")
         return None, None, None