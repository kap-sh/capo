"""Generated from Smithy shape ``com.amazonaws.kendra#WarningList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.warning

WarningList: TypeAlias = list["capo_kendra.types.warning.Warning"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WarningList:
    import capo_kendra.types.warning

    out: WarningList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.warning._deserialize_aws_json_1_1(item))
    return out
