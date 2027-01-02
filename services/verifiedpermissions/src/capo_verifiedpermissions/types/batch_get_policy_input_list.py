"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#BatchGetPolicyInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.batch_get_policy_input_item

BatchGetPolicyInputList: TypeAlias = list[
    "capo_verifiedpermissions.types.batch_get_policy_input_item.BatchGetPolicyInputItem"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchGetPolicyInputList) -> list:
    import capo_verifiedpermissions.types.batch_get_policy_input_item

    out: list = []
    for item in value:
        out.append(
            capo_verifiedpermissions.types.batch_get_policy_input_item._serialize_aws_json_1_0(
                item
            )
        )
    return out
