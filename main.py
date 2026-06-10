import requests
from BibGeral import BibGeral
from bs4 import BeautifulSoup
from time import sleep

url = 'https://blog.nubank.com.br/cdi-2021/'

#url = 'https://cvmweb.cvm.gov.br/swb/default.asp?sg_sistema=fundosreg'

rsp = requests.get(url)

sleep(1)

obj_bs = BeautifulSoup(rsp.content, "html.parser")

#print(obj_bs.prettify())

post = obj_bs.find("figure", attrs={"class": "wp-block-table"})
tab = []
colpar = ""
colimpar = ""
heads = True
for idx, td in enumerate(post.find_all('td')):

    if (idx % 2) == 0:
        colpar = td.text
    else:
        if not heads:
            colimpar = BibGeral.text2value(td.text, dotdecimal=",")
        else:
            colimpar = td.text

        tab.append([colpar, colimpar])
        heads = False


print(tab)


#print(post)
