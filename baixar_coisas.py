from urllib.request import urlretrieve

url = input("digite a url\n")
nome = input("nome do arquivo\n")
ext = input(" extensão\n")
def download():
    urlretrieve(url,nome+'.'+ext)



download()
