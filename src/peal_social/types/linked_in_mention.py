from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class LinkedInMention(BaseModel):
    """A LinkedIn organization page mentioned inside a post.

    :param name: name
    :type name: str
    :param urn: urn
    :type urn: str
    """

    name: str
    urn: str
