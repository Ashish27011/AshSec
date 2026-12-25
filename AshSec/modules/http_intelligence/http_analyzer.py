import requests
import time

def show_http(url_a):

    try:
        s_time = time.time()
        http_response = requests.get(url_a, timeout=3)
        e_time = time.time()
        scanner_response = {}


        response_time = e_time - s_time

        # cookie_scanner = http_response.raw.headers.getlist("Set-Cookie")

        scanner_response.update({
            "Target" : http_response.url,
            "Status Code" : http_response.status_code,
            "Content Type": http_response.headers.get("Content-Type"),
            "Response Time": f"{response_time}s",
            "Server": http_response.headers.get("Server"),
            "Content-Type": http_response.headers.get("Content-Type"),
            "Cache-Control": http_response.headers.get("Cache-Control")
        })

        cookie_parser_response = {}

        Set_cookie = http_response.raw.headers.getlist("Set-Cookie")
        count = 0
        for count, cookie in enumerate(Set_cookie, start=1):
            cookie_parser_response[str(count)] = [part.strip() for part in cookie.split(";")]


        # print(scanner_response)
        # print("")
        # print(cookie_parser_response)
        print("completed http intelligence") 
        return http_response, scanner_response, cookie_parser_response
    except Exception as e:
        pass
      
