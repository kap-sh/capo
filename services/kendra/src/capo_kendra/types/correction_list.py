"""Generated from Smithy shape ``com.amazonaws.kendra#CorrectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.correction

CorrectionList: TypeAlias = list["capo_kendra.types.correction.Correction"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CorrectionList:
    import capo_kendra.types.correction

    out: CorrectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.correction._deserialize_aws_json_1_1(item))
    return out
