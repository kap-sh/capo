"""Generated from Smithy shape ``com.amazonaws.emr#OSReleaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.os_release

OSReleaseList: TypeAlias = list["capo_emr.types.os_release.OSRelease"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OSReleaseList:
    import capo_emr.types.os_release

    out: OSReleaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.os_release._deserialize_aws_json_1_1(item))
    return out
