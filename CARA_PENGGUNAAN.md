# Cara Menggunakan Python Requests

## Instalasi

Pertama, install library requests:

```bash
pip install -r requirements.txt
```

Atau install langsung:

```bash
pip install requests
```

## Menjalankan Code

1. Buka file `requests_example.py`
2. Uncomment fungsi yang ingin dicoba di bagian `if __name__ == "__main__"`
3. Jalankan:

```bash
python requests_example.py
```

## Contoh-contoh yang Tersedia

### 1. GET Request
- `get_request_simple()` - GET request sederhana
- `get_request_with_params()` - GET dengan query parameters

### 2. POST Request
- `post_request_json()` - POST dengan JSON data
- `post_request_form_data()` - POST dengan form data

### 3. Headers
- `request_with_headers()` - Request dengan custom headers

### 4. PUT & DELETE
- `put_request()` - Update data dengan PUT
- `delete_request()` - Hapus data dengan DELETE

### 5. Error Handling
- `request_with_timeout()` - Request dengan timeout
- `request_with_retry()` - Request dengan retry otomatis

### 6. Download & Upload
- `download_file()` - Download file dari URL
- `upload_file()` - Upload file ke server

### 7. Session
- `use_session()` - Menggunakan session untuk maintain cookies

## Contoh Penggunaan Cepat

```python
import requests

# GET request sederhana
response = requests.get('https://api.github.com')
print(response.json())

# POST request dengan JSON
data = {'title': 'Test', 'body': 'Content'}
response = requests.post('https://jsonplaceholder.typicode.com/posts', json=data)
print(response.json())

# GET dengan parameters
params = {'q': 'python'}
response = requests.get('https://api.github.com/search/repositories', params=params)
print(response.json())
```

## Error Handling

Selalu gunakan try-except untuk menangani error:

```python
try:
    response = requests.get('https://api.example.com', timeout=5)
    response.raise_for_status()  # Raise error jika status code 4xx atau 5xx
    data = response.json()
except requests.exceptions.Timeout:
    print("Request timeout!")
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
```

## Tips

1. Gunakan **timeout** untuk menghindari request yang hang
2. Gunakan **session** jika melakukan multiple requests ke server yang sama
3. Gunakan **headers** untuk authentication atau custom settings
4. Selalu handle **exceptions** untuk error handling yang baik
5. Gunakan **stream=True** untuk download file besar

## Dokumentasi Lengkap

Untuk dokumentasi lengkap, kunjungi: https://requests.readthedocs.io/
