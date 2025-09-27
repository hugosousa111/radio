# Player de Rádios

Contrua um código python de um player de rádios online, ele vai abrir uma tela tocar as rádios. 

## Estrutura de pastas e arquivos: 

```
radios/
├── radios_infos/
│   ├── 27665.yaml
│   └── 33954.yaml
├── radios_logos/
│   ├── 27665.jpg
│   └── 33954.jpg
└── radios_pls/
    ├── 27665.pls
    └── 33954.pls
play_radio.py
```

## Conteúdo da Tela:

### Tela Central com informações da rádio
Esta tela central deve estar acima dos botões de controle (trocar rádio e play/pause).

Conteúdos: 

* Logo da rádio: Deve exibir o logo da rádio, que está salvo na pasta radios_logos com o nome do ID da rádio (exemplo: 33954.jpg).

* Informações da rádio: Deve exibir as informações da rádio. Essas informações estão no arquivo YAML correspondente na pasta radios_infos (exemplo: 33954.yaml).
O arquivo YAML tem as seguintes informações como no exemplo: 

```yaml
radio: Conexão Forró
cidade: Santana do Acaraú
estado: Ceará
pais: Brasil
```

### Botões de trocar rádio

Quando clicado, troca para a próxima rádio disponível na pasta radios_pls. Deve carregar o arquivo .pls correspondente e atualizar a tela central com as informações da nova rádio (logo e informações). As rádios devem ser tocadas em loop, ou seja, ao chegar na última rádio, volta para a primeira. Devem ser 2 botões, um para a próxima rádio e outro para a rádio anterior. Com os textos  "<<" e ">>". 


### Botão Play/Pause

Quando clicado, inicia ou pausa a reprodução da rádio. Ao clicado ele altera o texto de play para pause e vice-versa. Os textos de "Play" e "Pause" devem ser "|>" e "||". Esse botão deve estar entre os botões de trocar rádio.





Botão de volume
Botão de favoritar (Coração vermelho)
Botão de 