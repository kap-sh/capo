"""Generated from Smithy shape ``com.amazonaws.ssm#OpsResultAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_result_attribute

OpsResultAttributeList: TypeAlias = list[
    "capo_ssm.types.ops_result_attribute.OpsResultAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsResultAttributeList) -> list:
    import capo_ssm.types.ops_result_attribute

    out: list = []
    for item in value:
        out.append(capo_ssm.types.ops_result_attribute._serialize_aws_json_1_1(item))
    return out
