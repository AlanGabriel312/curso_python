#%%

import requests

from tqdm import tqdm as progresso

import pandas as pd

ceps = {
    "60310058",
    "60310440"
}

url = "https://viacep.com.br/ws/{cep}/json/"

dados=[]

for i in progresso(ceps):
    resposta= requests.get(url.format(cep=i))

    if resposta.status_code == 200:
        dados.append(resposta.text)


dataset = pd.DataFrame(dados)
print(dataset)


# %%
