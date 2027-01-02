"""Generated from Smithy shape ``com.amazonaws.kendra#DocumentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.status

DocumentStatusList: TypeAlias = list["capo_kendra.types.status.Status"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentStatusList:
    import capo_kendra.types.status

    out: DocumentStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.status._deserialize_aws_json_1_1(item))
    return out
