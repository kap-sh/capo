"""Generated from Smithy shape ``com.amazonaws.amplify#CustomDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.custom_domain

CustomDomains: TypeAlias = list["capo_amplify.types.custom_domain.CustomDomain"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomDomains:
    return [item for item in data if item is not None]
