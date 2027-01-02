"""Generated from Smithy shape ``com.amazonaws.odb#CrossRegionS3RestoreSourcesAccessList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.cross_region_s3_restore_sources_access

CrossRegionS3RestoreSourcesAccessList: TypeAlias = list[
    "capo_odb.types.cross_region_s3_restore_sources_access.CrossRegionS3RestoreSourcesAccess"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CrossRegionS3RestoreSourcesAccessList:
    import capo_odb.types.cross_region_s3_restore_sources_access

    out: CrossRegionS3RestoreSourcesAccessList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.cross_region_s3_restore_sources_access._deserialize_aws_json_1_0(
                item
            )
        )
    return out
