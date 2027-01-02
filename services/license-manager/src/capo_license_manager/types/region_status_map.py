"""Generated from Smithy shape ``com.amazonaws.licensemanager#RegionStatusMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.region_status
    import capo_license_manager.types.string

RegionStatusMap: TypeAlias = dict[
    "capo_license_manager.types.string.String",
    "capo_license_manager.types.region_status.RegionStatus",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegionStatusMap:
    out: RegionStatusMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_license_manager.types.region_status

        out[key] = capo_license_manager.types.region_status._deserialize_aws_json_1_1(
            value
        )
    return out
