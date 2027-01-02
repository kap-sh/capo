"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeAssociationExecutionTargetsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.association_execution_targets_list
    import capo_ssm.types.next_token


class DescribeAssociationExecutionTargetsResult(TypedDict, closed=True):
    association_execution_targets: NotRequired[
        "capo_ssm.types.association_execution_targets_list.AssociationExecutionTargetsList"
    ]
    """<p>Information about the execution.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAssociationExecutionTargetsResult:
    out: DescribeAssociationExecutionTargetsResult = {}  # type: ignore[typeddict-item]
    if data.get("AssociationExecutionTargets") is not None:
        import capo_ssm.types.association_execution_targets_list

        out["association_execution_targets"] = (
            capo_ssm.types.association_execution_targets_list._deserialize_aws_json_1_1(
                data["AssociationExecutionTargets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
