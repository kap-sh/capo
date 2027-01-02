"""Generated from Smithy shape ``com.amazonaws.controlcatalog#GovernedProviderFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.governed_provider

GovernedProviderFilterList: TypeAlias = list[
    "capo_controlcatalog.types.governed_provider.GovernedProvider"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GovernedProviderFilterList) -> list:
    return list(value)
