"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteSnapmirrorPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy_id
    import capo_fsx.types.snapmirror_policy_lifecycle


class DeleteSnapmirrorPolicyResponse(TypedDict, closed=True):
    snapmirror_policy_id: NotRequired[
        "capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"
    ]
    """<p>The ID of the SnapMirror policy that's being deleted.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.snapmirror_policy_lifecycle.SnapmirrorPolicyLifecycle"
    ]
    """<p>The lifecycle state of the SnapMirror policy being deleted. If the <code>DeleteSnapmirrorPolicy</code> operation is successful, this value is <code>DELETING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteSnapmirrorPolicyResponse) -> dict:
    out: dict = {}
    if "snapmirror_policy_id" in value:
        out["SnapmirrorPolicyId"] = value["snapmirror_policy_id"]
    if "lifecycle" in value:
        import capo_fsx.types.snapmirror_policy_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.snapmirror_policy_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteSnapmirrorPolicyResponse:
    out: DeleteSnapmirrorPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorPolicyId") is not None:
        out["snapmirror_policy_id"] = data["SnapmirrorPolicyId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.snapmirror_policy_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.snapmirror_policy_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
