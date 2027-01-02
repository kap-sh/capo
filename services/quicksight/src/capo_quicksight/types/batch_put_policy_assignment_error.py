"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.principal_arn


class BatchPutPolicyAssignmentError(TypedDict, closed=True):
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the principal.</p>"""
    error_code: "str"
    """<p>The reason the entry failed. Possible values:</p> <ul> <li> <p> <code>ValidationException</code> – The entry is not valid.</p> </li> <li> <p> <code>ResourceNotFoundException</code> – The principal doesn't exist, or the policy was deleted while the request was being processed.</p> </li> <li> <p> <code>ConflictException</code> – The principal doesn't have the existing policy that you specified, or the assignment changed since the revision that you specified.</p> </li> <li> <p> <code>ThrottlingException</code> – The entry was throttled. You can retry this entry.</p> </li> <li> <p> <code>InternalFailureException</code> – An internal error occurred.</p> </li> </ul>"""
    error_message: "str"
    """<p>A description of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchPutPolicyAssignmentError:
    out: BatchPutPolicyAssignmentError = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    else:
        out["error_code"] = ""
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    else:
        out["error_message"] = ""
    return out
