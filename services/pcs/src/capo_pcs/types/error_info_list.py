"""Generated from Smithy shape ``com.amazonaws.pcs#ErrorInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.error_info

ErrorInfoList: TypeAlias = list["capo_pcs.types.error_info.ErrorInfo"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ErrorInfoList:
    import capo_pcs.types.error_info

    out: ErrorInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pcs.types.error_info._deserialize_aws_json_1_0(item))
    return out
