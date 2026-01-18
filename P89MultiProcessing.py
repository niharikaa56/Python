import multiprocessing
import requests

def download_file(url):
    filename = url.split("/")[-1]
    print(f"Starting {filename}")
    response = requests.get(url)
    with open(filename, "wb") as f:
        f.write(response.content)
    print(f"Finished {filename}")

if __name__ == "__main__":
    urls = [
        "https://images.pexels.com/photos/414612/pexels-photo-414612.jpeg",
        "https://images.pexels.com/photos/34950/pexels-photo.jpg",
        "https://images.pexels.com/photos/1103970/pexels-photo-1103970.jpeg"
    ]

    processes = []

    for url in urls:
        p = multiprocessing.Process(target=download_file, args=(url,))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    print("All downloads completed.")
