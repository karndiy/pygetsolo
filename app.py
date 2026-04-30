import os
import requests
import time
import random

def auto_download_with_delay(base_url):
    root_folder = "solo-leveling"
    ep_num = 1
    
    while True:
        ep_str = f"ep{ep_num:04d}"
        ep_folder = os.path.join(root_folder, ep_str)
        found_any_in_ep = False
        img_num = 1
        
        while True:
            file_name = f"solo-leveling-{ep_str}_{img_num}.jpg"
            url = f"{base_url}{file_name}"
            
            try:
                # 1. Randomized Delay: Wait 3 to 10 seconds before the request
                wait_time = random.uniform(3, 10)
                print(f"Waiting {wait_time:.2f}s before fetching {file_name}...")
                time.sleep(wait_time)
                
                response = requests.get(url, stream=True, timeout=10)
                
                if response.status_code == 404:
                    print(f"No more images for {ep_str}.")
                    break
                
                if response.status_code == 200:
                    if not os.path.exists(ep_folder):
                        os.makedirs(ep_folder)
                    
                    save_path = os.path.join(ep_folder, file_name)
                    with open(save_path, 'wb') as f:
                        for chunk in response.iter_content(1024):
                            f.write(chunk)
                    
                    print(f"Successfully saved: {file_name}")
                    found_any_in_ep = True
                    img_num += 1
                else:
                    break
                    
            except Exception as e:
                print(f"Error: {e}")
                break

        if not found_any_in_ep:
            print("Finished! No further episodes found.")
            break
        
        ep_num += 1

# Configuration
BASE_URL = "https://thebullyproject.com/img/backcat/"
auto_download_with_delay(BASE_URL)