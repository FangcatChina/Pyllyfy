import socket
import json
import requests as re
from urllib.parse import urljoin, urlparse

def normalize_url(url,path):
    return urljoin(url,path)



def connect(addr,username,password):
    url = normalize_url(addr,"/login/cellphone?phone="+username+"&captcha="+password)
    print(url)
    print(re.post(url))

def get_Code(addr,phone):
    url = normalize_url(addr,"/captcha/sent?phone="+phone)
    print(url)
    print(re.post(url))

def get_QRCode(addr):
    url_key = normalize_url(addr,"/login/qr/key")
    key = re.post(url_key).json()
    print(url_key)
    url = normalize_url(addr,"login/qr/create?qrimg=1&key="+key["data"]["unikey"])
    qr = re.post(url).json()
    print(url)
    img = qr["data"]["qrimg"]
    return [img,key["data"]["unikey"]]

def get_QRStatus(addr,key):
    url = normalize_url(addr,"/login/qr/check?key="+key)
    print(url)
    res  = re.post(url).json
    print(res)
