"""Generated from Smithy shape ``com.amazonaws.quicksight#PutAssignmentEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.principal_arn
    import capo_quicksight.types.revision


class PutAssignmentEntry(TypedDict, closed=True):
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the user, group, or account to assign the policy to.</p>"""
    existing_policy_arn: NotRequired["capo_quicksight.types.policy_arn.PolicyArn"]
    """<p>The ARN of the policy that you expect the principal to have before this request. If the principal has a different policy of the same type, or no policy of that type, this entry fails with a <code>ConflictException</code> error code and makes no change.</p>"""
    revision: NotRequired["capo_quicksight.types.revision.Revision"]
    """<p>The revision of the assignment from your most recent read. If the assignment has changed since that revision, this entry fails with a <code>ConflictException</code> error code.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutAssignmentEntry) -> dict:
    out: dict = {}
    out["PrincipalArn"] = value["principal_arn"]
    if "existing_policy_arn" in value:
        out["ExistingPolicyArn"] = value["existing_policy_arn"]
    if "revision" in value:
        out["Revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> PutAssignmentEntry:
    out: PutAssignmentEntry = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    if data.get("ExistingPolicyArn") is not None:
        out["existing_policy_arn"] = data["ExistingPolicyArn"]
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    return out
