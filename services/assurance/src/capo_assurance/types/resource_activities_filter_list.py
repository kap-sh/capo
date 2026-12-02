"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.resource_activities_filter

ResourceActivitiesFilterList: TypeAlias = list[
    "capo_assurance.types.resource_activities_filter.ResourceActivitiesFilter"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceActivitiesFilterList) -> list:
    import capo_assurance.types.resource_activities_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.resource_activities_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ResourceActivitiesFilterList:
    import capo_assurance.types.resource_activities_filter

    out: ResourceActivitiesFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.resource_activities_filter.deserialize_cbor(item)
        )
    return out
