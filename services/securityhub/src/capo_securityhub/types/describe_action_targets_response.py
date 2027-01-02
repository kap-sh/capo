"""Generated from Smithy shape ``com.amazonaws.securityhub#DescribeActionTargetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.action_target_list
    import capo_securityhub.types.next_token


class DescribeActionTargetsResponse(TypedDict, closed=True):
    action_targets: NotRequired[
        "capo_securityhub.types.action_target_list.ActionTargetList"
    ]
    """<p>A list of <code>ActionTarget</code> objects. Each object includes the <code>ActionTargetArn</code>, <code>Description</code>, and <code>Name</code> of a custom action target available in Security Hub CSPM.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeActionTargetsResponse:
    out: DescribeActionTargetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActionTargets") is not None:
        import capo_securityhub.types.action_target_list

        out["action_targets"] = (
            capo_securityhub.types.action_target_list._deserialize_json(
                data["ActionTargets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
