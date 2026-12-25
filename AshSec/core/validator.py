from urllib.parse import urlparse
import ipaddress
import socket


def show_validator():
    while True:
        input_take = input("Enter IP/URL/Domain Name: ").strip()
        number = (1, 2, 3, 4, 5, 6, 7, 8, 9, 0)
        end_valid = (".com", ".in", ".org", ".net", ".me")

        for num in number:
            if input_take.startswith(str(num)):
                try:
                    ip_address = ipaddress.IPv4Address(input_take)
                    return input_take
                except ValueError:
                    continue

        if input_take.startswith("http"):
            try:
                validation = urlparse(input_take)
                if validation.scheme not in ["http", "https"]:
                    print("Invalid URL! Scheme Missing")
                    continue
                if not validation.hostname:
                    print("Invalid URL! Domain Missing")
                    continue
                else:
                    return input_take
            except Exception as e:
                print("ERROR OCCURE!", e)
                continue

        if "." not in input_take or " " in input_take:
            print("Error Occure!, Invalid Domain Name")
            continue

        for ends in end_valid:
            if input_take.endswith(ends):
                try:
                    ip = socket.gethostbyname(input_take)
                    return input_take
                except Exception as e:
                    print("Error Ocuure!", e)
                    break
        else:
            print("Error Occure!, Invalid Domain Extension")
