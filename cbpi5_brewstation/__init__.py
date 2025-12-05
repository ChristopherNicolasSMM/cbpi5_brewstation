# -*- coding: utf-8 -*-
"""
Plugin BrewStation para CraftBeerPi 5

Este plugin fornece um sistema de menu com suporte a subplugins.
Subplugins podem se registrar no BrewStation e aparecerão como
itens dropdown no menu lateral.
"""

from cbpi.api import *
import logging

logger = logging.getLogger(__name__)

# Registro global de subplugins
BREWSTATION_SUBPLUGINS = []


def register_subplugin(name, path, label, icon=None, order=999):
    """
    Registra um subplugin no BrewStation.
    
    Args:
        name: Nome único do subplugin
        path: Caminho da rota (ex: "/brewstation/subplugin1")
        label: Label exibido no menu
        icon: Nome do ícone Material-UI (opcional)
        order: Ordem de exibição no menu (menor = mais acima)
    
    Returns:
        bool: True se registrado com sucesso, False caso contrário
    """
    global BREWSTATION_SUBPLUGINS
    
    # Verificar se já existe um subplugin com o mesmo nome
    if any(sp["name"] == name for sp in BREWSTATION_SUBPLUGINS):
        logger.warning(f"Subplugin '{name}' já está registrado. Ignorando registro duplicado.")
        return False
    
    subplugin = {
        "name": name,
        "path": path,
        "label": label,
        "icon": icon,
        "order": order
    }
    BREWSTATION_SUBPLUGINS.append(subplugin)
    BREWSTATION_SUBPLUGINS.sort(key=lambda x: x["order"])
    logger.info(f"Subplugin '{name}' registrado no BrewStation (path: {path}, order: {order})")
    return True


def unregister_subplugin(name):
    """
    Remove um subplugin do registro.
    
    Args:
        name: Nome do subplugin a ser removido
    
    Returns:
        bool: True se removido com sucesso, False caso contrário
    """
    global BREWSTATION_SUBPLUGINS
    
    initial_count = len(BREWSTATION_SUBPLUGINS)
    BREWSTATION_SUBPLUGINS = [sp for sp in BREWSTATION_SUBPLUGINS if sp["name"] != name]
    
    if len(BREWSTATION_SUBPLUGINS) < initial_count:
        logger.info(f"Subplugin '{name}' removido do BrewStation")
        return True
    else:
        logger.warning(f"Subplugin '{name}' não encontrado para remoção")
        return False


def get_subplugins():
    """
    Retorna lista de subplugins registrados.
    
    Returns:
        list: Lista de dicionários com informações dos subplugins
    """
    return BREWSTATION_SUBPLUGINS.copy()


class BrewStationExtension(CBPiExtension):
    """
    Extensão principal do BrewStation.
    Gerencia o registro de subplugins e fornece API para o frontend.
    Serve seus próprios arquivos estáticos sem modificar o projeto principal.
    """
    
    def __init__(self, cbpi):
        super().__init__(cbpi)
        import os
        
        # Registrar rotas da API
        self.cbpi.register(self, "/brewstation")
        
        # Servir arquivos estáticos do plugin (se existirem)
        plugin_path = os.path.dirname(os.path.abspath(__file__))
        static_path = os.path.join(plugin_path, "static")
        
        if os.path.exists(static_path):
            # Registrar arquivos estáticos em /brewstation/static
            self.cbpi.app.router.add_static('/brewstation/static', static_path, show_index=False)
            logger.info(f"Arquivos estáticos do BrewStation servidos de: {static_path}")
        
        logger.info("BrewStation Extension inicializada")
    
    async def init(self):
        """
        Inicialização assíncrona.
        """
        logger.info("BrewStation Extension inicializada (async)")
    
    @request_mapping(path="/subplugins", method="GET", auth_required=False)
    async def get_subplugins(self, request):
        """
        Retorna lista de subplugins registrados.
        Usado pelo frontend para construir o menu.
        
        Response:
            {
                "subplugins": [
                    {
                        "name": "exemplo",
                        "path": "/brewstation/exemplo",
                        "label": "Exemplo",
                        "icon": "ExampleIcon",
                        "order": 1
                    },
                    ...
                ]
            }
        """
        from aiohttp import web
        subplugins = get_subplugins()
        return web.json_response(data={"subplugins": subplugins})
    
    @request_mapping(path="/info", method="GET", auth_required=False)
    async def get_info(self, request):
        """
        Retorna informações sobre o BrewStation.
        """
        from aiohttp import web
        info = {
            "name": "BrewStation",
            "version": "1.0.0",
            "subplugins_count": len(BREWSTATION_SUBPLUGINS),
            "subplugins": get_subplugins()
        }
        return web.json_response(data=info)
    
    @request_mapping(path="/", method="GET", auth_required=False)
    async def index(self, request):
        """
        Serve a página principal do BrewStation.
        """
        import os
        from aiohttp import web
        
        plugin_path = os.path.dirname(os.path.abspath(__file__))
        html_path = os.path.join(plugin_path, "static", "index.html")
        
        if os.path.exists(html_path):
            with open(html_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            return web.Response(text=html_content, content_type='text/html')
        else:
            return web.Response(
                text="<h1>BrewStation</h1><p>Plugin ativo. Acesse /api/brewstation/subplugins para ver os subplugins registrados.</p>",
                content_type='text/html'
            )


def setup(cbpi):
    """
    Função de setup do plugin BrewStation.
    Esta função é chamada durante a inicialização do CraftBeerPi.
    """
    cbpi.plugin.register("BrewStation", BrewStationExtension)
    logger.info("Plugin BrewStation carregado com sucesso")
