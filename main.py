from operator import itemgetter
from re import A
import torch
import matplotlib.pyplot as plt

words = open('names.txt').read().splitlines()
N = torch.zeros((27, 27), dtype=torch.int32)
chars = sorted(list(set(''.join(words))))
stoi = { c:i+1 for i, c in enumerate(chars) }
stoi['.'] = 0
itos = { i:c for c, i in stoi.items() }

for w in words:
    w = ['.'] + list(w) + ['.']

    for c1, c2 in zip(w, w[1:]):
        N[stoi[c1], stoi[c2]] += 1 

#plt.imshow(N)
#plt.show()
#p = torch.rand(3, generator=g)

g = torch.Generator().manual_seed(2147483647)

def generate(N, g):
    out = []
    ix = 0
    while True:
        p = N[ix]
        p = p/p.sum()
        ix = torch.multinomial(p, num_samples=1, replacement=True, generator=g).item()
        if ix == 0: break
        out.append(itos[ix])
    return ''.join(out) 

for i in range(10):
    print(generate(N, g))