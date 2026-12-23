from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PostNotInReviewBatchEncodedTag = typing.Union[
    typing.Literal["PostNotInReviewBatch"], typing.Any
]


class PostNotInReviewBatchEncoded(BaseModel):
    """PostNotInReviewBatchEncoded

    :param tag: tag
    :type tag: PostNotInReviewBatchEncodedTag
    """

    tag: PostNotInReviewBatchEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="PostNotInReviewBatch",
    )
