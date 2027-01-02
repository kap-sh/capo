"""Generated from Smithy shape ``com.amazonaws.licensemanager#MetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.metadata

MetadataList: TypeAlias = list["capo_license_manager.types.metadata.Metadata"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetadataList) -> list:
    import capo_license_manager.types.metadata

    out: list = []
    for item in value:
        out.append(capo_license_manager.types.metadata._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> MetadataList:
    import capo_license_manager.types.metadata

    out: MetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_license_manager.types.metadata._deserialize_aws_json_1_1(item))
    return out
