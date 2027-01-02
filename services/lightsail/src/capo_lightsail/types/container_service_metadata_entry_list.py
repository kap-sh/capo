"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServiceMetadataEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_metadata_entry

ContainerServiceMetadataEntryList: TypeAlias = list[
    "capo_lightsail.types.container_service_metadata_entry.ContainerServiceMetadataEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerServiceMetadataEntryList:
    import capo_lightsail.types.container_service_metadata_entry

    out: ContainerServiceMetadataEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.container_service_metadata_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
