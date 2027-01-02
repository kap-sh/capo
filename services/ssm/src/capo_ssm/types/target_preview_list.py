"""Generated from Smithy shape ``com.amazonaws.ssm#TargetPreviewList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.target_preview

TargetPreviewList: TypeAlias = list["capo_ssm.types.target_preview.TargetPreview"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TargetPreviewList:
    import capo_ssm.types.target_preview

    out: TargetPreviewList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.target_preview._deserialize_aws_json_1_1(item))
    return out
