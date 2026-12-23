from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .linked_in_mention import LinkedInMention
from .linked_in_visibility import LinkedInVisibility


class LinkedInOptions(BaseModel):
    """LinkedIn personal profile and company page publishing options.

    :param disable_reshare: disable_reshare, defaults to None
    :type disable_reshare: bool, optional
    :param document_title: document_title, defaults to None
    :type document_title: str, optional
    :param link_description: link_description, defaults to None
    :type link_description: str, optional
    :param link_title: link_title, defaults to None
    :type link_title: str, optional
    :param link_url: link_url, defaults to None
    :type link_url: str, optional
    :param mentions: mentions, defaults to None
    :type mentions: List[LinkedInMention], optional
    :param platform: Target platform: `linkedin`.
    :type platform: Any
    :param visibility: LinkedIn post visibility., defaults to None
    :type visibility: LinkedInVisibility, optional
    """

    disable_reshare: Optional[bool] = Field(
        validation_alias="disableReshare",
        serialization_alias="disableReshare",
        default=None,
    )
    document_title: Optional[str] = Field(
        validation_alias="documentTitle",
        serialization_alias="documentTitle",
        default=None,
    )
    link_description: Optional[str] = Field(
        validation_alias="linkDescription",
        serialization_alias="linkDescription",
        default=None,
    )
    link_title: Optional[str] = Field(
        validation_alias="linkTitle", serialization_alias="linkTitle", default=None
    )
    link_url: Optional[str] = Field(
        validation_alias="linkUrl", serialization_alias="linkUrl", default=None
    )
    mentions: Optional[List[LinkedInMention]] = Field(default=None)
    platform: Any = Field(description="Target platform: `linkedin`.")
    visibility: Optional[LinkedInVisibility] = Field(
        default=None, description="LinkedIn post visibility."
    )
