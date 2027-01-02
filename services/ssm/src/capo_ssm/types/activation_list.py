"""Generated from Smithy shape ``com.amazonaws.ssm#ActivationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.activation

ActivationList: TypeAlias = list["capo_ssm.types.activation.Activation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActivationList:
    import capo_ssm.types.activation

    out: ActivationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.activation._deserialize_aws_json_1_1(item))
    return out
