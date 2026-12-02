"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentSuccess``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.principal_arn


class BatchDeletePolicyAssignmentSuccess(TypedDict, closed=True):
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the principal.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchDeletePolicyAssignmentSuccess) -> dict:
    out: dict = {}
    out["PrincipalArn"] = value["principal_arn"]
    return out


def deserialize_json(data: dict) -> BatchDeletePolicyAssignmentSuccess:
    out: BatchDeletePolicyAssignmentSuccess = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    return out
