# BrewStation Plugin para CraftBeerPi 5

Plugin que fornece um sistema de menu com suporte a subplugins. O BrewStation adiciona um item no menu lateral e permite que outros plugins se registrem como subitens (dropdowns).

## ✅ Características

- ✅ Item de menu no menu lateral (via API)
- ✅ Sistema de registro de subplugins
- ✅ API REST para listar subplugins
- ✅ Suporte a ícones e ordenação de subplugins
- ✅ **Totalmente separado da estrutura do CraftBeerPi5**
- ✅ Serve seus próprios arquivos estáticos
- ✅ **Não modifica o projeto craftbeerpi5-ui**

## 📋 Requisitos

- CraftBeerPi 5 instalado
- Python 3.8+

## 🚀 Instalação

### Desenvolvimento (modo edição)

```bash
cd cbpi5_brewstation
pip install -e .
```

### Instalação normal

```bash
cd cbpi5_brewstation
pip install .
```

## 📝 Como Funciona

### 1. Backend (Python)

O plugin BrewStation:
- Registra endpoints API em `/api/brewstation/*`
- Serve arquivos estáticos em `/brewstation/static/*`
- Gerencia o registro de subplugins
- Fornece API para o frontend consultar subplugins

### 2. Frontend (Menu Lateral)

O menu lateral do CraftBeerPi 5 foi atualizado para suportar **dropdowns genéricos**. Ele:
- Consulta `/api/brewstation/subplugins` para obter subplugins
- Renderiza dropdowns automaticamente quando há subitens
- **Não tem código específico do BrewStation** - funciona com qualquer plugin que forneça subitens via API

### 3. Página do BrewStation

O BrewStation serve sua própria página HTML em `/brewstation/` que:
- Lista todos os subplugins registrados
- Mostra informações sobre cada subplugin
- Atualiza automaticamente

## 🔌 Como Criar um Subplugin

### 1. Estrutura Básica

```
cbpi5_brewstation_subplugin_exemplo/
├── setup.py
└── cbpi5_brewstation_subplugin_exemplo/
    ├── __init__.py
    └── config.yaml
```

### 2. Código do Subplugin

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

### 3. Parâmetros do register_subplugin()

- **name** (str): Nome único do subplugin
- **path** (str): Caminho da rota (deve começar com `/brewstation/`)
- **label** (str): Label exibido no menu dropdown
- **icon** (str, opcional): Nome do ícone Material-UI (ex: "Info", "Settings", "Dashboard")
- **order** (int, opcional): Ordem de exibição no menu (menor = mais acima, padrão: 999)

## 🌐 API

### GET /api/brewstation/subplugins

Retorna lista de subplugins registrados.

**Response:**
```json
{
  "subplugins": [
    {
      "name": "exemplo",
      "path": "/brewstation/exemplo",
      "label": "Exemplo",
      "icon": "Info",
      "order": 1
    }
  ]
}
```

### GET /api/brewstation/info

Retorna informações sobre o BrewStation.

**Response:**
```json
{
  "name": "BrewStation",
  "version": "1.0.0",
  "subplugins_count": 1,
  "subplugins": [...]
}
```

### GET /brewstation/

Serve a página HTML do BrewStation.

## 🎨 Adicionando ao Menu Lateral

Para que o BrewStation apareça no menu lateral do CraftBeerPi 5, você precisa adicionar manualmente a rota em `craftbeerpi5-ui/cbpi5ui/src/config/routes.js`:

```javascript
import LocalBarIcon from '@material-ui/icons/LocalBar';

// No array routes, adicione:
{
  path: '/brewstation',
  component: () => {
    // Redirecionar para a página do plugin ou usar iframe
    window.location.href = '/brewstation/';
    return null;
  },
  exact: true,
  menuItem: true,
  menuLabel: 'BrewStation',
  menuIcon: LocalBarIcon,
  menuOrder: 3.5,
},
```

**Nota:** Esta é a única modificação necessária no projeto principal, e é opcional. O BrewStation funciona perfeitamente acessando `/brewstation/` diretamente.

## 🔧 Desenvolvimento

### Estrutura do Projeto

```
cbpi5_brewstation/
├── setup.py
├── README.md
├── requirements.txt
└── cbpi5_brewstation/
    ├── __init__.py
    ├── config.yaml
    └── static/
        └── index.html
```

## 📚 Modificações no CraftBeerPi 5 UI

O único ajuste feito no `craftbeerpi5-ui` foi adicionar suporte genérico a dropdowns no componente `Menu.js`. Esta é uma **melhoria geral** que beneficia todo o sistema, não apenas o BrewStation.

**O que foi modificado:**
- `Menu.js`: Adicionado suporte genérico a dropdowns (qualquer plugin pode usar)
- **Nenhuma modificação específica do BrewStation**

**O que NÃO foi modificado:**
- ❌ Nenhum componente específico do BrewStation
- ❌ Nenhuma rota hardcoded do BrewStation
- ❌ Nenhuma dependência direta

## 📄 Licença

Este plugin segue a mesma licença do CraftBeerPi 5.
