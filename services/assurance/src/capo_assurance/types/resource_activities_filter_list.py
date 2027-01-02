"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.resource_activities_filter

ResourceActivitiesFilterList: TypeAlias = list[
    "capo_assurance.types.resource_activities_filter.ResourceActivitiesFilter"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceActivitiesFilterList) -> list:
    import capo_assurance.types.resource_activities_filter

    out: list = []
    for item in value:
        out.append(
            capo_assurance.types.resource_activities_filter._serialize_cbor(item)
        )
    return out
