"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#BatchGetPolicyOutputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.batch_get_policy_output_item

BatchGetPolicyOutputList: TypeAlias = list[
    "capo_verifiedpermissions.types.batch_get_policy_output_item.BatchGetPolicyOutputItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchGetPolicyOutputList:
    import capo_verifiedpermissions.types.batch_get_policy_output_item

    out: BatchGetPolicyOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_verifiedpermissions.types.batch_get_policy_output_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: BatchGetPolicyOutputList) -> list[Any]:
    import capo_verifiedpermissions.types.batch_get_policy_output_item

    return [
        capo_verifiedpermissions.types.batch_get_policy_output_item._redact_sensitive(
            item
        )
        for item in value
    ]
