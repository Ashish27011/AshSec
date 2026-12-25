

def show_security_headers(http_response):


    try:

      list = ["Content-Security-Policy", "X-XSS-Protection", "X-Frame-Options", "X-Content-Type", "Referrer-Policy"] 
      result_security_heasers = { }
      for loop in list:
         if loop in http_response.headers:
            result_security_heasers[loop] = f"{loop} : [+] Present"
         else:
            result_security_heasers[loop] = f"{loop} : [-] Missing"

        #  answer = result_security_heasers.get(loop)
        #  print(answer)   


      return list, result_security_heasers 
    except Exception as e:
        pass