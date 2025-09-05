import threading
import time
import requests

def download_image(url, image_name):
    print(f'[{threading.current_thread().name}] starting download of {image_name}')
    try:
        response = requests.get(url, timeout=5)
        with open(image_name, 'wb') as f:
            f.write(response.content)
        print(f'[{threading.current_thread().name}] finished download of {image_name}')
    except requests.RequestException as e:
        print(f'[{threading.current_thread().name}] Error downloading {image_name}: {e}')
        
#URLs of ejample
urls = [
    "https://www.python.org/static/community_logos/python-logo-only.png",
    "https://www.djangoproject.com/m/img/logos/django-logo-positive.png",
    "https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/ISO_C%2B%2B_Logo.svg/1200px-ISO_C%2B%2B_Logo.svg.png",
    "https://upload.wikimedia.org/wikipedia/commons/6/6a/JavaScript-logo.png",
    "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Python-logo-notext.svg/1024px-Python-logo-notext.svg.png"
]

threads = []
start_time = time.time()

for i, url in enumerate(urls):
    image_name = f'image_{i+1}.png'
    thread = threading.Thread(target=download_image, args=(url, image_name), name=f'Thread-{i+1}')
    threads.append(thread)
    thread.start()
    
# Wait for all threads to finish
for thread in threads:
    thread.join()
    
end_time = time.time()
print(f'\nAll the downloads have finished. Total time: {end_time - start_time:.f2} segundos.')