"""Generated from Smithy shape ``com.amazonaws.entityresolution#ProviderServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.provider_service_summary

ProviderServiceList: TypeAlias = list[
    "capo_entityresolution.types.provider_service_summary.ProviderServiceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProviderServiceList:
    import capo_entityresolution.types.provider_service_summary

    out: ProviderServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.provider_service_summary._deserialize_json(item)
        )
    return out
