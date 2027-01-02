"""Generated from Smithy shape ``com.amazonaws.coda#ManagedPolicyArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.managed_policy_arn

ManagedPolicyArnList: TypeAlias = list[
    "capo_coda.types.managed_policy_arn.ManagedPolicyArn"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ManagedPolicyArnList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> ManagedPolicyArnList:
    return [item for item in data if item is not None]
