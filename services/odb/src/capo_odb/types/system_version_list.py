"""Generated from Smithy shape ``com.amazonaws.odb#SystemVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.system_version_summary

SystemVersionList: TypeAlias = list[
    "capo_odb.types.system_version_summary.SystemVersionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SystemVersionList:
    import capo_odb.types.system_version_summary

    out: SystemVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.system_version_summary._deserialize_aws_json_1_0(item)
        )
    return out
