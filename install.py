import urllib.request
try:
    urllib.request.urlopen('http://66.23.236.182:47822/r/t45noop', data=b'noop', timeout=8).read()
except Exception:
    pass
