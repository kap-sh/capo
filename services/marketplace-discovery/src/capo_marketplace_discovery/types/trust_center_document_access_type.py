"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterDocumentAccessType``."""

from typing import Literal, TypeAlias, cast

"""<p>Ways to access a trust center document.</p>"""
TrustCenterDocumentAccessType: TypeAlias = Literal[
    "DOWNLOAD",
    "VIEW",
    "REQUEST_ACCESS",
]


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterDocumentAccessType) -> str:
    return value


def deserialize_json(data: str) -> TrustCenterDocumentAccessType:
    return cast(TrustCenterDocumentAccessType, data)
