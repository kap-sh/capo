"""Generated from Smithy shape ``com.amazonaws.sagemaker#Workforces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.workforce

Workforces: TypeAlias = list["capo_sagemaker.types.workforce.Workforce"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Workforces:
    import capo_sagemaker.types.workforce

    out: Workforces = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.workforce._deserialize_aws_json_1_1(item))
    return out
