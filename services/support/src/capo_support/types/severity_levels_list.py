"""Generated from Smithy shape ``com.amazonaws.support#SeverityLevelsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.severity_level

SeverityLevelsList: TypeAlias = list["capo_support.types.severity_level.SeverityLevel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SeverityLevelsList:
    import capo_support.types.severity_level

    out: SeverityLevelsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_support.types.severity_level._deserialize_aws_json_1_1(item))
    return out
