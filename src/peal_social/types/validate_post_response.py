from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .social_platform import SocialPlatform


class ValidatePostResponseIssuesItem(BaseModel):
    """ValidatePostResponseIssuesItem

    :param code: code
    :type code: str
    :param message: message
    :type message: str
    :param part_index: part_index
    :type part_index: int
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param target_id: target_id
    :type target_id: str
    """

    code: str
    message: str
    part_index: int = Field(
        validation_alias="partIndex", serialization_alias="partIndex"
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    target_id: str = Field(validation_alias="targetId", serialization_alias="targetId")


class ValidatePostResponseWarningsItem(BaseModel):
    """ValidatePostResponseWarningsItem

    :param code: code
    :type code: str
    :param message: message
    :type message: str
    :param part_index: part_index
    :type part_index: int
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param target_id: target_id
    :type target_id: str
    """

    code: str
    message: str
    part_index: int = Field(
        validation_alias="partIndex", serialization_alias="partIndex"
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    target_id: str = Field(validation_alias="targetId", serialization_alias="targetId")


class ValidatePostResponse(BaseModel):
    """Pre-flight validation report without mutating state or dispatching upstream calls.

    :param issues: issues
    :type issues: List[ValidatePostResponseIssuesItem]
    :param valid: valid
    :type valid: bool
    :param warnings: warnings
    :type warnings: List[ValidatePostResponseWarningsItem]
    """

    issues: List[ValidatePostResponseIssuesItem]
    valid: bool
    warnings: List[ValidatePostResponseWarningsItem]
