"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#InboundCrossClusterSearchConnectionStatusCode``."""

from typing import Literal, TypeAlias, cast

InboundCrossClusterSearchConnectionStatusCode: TypeAlias = Literal[
    "PENDING_ACCEPTANCE",
    "APPROVED",
    "REJECTING",
    "REJECTED",
    "DELETING",
    "DELETED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> InboundCrossClusterSearchConnectionStatusCode:
    return cast(InboundCrossClusterSearchConnectionStatusCode, data)
