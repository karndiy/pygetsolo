import os
import requests
import time
import random

def auto_download_with_resume(base_url):
    root_folder = "solo-leveling"
    if not os.path.exists(root_folder):
        os.makedirs(root_folder)

    # กำหนด Headers เพื่อป้องกันการโดน block
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    ep_num = 1
    
    while True:
        ep_str = f"ep{ep_num:04d}"
        ep_folder = os.path.join(root_folder, ep_str)
        found_any_in_ep = False
        img_num = 1
        
        # ตรวจสอบว่าถ้าโฟลเดอร์นี้ไม่มีอยู่จริง แปลว่ายังไม่เคยโหลดตอนปัจจุบัน 
        # (หรือโหลดตอนก่อนหน้าเสร็จหมดแล้ว)
        
        while True:
            file_name = f"solo-leveling-{ep_str}_{img_num}.jpg"
            url = f"{base_url}{file_name}"
            save_path = os.path.join(ep_folder, file_name)

            # --- ส่วนที่อัปเกรด: ตรวจสอบไฟล์เดิม ---
            if os.path.exists(save_path):
                print(f"Skipping: {file_name} (Already exists)")
                found_any_in_ep = True
                img_num += 1
                continue 
            
            try:
                # Randomized Delay เฉพาะตอนที่จะโหลดจริงเท่านั้น
                wait_time = random.uniform(2, 5) 
                print(f"Waiting {wait_time:.2f}s before fetching {file_name}...")
                time.sleep(wait_time)
                
                response = requests.get(url, headers=headers, stream=True, timeout=15)
                
                if response.status_code == 404:
                    print(f"No more images for {ep_str} (Finished or not found).")
                    break
                
                if response.status_code == 200:
                    if not os.path.exists(ep_folder):
                        os.makedirs(ep_folder)
                    
                    with open(save_path, 'wb') as f:
                        for chunk in response.iter_content(1024):
                            f.write(chunk)
                    
                    print(f"Successfully saved: {file_name}")
                    found_any_in_ep = True
                    img_num += 1
                else:
                    print(f"Stopped at {file_name} due to status code: {response.status_code}")
                    break
                    
            except Exception as e:
                print(f"Error occurred: {e}")
                # ถ้าเน็ตหลุด ให้ลองข้ามไปตอนถัดไปหรือหยุดรอ
                time.sleep(10)
                break

        # ถ้าวนหาใน Ep นั้นแล้วไม่เจอภาพแรกเลย แปลว่าจบชุดข้อมูลแล้ว
        if not found_any_in_ep and ep_num > 1:
            # ตรวจสอบซ้ำอีกที เผื่อว่าชื่อตอนไม่ได้เรียงกัน (เช่นข้ามเลข)
            # ในที่นี้ถ้าไม่เจอเลยจะถือว่าจบโปรแกรม
            print("Finished! No further episodes found.")
            break
        
        ep_num += 1

# Configuration
BASE_URL = "https://thebullyproject.com/img/backcat/"
auto_download_with_resume(BASE_URL)