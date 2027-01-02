"""Generated from Smithy shape ``com.amazonaws.licensemanager#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.tag

TagList: TypeAlias = list["capo_license_manager.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagList) -> list:
    import capo_license_manager.types.tag

    out: list = []
    for item in value:
        out.append(capo_license_manager.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TagList:
    import capo_license_manager.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_license_manager.types.tag._deserialize_aws_json_1_1(item))
    return out
