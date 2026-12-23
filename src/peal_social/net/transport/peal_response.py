from typing import TypeVar, Generic, List, Mapping, Union
from dataclasses import dataclass
from requests import Response
from requests.structures import CaseInsensitiveDict

T = TypeVar("T")


@dataclass
class PealMetadata:
    """
    Metadata for an HTTP response.

    :ivar headers: A case-insensitive copy of the HTTP response headers.
    :ivar status_code: The HTTP response status code.
    :type status_code: int
    """

    headers: "CaseInsensitiveDict[Union[str, List[str]]]"
    status_code: int

    def __init__(self, headers: Mapping[str, Union[str, List[str]]], status_code: int):
        self.headers = CaseInsensitiveDict(headers)
        self.status_code = status_code


@dataclass
class PealResponse(Generic[T]):
    """
    A wrapped HTTP response containing the response data, raw response, and metadata.

    :ivar data: The parsed response data.
    :type data: T
    :ivar raw: The raw Response object from the HTTP client.
    :type raw: Response
    :ivar metadata: The response metadata including headers and status code.
    :type metadata: PealMetadata
    """

    data: T
    raw: Response
    metadata: PealMetadata
