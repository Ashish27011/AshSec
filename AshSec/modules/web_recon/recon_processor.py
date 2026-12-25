import requests
from urllib.parse import urlparse
import time

def show_recon(url_a, common_paths):
   print("")

   page_count = 0
   total_paths_count = 0
   recon_result = { }
   recon_count_result = { }
   s_time = time.time()
   for path_list in common_paths:


    try:    
        
       path_list = path_list.strip()
       final_url = f"{url_a}{path_list}"

       
       url_validator = requests.get(final_url, timeout=5)
       

       
       total_paths_count += 1
       
       if url_validator.status_code in [200, 301, 302, 401, 403]:
         #  print(f"{path_list}   : {url_validator.status_code}")
          page_count += 1
          recon_result[path_list] = f"{final_url} : {url_validator.status_code}"
       else:
          pass   
       

    except Exception as e:
        pass

   e_time = time.time()    
   response_time = e_time - s_time 

   # print("Total Found Paths :", page_count)
   # print("Total paths :", total_paths_count)   
   recon_count_result.update({
      "descovered_path" : page_count,
      "total_checked_path" : total_paths_count,
      "response_time" : f"{response_time}s"
   })     
   # for loop in common_paths:
   #  print(recon_result.get(loop))
   # print("")
   # print(recon_count_result)
   print("completed web recon")
   return recon_result, recon_count_result