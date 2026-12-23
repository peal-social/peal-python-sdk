from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .api_scope import ApiScope


class GetKeysWorkspacesResponseApiKeysValue(BaseModel):
    """GetKeysWorkspacesResponseApiKeysValue

    :param label: label
    :type label: str
    :param prefix: prefix
    :type prefix: str
    :param scopes: scopes
    :type scopes: List[ApiScope]
    """

    label: str
    prefix: str
    scopes: List[ApiScope]


class GetKeysWorkspacesResponseOauthClientsValue(BaseModel):
    """GetKeysWorkspacesResponseOauthClientsValue

    :param client_id: client_id
    :type client_id: str
    :param client_name: client_name
    :type client_name: str
    :param scopes: scopes
    :type scopes: List[ApiScope]
    """

    client_id: str = Field(validation_alias="clientId", serialization_alias="clientId")
    client_name: str = Field(
        validation_alias="clientName", serialization_alias="clientName"
    )
    scopes: List[ApiScope]


class GetKeysWorkspacesResponse(BaseModel):
    """GetKeysWorkspacesResponse

    :param api_keys: api_keys
    :type api_keys: Dict[str, GetKeysWorkspacesResponseApiKeysValue]
    :param oauth_clients: oauth_clients
    :type oauth_clients: Dict[str, GetKeysWorkspacesResponseOauthClientsValue]
    """

    api_keys: Dict[str, GetKeysWorkspacesResponseApiKeysValue] = Field(
        validation_alias="apiKeys", serialization_alias="apiKeys"
    )
    oauth_clients: Dict[str, GetKeysWorkspacesResponseOauthClientsValue] = Field(
        validation_alias="oauthClients", serialization_alias="oauthClients"
    )
