"""Generated from Smithy shape ``com.amazonaws.ssoadmin#RegionMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.region_metadata

RegionMetadataList: TypeAlias = list[
    "capo_sso_admin.types.region_metadata.RegionMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegionMetadataList:
    import capo_sso_admin.types.region_metadata

    out: RegionMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sso_admin.types.region_metadata._deserialize_aws_json_1_1(item))
    return out
