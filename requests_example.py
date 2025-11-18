"""
Python Requests - Contoh Penggunaan
Berbagai contoh untuk melakukan HTTP requests menggunakan library requests
"""

import requests
import json


# ============================================
# 1. GET REQUEST - Mengambil data
# ============================================
def get_request_simple():
    """GET request sederhana"""
    try:
        response = requests.get('https://api.github.com')

        # Cek status code
        print(f"Status Code: {response.status_code}")

        # Tampilkan response
        print("Response:")
        print(json.dumps(response.json(), indent=2))

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def get_request_with_params():
    """GET request dengan parameters"""
    try:
        # Parameters bisa dikirim sebagai dictionary
        params = {
            'q': 'python requests',
            'sort': 'stars',
            'order': 'desc'
        }

        response = requests.get(
            'https://api.github.com/search/repositories',
            params=params
        )

        if response.status_code == 200:
            data = response.json()
            print(f"Total repositories found: {data['total_count']}")
            print(f"First result: {data['items'][0]['name']}")

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


# ============================================
# 2. POST REQUEST - Mengirim data
# ============================================
def post_request_json():
    """POST request dengan JSON data"""
    try:
        url = 'https://jsonplaceholder.typicode.com/posts'

        # Data yang akan dikirim
        data = {
            'title': 'Test Post',
            'body': 'Ini adalah contoh POST request',
            'userId': 1
        }

        # Kirim POST request dengan JSON
        response = requests.post(url, json=data)

        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def post_request_form_data():
    """POST request dengan form data"""
    try:
        url = 'https://httpbin.org/post'

        # Data form
        form_data = {
            'username': 'testuser',
            'password': 'testpass',
            'email': 'test@example.com'
        }

        # Kirim POST request dengan form data
        response = requests.post(url, data=form_data)

        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


# ============================================
# 3. REQUEST DENGAN HEADERS
# ============================================
def request_with_headers():
    """Request dengan custom headers"""
    try:
        url = 'https://api.github.com/users/github'

        headers = {
            'User-Agent': 'Mozilla/5.0',
            'Accept': 'application/json',
            'Authorization': 'Bearer YOUR_TOKEN_HERE'  # Jika perlu auth
        }

        response = requests.get(url, headers=headers)

        print(f"Status Code: {response.status_code}")
        print("Response Headers:")
        print(dict(response.headers))

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


# ============================================
# 4. PUT & DELETE REQUESTS
# ============================================
def put_request():
    """PUT request untuk update data"""
    try:
        url = 'https://jsonplaceholder.typicode.com/posts/1'

        data = {
            'id': 1,
            'title': 'Updated Title',
            'body': 'Updated body',
            'userId': 1
        }

        response = requests.put(url, json=data)

        print(f"Status Code: {response.status_code}")
        print("Updated data:")
        print(json.dumps(response.json(), indent=2))

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def delete_request():
    """DELETE request untuk hapus data"""
    try:
        url = 'https://jsonplaceholder.typicode.com/posts/1'

        response = requests.delete(url)

        print(f"Status Code: {response.status_code}")
        print("Delete successful" if response.status_code == 200 else "Delete failed")

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


# ============================================
# 5. ERROR HANDLING & TIMEOUT
# ============================================
def request_with_timeout():
    """Request dengan timeout"""
    try:
        # Timeout dalam detik (connect timeout, read timeout)
        response = requests.get(
            'https://api.github.com',
            timeout=(3, 10)
        )

        print(f"Status Code: {response.status_code}")
        return response

    except requests.exceptions.Timeout:
        print("Request timeout!")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def request_with_retry():
    """Request dengan retry mechanism"""
    from requests.adapters import HTTPAdapter
    from requests.packages.urllib3.util.retry import Retry

    # Setup retry strategy
    retry_strategy = Retry(
        total=3,  # Total retry attempts
        backoff_factor=1,  # Wait 1, 2, 4 seconds between retries
        status_forcelist=[429, 500, 502, 503, 504]
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)

    # Create session with retry
    session = requests.Session()
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    try:
        response = session.get('https://api.github.com')
        print(f"Status Code: {response.status_code}")
        return response
    except requests.exceptions.RequestException as e:
        print(f"Error after retries: {e}")
        return None


# ============================================
# 6. DOWNLOAD FILE
# ============================================
def download_file():
    """Download file dari URL"""
    try:
        url = 'https://www.python.org/static/img/python-logo.png'

        response = requests.get(url, stream=True)

        if response.status_code == 200:
            with open('python-logo.png', 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print("File downloaded successfully!")
        else:
            print(f"Download failed with status code: {response.status_code}")

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


# ============================================
# 7. UPLOAD FILE
# ============================================
def upload_file():
    """Upload file"""
    try:
        url = 'https://httpbin.org/post'

        # Buka file untuk diupload
        files = {
            'file': open('example.txt', 'rb')  # Pastikan file ada
        }

        response = requests.post(url, files=files)

        print(f"Status Code: {response.status_code}")
        print("Upload successful!")

        return response
    except FileNotFoundError:
        print("File not found!")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


# ============================================
# 8. SESSION - Maintain cookies
# ============================================
def use_session():
    """Menggunakan session untuk maintain cookies"""
    session = requests.Session()

    try:
        # Login atau request pertama
        session.post('https://httpbin.org/cookies/set/sessionid/123456')

        # Request berikutnya akan tetap menggunakan cookie yang sama
        response = session.get('https://httpbin.org/cookies')

        print("Cookies:")
        print(json.dumps(response.json(), indent=2))

        return response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None
    finally:
        session.close()


# ============================================
# MAIN - Contoh penggunaan
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("CONTOH PENGGUNAAN PYTHON REQUESTS")
    print("=" * 50)

    # Uncomment untuk mencoba fungsi-fungsi di bawah:

    # 1. GET Request
    print("\n1. GET Request Simple:")
    # get_request_simple()

    print("\n2. GET Request dengan Parameters:")
    # get_request_with_params()

    # 2. POST Request
    print("\n3. POST Request dengan JSON:")
    # post_request_json()

    print("\n4. POST Request dengan Form Data:")
    # post_request_form_data()

    # 3. Headers
    print("\n5. Request dengan Custom Headers:")
    # request_with_headers()

    # 4. PUT & DELETE
    print("\n6. PUT Request:")
    # put_request()

    print("\n7. DELETE Request:")
    # delete_request()

    # 5. Error Handling
    print("\n8. Request dengan Timeout:")
    # request_with_timeout()

    print("\n9. Request dengan Retry:")
    # request_with_retry()

    # 6. Download
    print("\n10. Download File:")
    # download_file()

    # 7. Session
    print("\n11. Menggunakan Session:")
    # use_session()

    print("\n" + "=" * 50)
    print("Uncomment fungsi yang ingin dicoba!")
    print("=" * 50)
