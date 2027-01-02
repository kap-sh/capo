"""Generated from Smithy shape ``com.amazonaws.transfer#HomeDirectoryMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.home_directory_map_entry

HomeDirectoryMappings: TypeAlias = list[
    "capo_transfer.types.home_directory_map_entry.HomeDirectoryMapEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HomeDirectoryMappings) -> list:
    import capo_transfer.types.home_directory_map_entry

    out: list = []
    for item in value:
        out.append(
            capo_transfer.types.home_directory_map_entry._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> HomeDirectoryMappings:
    import capo_transfer.types.home_directory_map_entry

    out: HomeDirectoryMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transfer.types.home_directory_map_entry._deserialize_aws_json_1_1(item)
        )
    return out
