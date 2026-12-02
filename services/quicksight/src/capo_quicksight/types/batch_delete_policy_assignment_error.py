"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.principal_arn


class BatchDeletePolicyAssignmentError(TypedDict, closed=True):
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the principal.</p>"""
    error_code: "str"
    """<p>The reason the entry failed. Possible values:</p> <ul> <li> <p> <code>ValidationException</code> – The entry is not valid.</p> </li> <li> <p> <code>ResourceNotFoundException</code> – The principal doesn't exist.</p> </li> <li> <p> <code>ConflictException</code> – The principal has a different policy of the same type, or the assignment changed while this request was being processed.</p> </li> <li> <p> <code>ThrottlingException</code> – The entry was throttled. You can retry this entry.</p> </li> <li> <p> <code>InternalFailureException</code> – An internal error occurred.</p> </li> </ul>"""
    error_message: "str"
    """<p>A description of the error.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchDeletePolicyAssignmentError) -> dict:
    out: dict = {}
    out["PrincipalArn"] = value["principal_arn"]
    out["ErrorCode"] = value["error_code"]
    out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_json(data: dict) -> BatchDeletePolicyAssignmentError:
    out: BatchDeletePolicyAssignmentError = {}  # type: ignore[typeddict-item]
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
