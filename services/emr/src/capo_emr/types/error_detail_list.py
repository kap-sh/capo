"""Generated from Smithy shape ``com.amazonaws.emr#ErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.error_detail

ErrorDetailList: TypeAlias = list["capo_emr.types.error_detail.ErrorDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ErrorDetailList:
    import capo_emr.types.error_detail

    out: ErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.error_detail._deserialize_aws_json_1_1(item))
    return out
