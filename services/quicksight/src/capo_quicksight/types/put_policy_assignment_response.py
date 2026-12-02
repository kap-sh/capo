"""Generated from Smithy shape ``com.amazonaws.quicksight#PutPolicyAssignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.revision


class PutPolicyAssignmentResponse(TypedDict, closed=True):
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy that is now assigned to the principal.</p>"""
    replaced_policy_arn: NotRequired["capo_quicksight.types.policy_arn.PolicyArn"]
    """<p>The ARN of the policy that this request replaced. This value is absent if the principal had no policy of this type before the request.</p>"""
    revision: "capo_quicksight.types.revision.Revision"
    """<p>The revision of the assignment after this request. Use this value in later requests to detect concurrent changes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutPolicyAssignmentResponse) -> dict:
    out: dict = {}
    out["PolicyArn"] = value["policy_arn"]
    if "replaced_policy_arn" in value:
        out["ReplacedPolicyArn"] = value["replaced_policy_arn"]
    out["Revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> PutPolicyAssignmentResponse:
    out: PutPolicyAssignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("ReplacedPolicyArn") is not None:
        out["replaced_policy_arn"] = data["ReplacedPolicyArn"]
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    else:
        out["revision"] = 0
    return out
