"""Generated from Smithy shape ``com.amazonaws.assurance#RevokePermissionSetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assignment_id
    import capo_assurance.types.environment_arn


class RevokePermissionSetInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    assignment_id: "capo_assurance.types.assignment_id.AssignmentId"
    """<p>The unique identifier of the permission set assignment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RevokePermissionSetInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["assignmentId"] = value["assignment_id"]
    return out


def deserialize_cbor(data: dict) -> RevokePermissionSetInput:
    out: RevokePermissionSetInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("assignmentId") is not None:
        out["assignment_id"] = data["assignmentId"]
    else:
        out["assignment_id"] = ""
    return out
