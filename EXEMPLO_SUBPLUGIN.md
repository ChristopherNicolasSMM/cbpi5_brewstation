# Exemplo de Subplugin para BrewStation

Este documento mostra como criar um subplugin que se registra no BrewStation.

## Estrutura do Subplugin

```
cbpi5_brewstation_subplugin_exemplo/
├── setup.py
├── README.md
└── cbpi5_brewstation_subplugin_exemplo/
    ├── __init__.py
    └── config.yaml
```

## Arquivos do Exemplo

### setup.py

```python
from setuptools import setup, find_packages

setup(
    name="cbpi5-brewstation-subplugin-exemplo",
    version="1.0.0",
    description="Exemplo de subplugin para BrewStation",
    author="Seu Nome",
    packages=find_packages(),
    install_requires=[
        "craftbeerpi5",
        "cbpi5-brewstation",
    ],
)
```

### cbpi5_brewstation_subplugin_exemplo/__init__.py

```python
# -*- coding: utf-8 -*-
from cbpi.api import *
import logging

logger = logging.getLogger(__name__)

# Importar função de registro do BrewStation
try:
    from cbpi5_brewstation import register_subplugin
except ImportError:
    logger.error("BrewStation não está instalado!")
    register_subplugin = None

class SubPluginExample(CBPiExtension):
    """
    Exemplo de subplugin do BrewStation.
    """
    
    def __init__(self, cbpi):
        super().__init__(cbpi)
        self.cbpi.register(self, "/brewstation/exemplo")
        logger.info("SubPlugin Example inicializado")
    
    @request_mapping(path="/data", method="GET", auth_required=False)
    async def get_data(self, request):
        from aiohttp import web
        return web.json_response(data={
            "message": "Dados do subplugin exemplo",
            "status": "ok"
        })

def setup(cbpi):
    """
    Registra o subplugin no BrewStation.
    """
    if register_subplugin:
        register_subplugin(
            name="exemplo",
            path="/brewstation/exemplo",
            label="Exemplo",
            icon="Info",  # Nome do ícone Material-UI
            order=1
        )
        cbpi.plugin.register("SubPluginExample", SubPluginExample)
        logger.info("SubPlugin Example registrado no BrewStation")
    else:
        logger.error("Não foi possível registrar subplugin: BrewStation não encontrado")
```

### cbpi5_brewstation_subplugin_exemplo/config.yaml

```yaml
name: BrewStation SubPlugin Exemplo
version: 5
active: true
```

## Componente React (Frontend)

Para criar a página React correspondente ao subplugin, adicione em `craftbeerpi5-ui/cbpi5ui/src/components/brewstation/exemplo/index.js`:

```javascript
import React, { useState, useEffect } from 'react';
import { Typography, Paper, makeStyles } from '@material-ui/core';

const useStyles = makeStyles((theme) => ({
  root: {
    padding: theme.spacing(3),
  },
}));

const BrewStationExemplo = () => {
  const classes = useStyles();
  const [data, setData] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch('/api/brewstation/exemplo/data');
        if (response.ok) {
          const result = await response.json();
          setData(result);
        }
      } catch (error) {
        console.error('Erro ao carregar dados:', error);
      }
    };

    fetchData();
  }, []);

  return (
    <Paper className={classes.root}>
      <Typography variant="h4" gutterBottom>
        Exemplo de Subplugin
      </Typography>
      {data && (
        <Typography variant="body1">
          {data.message}
        </Typography>
      )}
    </Paper>
  );
};

export default BrewStationExemplo;
```

E adicione a rota em `craftbeerpi5-ui/cbpi5ui/src/config/routes.js`:

```javascript
import BrewStationExemplo from '../components/brewstation/exemplo';

// No array routes:
{
  path: '/brewstation/exemplo',
  component: BrewStationExemplo,
  exact: true,
  menuItem: false, // Não aparece no menu principal, apenas no dropdown
},
```

## Instalação

1. Instale o BrewStation primeiro:
```bash
cd cbpi5_brewstation
pip install -e .
```

2. Instale o subplugin:
```bash
cd cbpi5_brewstation_subplugin_exemplo
pip install -e .
```

3. Reinicie o CraftBeerPi para carregar os plugins.

## Parâmetros do register_subplugin()

- **name** (str, obrigatório): Nome único do subplugin
- **path** (str, obrigatório): Caminho da rota (deve começar com `/brewstation/`)
- **label** (str, obrigatório): Label exibido no menu dropdown
- **icon** (str, opcional): Nome do ícone Material-UI (ex: "Info", "Settings", "Dashboard")
- **order** (int, opcional): Ordem de exibição no menu (menor = mais acima, padrão: 999)

## Ícones Disponíveis

Alguns ícones comuns do Material-UI que podem ser usados:
- "Info"
- "Settings"
- "Dashboard"
- "Timeline"
- "Power"
- "CloudUpload"
- "Computer"
- "Ballot"
- "DeveloperBoard"
- "LocalBar"

Ou qualquer outro ícone do Material-UI (sem o prefixo `@material-ui/icons/`).

