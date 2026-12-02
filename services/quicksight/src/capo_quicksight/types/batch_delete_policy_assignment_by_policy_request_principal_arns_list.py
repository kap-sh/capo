"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentByPolicyRequestPrincipalArnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.principal_arn

BatchDeletePolicyAssignmentByPolicyRequestPrincipalArnsList: TypeAlias = list[
    "capo_quicksight.types.principal_arn.PrincipalArn"
]


# --- restJson1 ser/de ---
def serialize_json(
    value: BatchDeletePolicyAssignmentByPolicyRequestPrincipalArnsList,
) -> list:
    return list(value)


def deserialize_json(
    data: list,
) -> BatchDeletePolicyAssignmentByPolicyRequestPrincipalArnsList:
    return [item for item in data if item is not None]
