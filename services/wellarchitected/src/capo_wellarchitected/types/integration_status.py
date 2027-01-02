"""Generated from Smithy shape ``com.amazonaws.wellarchitected#IntegrationStatus``."""

from typing import Literal, TypeAlias, cast

IntegrationStatus: TypeAlias = Literal[
    "CONFIGURED",
    "NOT_CONFIGURED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IntegrationStatus:
    return cast(IntegrationStatus, data)
