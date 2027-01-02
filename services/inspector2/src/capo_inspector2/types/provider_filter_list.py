"""Generated from Smithy shape ``com.amazonaws.inspector2#ProviderFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.provider_filter

ProviderFilterList: TypeAlias = list[
    "capo_inspector2.types.provider_filter.ProviderFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderFilterList) -> list:
    import capo_inspector2.types.provider_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.provider_filter._serialize_json(item))
    return out
