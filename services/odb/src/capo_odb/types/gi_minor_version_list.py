"""Generated from Smithy shape ``com.amazonaws.odb#GiMinorVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.gi_minor_version_summary

GiMinorVersionList: TypeAlias = list[
    "capo_odb.types.gi_minor_version_summary.GiMinorVersionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> GiMinorVersionList:
    import capo_odb.types.gi_minor_version_summary

    out: GiMinorVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.gi_minor_version_summary._deserialize_aws_json_1_0(item)
        )
    return out
