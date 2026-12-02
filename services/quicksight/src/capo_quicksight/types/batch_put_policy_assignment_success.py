"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentSuccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.principal_arn
    import capo_quicksight.types.revision


class BatchPutPolicyAssignmentSuccess(TypedDict, closed=True):
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the principal.</p>"""
    replaced_policy_arn: NotRequired["capo_quicksight.types.policy_arn.PolicyArn"]
    """<p>The ARN of the policy that this assignment replaced. This value is absent if the principal had no policy of this type before the request.</p>"""
    revision: "capo_quicksight.types.revision.Revision"
    """<p>The revision of the assignment after this request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchPutPolicyAssignmentSuccess) -> dict:
    out: dict = {}
    out["PrincipalArn"] = value["principal_arn"]
    if "replaced_policy_arn" in value:
        out["ReplacedPolicyArn"] = value["replaced_policy_arn"]
    out["Revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> BatchPutPolicyAssignmentSuccess:
    out: BatchPutPolicyAssignmentSuccess = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    if data.get("ReplacedPolicyArn") is not None:
        out["replaced_policy_arn"] = data["ReplacedPolicyArn"]
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    else:
        out["revision"] = 0
    return out
