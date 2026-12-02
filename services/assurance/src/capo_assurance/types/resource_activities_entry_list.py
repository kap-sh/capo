"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.resource_activities_entry

ResourceActivitiesEntryList: TypeAlias = list[
    "capo_assurance.types.resource_activities_entry.ResourceActivitiesEntry"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceActivitiesEntryList) -> list:
    import capo_assurance.types.resource_activities_entry

    out: list = []
    for item in value:
        out.append(capo_assurance.types.resource_activities_entry.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ResourceActivitiesEntryList:
    import capo_assurance.types.resource_activities_entry

    out: ResourceActivitiesEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.resource_activities_entry.deserialize_cbor(item)
        )
    return out
