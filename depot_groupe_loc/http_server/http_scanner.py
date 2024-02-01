import requests

def scan_pages(port):
    base_url = "http://robotpi-{0}.enst.fr:"+str(port)

    for i in range(16, 101):
        url = base_url.format(i)
        try:
            response = requests.get(url, timeout=1)

            if response.status_code == 200:
                print(f"Page {url} existe.")
            else:
                print(f"Page {url} n'existe pas.")
        except:
            print(f"Page {url} is not reachable.")

        

if __name__ == "__main__":
    scan_pages(12000)
