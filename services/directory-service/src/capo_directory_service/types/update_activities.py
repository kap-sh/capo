"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateActivities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.update_info_entry

UpdateActivities: TypeAlias = list[
    "capo_directory_service.types.update_info_entry.UpdateInfoEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UpdateActivities:
    import capo_directory_service.types.update_info_entry

    out: UpdateActivities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.update_info_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UpdateActivities:
    import capo_directory_service.types.update_info_entry

    out: UpdateActivities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.update_info_entry._deserialize_cbor(item)
        )
    return out
