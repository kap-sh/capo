"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#BatchGetPolicyErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.batch_get_policy_error_item

BatchGetPolicyErrorList: TypeAlias = list[
    "capo_verifiedpermissions.types.batch_get_policy_error_item.BatchGetPolicyErrorItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchGetPolicyErrorList:
    import capo_verifiedpermissions.types.batch_get_policy_error_item

    out: BatchGetPolicyErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_verifiedpermissions.types.batch_get_policy_error_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out
