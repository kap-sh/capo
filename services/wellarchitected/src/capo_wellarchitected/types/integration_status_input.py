"""Generated from Smithy shape ``com.amazonaws.wellarchitected#IntegrationStatusInput``."""

from typing import Literal, TypeAlias

IntegrationStatusInput: TypeAlias = Literal["NOT_CONFIGURED",]


# --- restJson1 ser/de ---
def _serialize_json(value: IntegrationStatusInput) -> str:
    return value
