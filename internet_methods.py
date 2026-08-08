import requests
from bs4 import BeautifulSoup
import re
from constants import IMG_LINK

headers = {
    'User-Agent': 'project/1.1',
}


def get_p_text(url):
    req = requests.get(url, headers=headers).text
    soup = BeautifulSoup(req, 'html.parser')
    p_tag = [i.get_text() for i in soup.find_all() if i.name == 'p']
    return p_tag


def get_pure_text(p_tag):
    pure_text = ""
    for i in p_tag:
        if i != "\n" and i != "":
            pure_text += re.sub(r'([^a-zA-Z ]+?)', '', i)
    return pure_text


def get_the_text(url):
    lst = get_p_text(url)
    pure_text = get_pure_text(lst)
    return pure_text



def get_all_images(url):
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")
    img_tags = [i for i in soup.find_all() if i.name == "img"]
    urls = [i["src"] for i in img_tags]

    return urls

def download_picture(url):
    data = requests.get(url, headers=headers).content
    f = open('img.jpg', 'wb')
    f.write(data)
    f.close()

