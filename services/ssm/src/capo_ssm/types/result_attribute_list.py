"""Generated from Smithy shape ``com.amazonaws.ssm#ResultAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.result_attribute

ResultAttributeList: TypeAlias = list["capo_ssm.types.result_attribute.ResultAttribute"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResultAttributeList) -> list:
    import capo_ssm.types.result_attribute

    out: list = []
    for item in value:
        out.append(capo_ssm.types.result_attribute._serialize_aws_json_1_1(item))
    return out
