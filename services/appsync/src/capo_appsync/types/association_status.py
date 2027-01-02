"""Generated from Smithy shape ``com.amazonaws.appsync#AssociationStatus``."""

from typing import Literal, TypeAlias, cast

AssociationStatus: TypeAlias = Literal[
    "PROCESSING",
    "FAILED",
    "SUCCESS",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AssociationStatus:
    return cast(AssociationStatus, data)
