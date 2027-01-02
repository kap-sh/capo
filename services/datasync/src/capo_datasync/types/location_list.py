"""Generated from Smithy shape ``com.amazonaws.datasync#LocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datasync.types.location_list_entry

LocationList: TypeAlias = list[
    "capo_datasync.types.location_list_entry.LocationListEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LocationList:
    import capo_datasync.types.location_list_entry

    out: LocationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datasync.types.location_list_entry._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LocationList:
    import capo_datasync.types.location_list_entry

    out: LocationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datasync.types.location_list_entry._deserialize_cbor(item))
    return out
