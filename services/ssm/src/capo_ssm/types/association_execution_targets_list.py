"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationExecutionTargetsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.association_execution_target

AssociationExecutionTargetsList: TypeAlias = list[
    "capo_ssm.types.association_execution_target.AssociationExecutionTarget"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssociationExecutionTargetsList:
    import capo_ssm.types.association_execution_target

    out: AssociationExecutionTargetsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.association_execution_target._deserialize_aws_json_1_1(item)
        )
    return out
